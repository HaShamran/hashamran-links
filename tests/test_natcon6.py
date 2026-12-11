import datetime as dt
from zoneinfo import ZoneInfo

import pytest

import natcon6
from common import iso


class Everyone:
    def __contains__(self, k):
        return True


@pytest.fixture(autouse=True)
def site_lists_everyone(monkeypatch):
    monkeypatch.setattr(natcon6, "site_speakers", lambda: Everyone())

CFG = {"handle": "NatConTalk", "timezone": "America/New_York", "slots": ["09:00", "13:00", "18:00"],
       "first_day": "2026-12-04", "last_day": "2027-01-10", "queue_ahead": 9, "link": "",
       "template": "ANNOUNCING: {name}{handle}{title} will address NatCon 6."}
ET = ZoneInfo("America/New_York")
SP = [{"id": f"s{i}", "name": f"Speaker {i}", "title": "Professor"} for i in range(20)]


def et(day, h, m=0, month=12, year=2026):
    return dt.datetime(year, month, day, h, m, tzinfo=ET).astimezone(dt.timezone.utc)


def test_slots_are_eastern_and_skip_the_past():
    got = list(natcon6.slots(CFG, et(4, 10)))
    assert got[0] == et(4, 13) and got[1] == et(4, 18) and got[2] == et(5, 9)
    assert got[-1] == et(10, 18, month=1, year=2027)


def test_plan_fills_queue_in_order_and_never_repeats(tmp_path, monkeypatch):
    monkeypatch.setattr(natcon6, "CARDS", tmp_path)
    for s in SP:
        (tmp_path / f"{s['id']}.png").write_bytes(b"x")
    first = natcon6.plan(SP, [], CFG, et(3, 12))
    assert [s["id"] for s, _ in first] == [f"s{i}" for i in range(9)]
    assert first[0][1] == et(4, 9)  # CFG starts Dec 4
    log = [{"id": s["id"], "due": iso(at)} for s, at in first]
    assert natcon6.plan(SP, log, CFG, et(3, 20)) == []  # queue is full
    nxt = natcon6.plan(SP, log, CFG, et(5, 10))  # 4 posts have gone out since
    assert [s["id"] for s, _ in nxt] == ["s9", "s10", "s11", "s12"]
    assert nxt[0][1] == et(7, 9)


def test_status_warns_when_speakers_outnumber_slots():
    many = [{"id": f"x{i}", "name": "N", "title": "T"} for i in range(200)]
    st = natcon6.status(many, [], CFG, et(3, 12))
    assert any("won't be posted" in a for a in st["alerts"])


def test_one_fixed_template_only_names_titles_handles_change():
    assert natcon6.compose({"name": "A", "title": "B", "handle": "@ab"}, CFG) == "ANNOUNCING: A (@ab), B, will address NatCon 6."
    assert natcon6.compose({"name": "A", "title": "", "handle": ""}, CFG) == "ANNOUNCING: A will address NatCon 6."
    assert natcon6.compose({"name": "A", "text": "anything else"}, CFG) == "ANNOUNCING: A will address NatCon 6."


def test_do_not_post_list_is_never_scheduled(tmp_path, monkeypatch):
    monkeypatch.setattr(natcon6, "CARDS", tmp_path)
    for s in SP:
        (tmp_path / f"{s['id']}.png").write_bytes(b"x")
    f = tmp_path / "dnp.csv"
    f.write_text("id,name,reason\ns0,,hold\n,Speaker 2,hold\n")
    blocked = natcon6.load_blocked(f)
    got = [s["id"] for s, _ in natcon6.plan(SP, [], CFG, et(3, 12), blocked)]
    assert "s0" not in got and "s2" not in got and got[:2] == ["s1", "s3"]
    assert natcon6.status(SP, [], CFG, et(3, 12), blocked)["do_not_post"] == ["Speaker 0", "Speaker 2"]


