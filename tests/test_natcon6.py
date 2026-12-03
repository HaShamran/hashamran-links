import datetime as dt
from zoneinfo import ZoneInfo

import natcon6
from common import iso

CFG = {"handle": "NatConTalk", "timezone": "America/New_York", "slots": ["09:00", "13:00", "18:00"],
       "first_day": "2026-12-04", "last_day": "2027-01-10", "queue_ahead": 9, "link": "",
       "template": "Meet {name}, {title}."}
ET = ZoneInfo("America/New_York")
SP = [{"id": f"s{i}", "name": f"Speaker {i}", "title": "Senator"} for i in range(20)]


def et(day, h, m=0, month=12, year=2026):
    return dt.datetime(year, month, day, h, m, tzinfo=ET).astimezone(dt.timezone.utc)


def test_slots_are_eastern_and_skip_the_past():
    got = list(natcon6.slots(CFG, et(4, 10)))
    assert got[0] == et(4, 13) and got[1] == et(4, 18) and got[2] == et(5, 9)
    assert got[-1] == et(10, 18, month=1, year=2027)


def test_plan_fills_queue_in_order_and_never_repeats():
    first = natcon6.plan(SP, [], CFG, et(3, 12))
    assert [s["id"] for s, _ in first] == [f"s{i}" for i in range(9)]
    assert first[0][1] == et(4, 9)
    log = [{"id": s["id"], "due": iso(at)} for s, at in first]
    assert natcon6.plan(SP, log, CFG, et(3, 20)) == []  # queue is full
    nxt = natcon6.plan(SP, log, CFG, et(5, 10))  # 4 posts have gone out since
    assert [s["id"] for s, _ in nxt] == ["s9", "s10", "s11", "s12"]
    assert nxt[0][1] == et(7, 9)


def test_status_warns_when_speakers_outnumber_slots():
    many = [{"id": f"x{i}", "name": "N", "title": "T"} for i in range(200)]
    st = natcon6.status(many, [], CFG, et(3, 12))
    assert any("won't be posted" in a for a in st["alerts"])


def test_compose_uses_override_and_link():
    cfg = dict(CFG, link="https://example.org/r")
    assert natcon6.compose({"name": "A", "title": "B"}, cfg) == "Meet A, B.\n\nhttps://example.org/r"
    assert natcon6.compose({"name": "A", "title": "B", "text": "Custom\\nline"}, CFG) == "Custom\nline"


def test_run_dry_does_not_touch_buffer(tmp_path, monkeypatch):
    monkeypatch.setattr(natcon6, "DIR", tmp_path)
    monkeypatch.setattr(natcon6, "CARDS", tmp_path / "cards")
    monkeypatch.setattr(natcon6, "STATE_FILE", tmp_path / "scheduled.json")
    monkeypatch.setattr(natcon6, "STATUS_FILE", tmp_path / "status.json")
    (tmp_path / "cards").mkdir()
    import json
    (tmp_path / "config.json").write_text(json.dumps(CFG))
    (tmp_path / "speakers.csv").write_text("id,name,title,text,image\na,Ann,Judge,,\nb,Bob,Author,,\n")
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
