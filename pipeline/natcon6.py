"""NatCon 6 speaker announcements for @NatConTalk: three a day, each with the speaker's card, until the conference
(Washington, DC, January 11–13, 2027). Runs daily in GitHub Actions (.github/workflows/natcon6.yml).

Each run keeps Buffer's queue topped up: it schedules the next speakers, in speakers.csv order, into the next free
slots (9:00, 13:00, 18:00 Eastern by default) until `queue_ahead` posts are waiting. Buffer's free plan holds 10
scheduled posts per channel, and Buffer publishes them on time even if this workflow runs late or not at all for
up to three days. A speaker is never scheduled twice: natcon6/scheduled.json records every post sent to Buffer.

Usage:
    python pipeline/natcon6.py              # schedule (needs BUFFER_API_KEY)
    python pipeline/natcon6.py --dry-run    # decide and print, send nothing
    python pipeline/natcon6.py --check      # check the Buffer key, the channel, every card URL; send a test alert

Inputs in natcon6/: config.json (times, dates, text template), speakers.csv (id,name,title,handle,image; a `text` column
is ignored: every post uses the one template; `image` is a file in natcon6/cards/, default <id>.png) and
do_not_post.csv (id or name; never posted while listed). Nothing is posted when no listed speaker is ready. Cards are served by GitHub Pages
at PAGES_URL/natcon6/cards/<file>, which is where Buffer fetches them.
"""
import argparse
import html
import csv
import datetime as dt
import json
import os
import re
import sys
from zoneinfo import ZoneInfo

import requests

import tweets
from common import PAGES_URL, ROOT, iso, load_json, parse_iso, save_json, utcnow

DIR = ROOT / "natcon6"
CARDS = DIR / "cards"
STATE_FILE = DIR / "scheduled.json"
STATUS_FILE = DIR / "status.json"
LEAD = dt.timedelta(minutes=20)  # never schedule a post sooner than this


def load_config():
    return load_json(DIR / "config.json")


def load_speakers(path=None):
    with open(path or DIR / "speakers.csv", encoding="utf-8-sig", newline="") as f:
        rows = [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]
    rows = [r for r in rows if r.get("id") and r.get("name")]
    ids = [r["id"] for r in rows]
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        raise ValueError(f"speakers.csv has duplicate ids: {dupes}")
    return rows


def card_file(sp):
    return sp.get("image") or f"{sp['id']}.png"


def card_url(sp):
    return f"{PAGES_URL}/natcon6/cards/{card_file(sp)}"