def test_nothing_posts_when_list_is_empty():
    assert natcon6.plan([], [], CFG, et(3, 12)) == []


def test_speaker_without_card_keeps_place_and_others_go(tmp_path, monkeypatch):
    monkeypatch.setattr(natcon6, "CARDS", tmp_path)
    for s in SP[1:]:
        (tmp_path / f"{s['id']}.png").write_bytes(b"x")
    got = [s["id"] for s, _ in natcon6.plan(SP, [], CFG, et(3, 12))]
    assert got[0] == "s1" and "s0" not in got


def test_run_dry_does_not_touch_buffer(tmp_path, monkeypatch):
    monkeypatch.setattr(natcon6, "DIR", tmp_path)
    monkeypatch.setattr(natcon6, "CARDS", tmp_path / "cards")
    monkeypatch.setattr(natcon6, "STATE_FILE", tmp_path / "scheduled.json")
    monkeypatch.setattr(natcon6, "STATUS_FILE", tmp_path / "status.json")
    (tmp_path / "cards").mkdir()
    import json
    (tmp_path / "config.json").write_text(json.dumps(CFG))
    (tmp_path / "speakers.csv").write_text("id,name,title,handle,image\na,Ann,Judge,,\nb,Bob,Author,,\n")
    (tmp_path / "cards" / "a.png").write_bytes(b"x")
    (tmp_path / "cards" / "b.png").write_bytes(b"x")

    class Fake:
        def __init__(self):
            self.calls = []

        def x_channel_id(self, handle):
            assert handle == "NatConTalk"
            return "ch"

        def schedule(self, ch, text, due, image):
            self.calls.append((text, due, image))
            return f"id{len(self.calls)}"

    fake = Fake()
    sent, st = natcon6.run(dry_run=True, now=et(3, 12), buffer=fake, is_up=lambda s: True)
    assert sent == [] and fake.calls == []
    sent, st = natcon6.run(now=et(3, 12), buffer=fake, is_up=lambda s: True)
    assert [e["id"] for e in sent] == ["a", "b"]
    assert fake.calls[0][2].endswith("/natcon6/cards/a.png")
    sent, st = natcon6.run(now=et(3, 13), buffer=fake, is_up=lambda s: True)
    assert sent == []  # never twice
    assert any("Add more speakers" in a for a in st["alerts"]) is False  # still waiting in Buffer


def test_missing_card_holds_the_line(tmp_path, monkeypatch):
    monkeypatch.setattr(natcon6, "CARDS", tmp_path)
    (tmp_path / "s1.png").write_bytes(b"x")
    st = natcon6.status(SP[:2], [], CFG, et(3, 12))
    assert any("s0.png" in a for a in st["alerts"])


def test_whatsapp_once_per_post_when_live_or_failed():
    class B:
        st = {"p1": {"status": "sent", "externalLink": "https://x.com/NatConTalk/status/1", "sentAt": "t"},
              "p2": {"status": "sending"}, "p3": {"status": "error", "error": {"message": "media"}}}

        def post_status(self, i):
            return self.st[i]

    log = [{"name": "A", "buffer_id": "p1"}, {"name": "B", "buffer_id": "p2"}, {"name": "C", "buffer_id": "p3"}]
    got = []
    natcon6.notify_live(log, B(), send=lambda m: got.append(m) or True)
    assert got == ["Live on @NatConTalk: A\nhttps://x.com/NatConTalk/status/1", "NatCon 6 post FAILED: C (media). It will be retried in the next free slot."]
    got.clear()
    natcon6.notify_live(log, B(), send=lambda m: got.append(m) or True)
    assert got == []  # never twice; B is still sending


def test_whatsapp_needs_secrets(monkeypatch):
    monkeypatch.delenv("WHATSAPP_PHONE", raising=False)
    monkeypatch.delenv("CALLMEBOT_APIKEY", raising=False)
    assert natcon6.whatsapp("hi") is False


def test_telegram_needs_secrets(monkeypatch):
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)
    monkeypatch.delenv("TELEGRAM_CHAT_ID", raising=False)
    monkeypatch.delenv("WHATSAPP_PHONE", raising=False)
    monkeypatch.delenv("CALLMEBOT_APIKEY", raising=False)
    assert natcon6.telegram("hi") is False
    assert natcon6.alert("hi") is False


def test_failed_post_is_requeued_up_to_three_times(tmp_path, monkeypatch):
    monkeypatch.setattr(natcon6, "CARDS", tmp_path)
    for s in SP[:3]:
        (tmp_path / f"{s['id']}.png").write_bytes(b"x")
    log = [{"id": "s0", "due": iso(et(4, 9)), "failed": "unknown"}, {"id": "s1", "due": iso(et(4, 13))}]
    got = [s["id"] for s, _ in natcon6.plan(SP[:3], log, CFG, et(4, 14))]
    assert got == ["s0", "s2"]  # s0 failed, so it goes again first
    log += [{"id": "s0", "due": iso(et(4, 18)), "failed": "x"}, {"id": "s0", "due": iso(et(5, 9)), "failed": "x"}]
    assert [s["id"] for s, _ in natcon6.plan(SP[:3], log, CFG, et(5, 10))] == ["s2"]  # gave up after 3


def test_status_is_recorded_without_any_alert_channel():
    class B:
        def post_status(self, i):
            return {"p1": {"status": "sent", "sentAt": "t", "externalLink": "L"},
                    "p2": {"status": "error", "error": {"message": "unknown"}}}[i]

    log = [{"name": "A", "buffer_id": "p1"}, {"name": "C", "buffer_id": "p2"}]
    natcon6.notify_live(log, B(), send=lambda m: False)
    assert log[0]["status"] == "sent" and log[0]["link"] == "L" and log[0]["reported"] == "sent"
    assert log[1]["failed"] == "unknown"

def test_senators_and_congressmen_wait_for_approval(tmp_path, monkeypatch):
    monkeypatch.setattr(natcon6, "CARDS", tmp_path)
    sp = [{"id": "a", "name": "Senator Mike Lee"}, {"id": "b", "name": "Rep. Jim Jordan"},
          {"id": "c", "name": "Joe Lonsdale", "title": "Founder at 8VC"},
          {"id": "d", "name": "Senator Eric Schmitt", "approved": "yes"}]
    for s in sp:
        (tmp_path / f"{s['id']}.png").write_bytes(b"x")
    got = [s["id"] for s, _ in natcon6.plan(sp, [], CFG, et(3, 12))]
    assert got == ["c", "d"]
    assert natcon6.status(sp, [], CFG, et(3, 12))["held_until_hadar_approves"] == ["Senator Mike Lee", "Rep. Jim Jordan"]


def test_queued_post_of_held_speaker_is_removed_from_buffer(tmp_path, monkeypatch):
    monkeypatch.setattr(natcon6, "STATE_FILE", tmp_path / "s.json")
    monkeypatch.setattr(natcon6, "STATUS_FILE", tmp_path / "st.json")
    monkeypatch.setattr(natcon6, "CARDS", tmp_path)
    monkeypatch.setattr(natcon6, "load_config", lambda: CFG)
    monkeypatch.setattr(natcon6, "load_speakers", lambda: [{"id": "sen", "name": "Senator X"}, {"id": "ok", "name": "Y"}])
    monkeypatch.setattr(natcon6, "load_blocked", lambda: set())
    monkeypatch.setattr(natcon6, "alert", lambda m: True)
    natcon6.save_json(natcon6.STATE_FILE, [{"id": "sen", "name": "Senator X", "due": iso(et(5, 9)), "buffer_id": "p1"},
                                          {"id": "ok", "name": "Y", "due": iso(et(5, 13)), "buffer_id": "p2"}])

    class B:
        deleted = []

        def delete_post(self, i):
            self.deleted.append(i)

    b = B()
    _, st = natcon6.run(now=et(4, 12), buffer=b, is_up=lambda s: True)
    assert b.deleted == ["p1"] and st["cancelled_in_buffer"] == ["Senator X"]
    assert [e["id"] for e in natcon6.load_json(natcon6.STATE_FILE, [])] == ["ok"]