def load_blocked(path=None):
    """Names and ids in do_not_post.csv, lowercased. A speaker here is never scheduled, even if listed."""
    try:
        with open(path or DIR / "do_not_post.csv", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        return set()
    return {(r.get(k) or "").strip().lower() for r in rows for k in ("id", "name")} - {""}


# Hadar, 2026-12-04: never post a sitting senator or member of Congress unless Hadar approved that person
# (approved column in speakers.csv set to "yes").
OFFICIAL = re.compile(r"\b(senator|sen\.|rep\.|representative|congressman|congresswoman|member of congress)", re.I)


def is_official(sp):
    return bool(OFFICIAL.search(f"{sp.get('name', '')} {sp.get('title', '')}"))


def needs_approval(sp):
    return is_official(sp) and sp.get("approved", "").strip().lower() != "yes"


def is_blocked(sp, blocked):
    return sp["id"].lower() in blocked or sp["name"].lower() in blocked or needs_approval(sp)


# Hadar, 2026-12-11: only people listed as speakers on the official site are posted. The site lists session
# chairs (and anyone else) after a "Session Chairs" heading; they are not speakers.
SITE_URL = "https://nationalconservatism.org/natcon-6-2027/"
HONORIFIC = re.compile(r"^(senator|sen|rep|hon|fr|dr)\.?\s+", re.I)
SNAPSHOT = DIR / "site_speakers.txt"
PRESENTER = re.compile(r'<a[^>]+href="[^"]*/presenters/([^/"]+)/?"[^>]*>(.*?)</a>', re.I | re.S)


def name_key(name):
    """First initial and last name, lowercased, without honorifics or middle names: "Hon. Elbridge A. Colby" and
    "Elbridge Colby" are the same person."""
    words = HONORIFIC.sub("", " ".join(name.replace("-", " ").split())).lower().split()
    return (words[0][0], words[-1]) if words else None


def parse_site_speakers(page):
    """name_key of everyone in the site's speaker list, stopping at the Session Chairs heading."""
    page = re.split(r"session\s+chairs", page, maxsplit=1, flags=re.I)[0]
    keys = set()
    for slug, text in PRESENTER.findall(page):
        keys.add(name_key(slug))
        text = re.sub(r"<[^>]+>", " ", html.unescape(text))
        text = re.split(r"featured speaker|beaconsfield|honoree", text, flags=re.I)[0]
        keys.add(name_key(text))
    keys.discard(None)
    return keys


def snapshot_speakers(path=None):
    """The speaker list saved in natcon6/site_speakers.txt (one presenter slug per line), or None if missing."""
    try:
        lines = (path or SNAPSHOT).read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return None
    keys = {name_key(l) for l in lines if l.strip() and not l.startswith("#")} - {None}
    return keys or None


def site_speakers():
    """The official speaker list: the live page if it can be read, else the saved copy in site_speakers.txt.
    None if neither is available (then nothing new is scheduled)."""
    try:
        r = requests.get(SITE_URL, timeout=60, headers={"User-Agent": "Mozilla/5.0 (natcon6 poster)"})
        r.raise_for_status()
        keys = parse_site_speakers(r.text)
        if len(keys) >= 10:  # a page with almost no speakers is a block or a broken page, not a real list
            return keys
        print(f"speaker list: page read ({r.status_code}, {len(r.text)} bytes) but only {len(keys)} speakers found",
              file=sys.stderr)
    except requests.RequestException as e:
        print(f"speaker list: {e}", file=sys.stderr)
    print("speaker list: using natcon6/site_speakers.txt", file=sys.stderr)
    return snapshot_speakers()


def compose(sp, cfg):
    """The one fixed post text (config.json `template`); only the name, title and X handle change."""
    title = f", {sp['title']}," if sp.get("title") else ""
    handle = sp.get("handle", "").lstrip("@")
    text = cfg["template"].format(name=sp["name"], title=title, handle=f" (@{handle})" if handle else "")
    return text.strip()


def ready(sp, cfg, blocked):
    return (not is_blocked(sp, blocked) and (CARDS / card_file(sp)).exists()
            and tweets.tweet_weight(compose(sp, cfg)) <= tweets.MAX_WEIGHT)


def slots(cfg, start_after):
    """Every posting slot after `start_after` up to last_day, as aware UTC datetimes, in order."""
    tz = ZoneInfo(cfg["timezone"])
    day = dt.date.fromisoformat(cfg["first_day"])
    last = dt.date.fromisoformat(cfg["last_day"])
    times = [dt.time.fromisoformat(t) for t in cfg["slots"]]
    while day <= last:
        for t in times:
            at = dt.datetime.combine(day, t, tzinfo=tz).astimezone(dt.timezone.utc)
            if at > start_after:
                yield at
        day += dt.timedelta(days=1)


MAX_TRIES = 3  # a post X refused is requeued into the next free slot, up to this many attempts in all


def posted_ids(log):
    """Speakers that are scheduled or posted. A speaker whose post failed goes back into the queue, unless it
    already failed MAX_TRIES times."""
    fails = {}
    for e in log:
        if e.get("failed"):
            fails[e["id"]] = fails.get(e["id"], 0) + 1
    return {e["id"] for e in log if not e.get("failed")} | {i for i, n in fails.items() if n >= MAX_TRIES}


def plan(speakers, log, cfg, now, blocked=frozenset()):
    """The (speaker, due time) pairs to schedule now: the next listed speakers that are not on the do-not-post
    list and have a card, in list order. A speaker without a card yet keeps its place and goes once it has one."""
    done = posted_ids(log)
    taken = {e["due"] for e in log}
    waiting = sum(1 for e in log if parse_iso(e["due"]) > now)
    todo = [s for s in speakers if s["id"] not in done and ready(s, cfg, blocked)]
    out = []
    room = max(0, cfg["queue_ahead"] - waiting)
    free = (s for s in slots(cfg, now + LEAD) if iso(s) not in taken)
    for sp, at in zip(todo, free):
        if len(out) >= room:
            break
        out.append((sp, at))
    return out


def status(speakers, log, cfg, now, blocked=frozenset()):
    """Plain-English warnings (empty when all is well), plus counts for natcon6/status.json."""
    done = posted_ids(log)
    held = [s["name"] for s in speakers if s["id"] not in done and is_blocked(s, blocked)]
    left = [s for s in speakers if s["id"] not in done and not is_blocked(s, blocked)]
    open_slots = [s for s in slots(cfg, now + LEAD) if iso(s) not in {e["due"] for e in log}]
    waiting = [e for e in log if parse_iso(e["due"]) > now]
    alerts = []
    if len(left) > len(open_slots):
        alerts.append(f"{len(left)} speakers are still to be scheduled but only {len(open_slots)} slots are left "
                      f"before {cfg['last_day']}. The last {len(left) - len(open_slots)} in speakers.csv won't be posted.")
    if not speakers:
        alerts.append("natcon6/speakers.csv has no speakers yet.")
    elif not left and not waiting and len(open_slots) > 0:
        alerts.append("Every speaker in speakers.csv has been posted. Add more speakers to keep posting.")
    for s in left:
        if tweets.tweet_weight(compose(s, cfg)) > tweets.MAX_WEIGHT:
            alerts.append(f"The post for {s['name']} ({s['id']}) is longer than 280 characters.")
        if not (CARDS / card_file(s)).exists():
            alerts.append(f"No card for {s['name']}: add natcon6/cards/{card_file(s)}.")
    held_officials = [s["name"] for s in speakers if s["id"] not in done and needs_approval(s)]
    return {"checked_at": iso(now), "speakers": len(speakers), "do_not_post": held,
            "held_until_hadar_approves": held_officials,
            "posted": [f"{e['name']}: {e.get('link') or e.get('live_at')}" for e in log if e.get("status") == "sent"],
            "failed": [f"{e['name']} at {e['due']}: {e['failed']}" for e in log if e.get("failed")], "scheduled": len(log), "waiting_in_buffer":
            len(waiting), "left": len(left), "open_slots": len(open_slots), "alerts": alerts}


def card_is_up(sp):
    try:
        r = requests.head(card_url(sp), timeout=30, allow_redirects=True)
        return r.ok and r.headers.get("content-type", "").startswith("image/")
    except requests.RequestException:
        return False


def run(dry_run=False, now=None, buffer=None, is_up=card_is_up):
    cfg = load_config()
    now = now or utcnow()
    speakers = load_speakers()
    log = load_json(STATE_FILE, [])
    blocked = load_blocked()
    listed = site_speakers()
    not_listed = [] if listed is None else [s for s in speakers if name_key(s["name"]) not in listed]
    blocked = blocked | {s["id"].lower() for s in not_listed}
    by_id = {s["id"]: s for s in speakers}
    cancelled, cancel_failed = [], []
    for e in list(log):  # a speaker put on hold after being queued: take the post back out of Buffer
        sp = by_id.get(e["id"], {"id": e["id"], "name": e.get("name", "")})
        if parse_iso(e["due"]) > now + dt.timedelta(minutes=2) and e.get("buffer_id") and is_blocked(sp, blocked):
            if dry_run:
                print(json.dumps({"would_cancel": e["id"]}))
                continue
            try:
                buffer = buffer or tweets.Buffer()
                buffer.delete_post(e["buffer_id"])
                log.remove(e)
                save_json(STATE_FILE, log)
                cancelled.append(e["name"])
                print(json.dumps({"cancelled": e["id"]}))
            except tweets.BufferError as err:
                cancel_failed.append(f"{e['name']} ({err})")
    todo = [] if listed is None else plan(speakers, log, cfg, now, blocked)
    sent, skipped = [], []
    channel = None
    for sp, at in todo:
        text = compose(sp, cfg)
        entry = {"id": sp["id"], "name": sp["name"], "due": iso(at), "text": text, "image": card_url(sp)}
        if not is_up(sp):
            skipped.append(sp["id"])
            continue  # its card isn't on GitHub Pages yet; the next run tries again
        if dry_run:
            print(json.dumps({"would_schedule": entry}, ensure_ascii=False))
            continue
        if channel is None:
            buffer = buffer or tweets.Buffer()
            channel = buffer.x_channel_id(cfg["handle"])
        entry["buffer_id"] = buffer.schedule(channel, text, entry["due"], entry["image"])
        entry["scheduled_at"] = iso(now)
        log.append(entry)
        save_json(STATE_FILE, log)  # after every post, so a later failure never causes a repeat
        sent.append(entry)
        print(json.dumps({"scheduled": entry}, ensure_ascii=False))
    st = status(speakers, log, cfg, now, blocked)
    st["cancelled_in_buffer"] = cancelled
    st["not_listed_as_speaker"] = [s["name"] for s in not_listed]
    if listed is None:
        st["alerts"].insert(0, f"Could not read the speaker list at {SITE_URL}, so nothing new was scheduled. "
                               "Posts already in Buffer still go out.")
    for c in cancel_failed:
        st["alerts"].insert(0, f"Could not remove the queued post for {c} from Buffer. Delete it in Buffer by hand.")
    if cancelled:
        alert("NatCon 6 poster removed queued posts for: " + ", ".join(cancelled))
    if skipped and not st["alerts"]:
        st["alerts"].append(f"The card for {skipped[0]} is not reachable at {PAGES_URL}/natcon6/cards/ yet.")
    if not dry_run and any(not e.get("reported") and parse_iso(e["due"]) <= now for e in log):
        buffer = buffer or tweets.Buffer()
        for msg in notify_live([e for e in log if parse_iso(e["due"]) <= now], buffer):
            print(json.dumps({"whatsapp": msg}, ensure_ascii=False))
        save_json(STATE_FILE, log)
    if not dry_run:
        save_json(STATUS_FILE, st)
    print(json.dumps(st, ensure_ascii=False, indent=2))
    return sent, st


def whatsapp(text, phone=None, key=None):
    """Sends Hadar a WhatsApp message through CallMeBot's free API. Needs the WHATSAPP_PHONE and
    CALLMEBOT_APIKEY secrets; without them it does nothing. Returns True when sent."""
    phone = phone or os.environ.get("WHATSAPP_PHONE", "").strip()
    key = key or os.environ.get("CALLMEBOT_APIKEY", "").strip()
    if not (phone and key):
        return False
    try:
        r = requests.get("https://api.callmebot.com/whatsapp.php",
                         params={"phone": phone, "apikey": key, "text": text}, timeout=60)
        return r.ok
    except requests.RequestException:
        return False


def telegram(text, token=None, chat=None):
    """Sends the alert through a Telegram bot (free). Needs the TELEGRAM_BOT_TOKEN secret; TELEGRAM_CHAT_ID is
    optional (else the last chat that messaged the bot). Without a token it does nothing. Returns True when sent."""
    token = token or os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat = chat or os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token:
        return False
    try:
        if not chat:  # no chat id set: use whoever last messaged the bot (Hadar sends it "hi" once)
            up = requests.get(f"https://api.telegram.org/bot{token}/getUpdates", timeout=60).json()
            if not up.get("ok"):
                print(f"Telegram getUpdates: {up.get('description')}", file=sys.stderr)
                return False
            chats = [u[k]["chat"]["id"] for u in up.get("result", []) for k in ("message", "my_chat_member") if k in u]
            if not chats:
                print("Telegram: nobody has messaged the bot yet (send it 'hi')", file=sys.stderr)
                return False
            chat = chats[-1]
        r = requests.post(f"https://api.telegram.org/bot{token}/sendMessage",
                          data={"chat_id": chat, "text": text}, timeout=60)
        if not r.ok:
            print(f"Telegram sendMessage: {r.status_code} {r.text[:200]}", file=sys.stderr)
        return r.ok
    except (requests.RequestException, ValueError) as e:
        print(f"Telegram: {type(e).__name__}", file=sys.stderr)
        return False


def alert(text):
    """Sends the alert on every channel that has its secrets set (Telegram, WhatsApp). True if any got it."""
    return any([telegram(text), whatsapp(text)])


def notify_live(log, buffer, send=alert):
    """For every post whose time has come and that has not been reported yet, asks Buffer whether it went out and
    sends a WhatsApp: a link when it is live, the reason when it failed. Posts still sending wait for the next run.
    Returns the messages sent."""
    sent = []
    for e in log:
        if e.get("reported") or not e.get("buffer_id"):
            continue
        try:
            st = buffer.post_status(e["buffer_id"])
        except tweets.BufferError:
            continue
        status = str(st.get("status") or "").lower()
        if status == "sent":
            e["status"], e["live_at"], e["link"] = "sent", st.get("sentAt"), st.get("externalLink")
            msg = f"Live on @NatConTalk: {e['name']}\n{st.get('externalLink') or ''}".strip()
        elif status == "error":
            reason = (st.get("error") or {}).get("message", "no reason given")
            e["status"], e["failed"] = "error", reason  # posted_ids() puts this speaker back in the queue
            msg = f"NatCon 6 post FAILED: {e['name']} ({reason}). It will be retried in the next free slot."
        else:
            continue
        if send(msg):
            sent.append(msg)
        e["reported"] = status  # recorded even when no alert channel is set up, so status.json shows it
    return sent


def check():
    cfg = load_config()
    speakers = load_speakers()
    out = {"speakers": len(speakers)}
    try:
        out["channel_id"] = tweets.Buffer().x_channel_id(cfg["handle"])
    except tweets.BufferError as e:
        out["buffer_error"] = str(e)
    out["cards_missing_online"] = [s["id"] for s in speakers if not card_is_up(s)]
    out["test_alert_sent"] = alert("NatCon 6 poster check: live alerts for @NatConTalk will arrive here.")
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if "channel_id" in out else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    if args.check:
        return check()
    try:
        run(dry_run=args.dry_run)
    except tweets.BufferError as e:
        print(f"Buffer: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