PAGE = """<h2>Confirmed Speakers</h2>
<a href="https://nationalconservatism.org/natcon-6-2027/presenters/jim-banks/">Sen. Jim Banks<br><span>Featured Speaker</span></a>
<a href="/natcon-6-2027/presenters/elbridge-colby/">Hon. Elbridge A. Colby</a>
<a href="/natcon-6-2027/presenters/r-r-reno/">R.R. Reno</a>
<a href="/natcon-6-2027/presenters/calley-means/">Calley Means</a>
<h2>Session Chairs</h2>
<a href="/natcon-6-2027/presenters/luma-simms/">Luma Simms</a>"""


def test_site_list_has_speakers_but_not_session_chairs():
    keys = natcon6.parse_site_speakers(PAGE)
    for name in ["Senator Jim Banks", "Elbridge Colby", "R.R. Reno", "Calley Means"]:
        assert natcon6.name_key(name) in keys, name
    assert natcon6.name_key("Luma Simms") not in keys


def _run_setup(tmp_path, monkeypatch, speakers):
    monkeypatch.setattr(natcon6, "STATE_FILE", tmp_path / "s.json")
    monkeypatch.setattr(natcon6, "STATUS_FILE", tmp_path / "st.json")
    monkeypatch.setattr(natcon6, "CARDS", tmp_path)
    monkeypatch.setattr(natcon6, "load_config", lambda: CFG)
    monkeypatch.setattr(natcon6, "load_speakers", lambda: speakers)
    monkeypatch.setattr(natcon6, "load_blocked", lambda: set())
    monkeypatch.setattr(natcon6, "alert", lambda m: True)
    for s in speakers:
        (tmp_path / f"{s['id']}.png").write_bytes(b"x")


def test_only_listed_speakers_are_posted(tmp_path, monkeypatch):
    sp = [{"id": "simms", "name": "Luma Simms"}, {"id": "means", "name": "Calley Means"}]
    _run_setup(tmp_path, monkeypatch, sp)
    monkeypatch.setattr(natcon6, "site_speakers", lambda: natcon6.parse_site_speakers(PAGE))
    sent, st = natcon6.run(dry_run=True, now=et(3, 12), is_up=lambda s: True)
    assert st["not_listed_as_speaker"] == ["Luma Simms"] and "Luma Simms" in st["do_not_post"]
    assert natcon6.plan(sp, [], CFG, et(3, 12), {"simms"})[0][0]["id"] == "means"


def test_nothing_new_is_scheduled_when_the_site_cannot_be_read(tmp_path, monkeypatch, capsys):
    _run_setup(tmp_path, monkeypatch, [{"id": "means", "name": "Calley Means"}])
    monkeypatch.setattr(natcon6, "site_speakers", lambda: None)
    sent, st = natcon6.run(dry_run=True, now=et(3, 12), is_up=lambda s: True)
    assert "would_schedule" not in capsys.readouterr().out
    assert st["alerts"][0].startswith("Could not read the speaker list")


def test_saved_speaker_list_matches_names_on_our_list(tmp_path):
    f = tmp_path / "s.txt"
    f.write_text("# header\nsenator-jim-banks\nfr-benedict-kiely\nr-r-reno\nelbridge-a-colby\n")
    keys = natcon6.snapshot_speakers(f)
    for name in ["Senator Jim Banks", "Fr. Benedict Kiely", "R.R. Reno", "Elbridge Colby"]:
        assert natcon6.name_key(name) in keys, name
    assert natcon6.name_key("Luma Simms") not in keys
    assert natcon6.snapshot_speakers(tmp_path / "missing.txt") is None
