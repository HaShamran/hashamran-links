# NatCon 6 speaker announcements (@NatConTalk)

Three posts a day (9:00, 13:00, 18:00 Eastern) until NatCon 6, Washington, DC, January 11–13, 2027, each with the
speaker's card. GitHub Actions (`natcon6.yml`) runs daily and whenever this folder changes; each run schedules the
next speakers in Buffer so up to 9 posts are always waiting. Buffer publishes them on time.

## Speaker list (`speakers.csv`)
Only speakers on this list are posted, top to bottom. If no listed speaker is ready, nothing is posted.

| column | |
|---|---|
| id | short unique id, e.g. `lee`. Never change it once posted. |
| name, title, handle | the only parts of the post that change (title and handle may be empty) |
| image | the speaker's banner in `cards/` (default `<id>.png`). A speaker without a banner keeps their place and is posted once it is added. |

Every post uses the one template in `config.json`, worded as Hadar set it (2026-12-03), based on @NatConTalk's NatCon 5 announcements:
`We are excited to announce: {name} (@{handle}), {title}, will address NatCon 6 in Washington, DC, January 11-13.`
`Don't miss the conservative event of the year! Register here: https://nationalconservatism.org/natcon-6-2027/`

Names and titles follow nationalconservatism.org/natcon-6-2027; handles were checked on X.

## Not to post (`do_not_post.csv`)
Anyone here (by id or name) is never posted, even if they are on the speaker list, until their row is deleted.
Currently: Banks, Carr, Knowles, Jim Jordan.

## Files
- `config.json`: times, time zone, first/last day, queue size, template, optional link.
- `scheduled.json`: every post sent to Buffer (never edit by hand; a speaker in here is never posted again).
- `status.json`: last run's counts and alerts. Alerts also open a "NatCon 6 posts alert" issue.

## One-time setup
Connect @NatConTalk in Buffer (free plan allows 3 channels). The `BUFFER_API_KEY` secret is shared with `social.yml`.
Check it: Actions → natcon6 → Run workflow → check.

## Live alerts
A few minutes after each slot, the workflow asks Buffer what went out and messages Hadar once per post:
"Live on @NatConTalk: <name>" with the link, or "NatCon 6 post FAILED: <name> (<reason>)". It sends on every
channel whose secrets are set:
- Telegram (free): create a bot with @BotFather, add its token as `TELEGRAM_BOT_TOKEN`, and send the bot "hi" once.
  `TELEGRAM_CHAT_ID` is optional; without it alerts go to the last chat that messaged the bot.
- WhatsApp via CallMeBot (free, but its bot was full in Dec 2026): `WHATSAPP_PHONE` and `CALLMEBOT_APIKEY`.
Without any of them, posting works and alerts are skipped.

## Senators and members of Congress
Hadar (2026-12-04): never post a sitting senator or member of Congress without Hadar's explicit approval. Any speaker
whose name or title says Senator, Sen., Rep., Representative, Congressman or Congresswoman is held automatically. To post
one, Hadar approves that person and their `approved` column in speakers.csv is set to `yes`. If someone is put on hold
after their post was queued, the next run deletes that post from Buffer.

## Only listed speakers

Every run reads the Confirmed Speakers list at https://nationalconservatism.org/natcon-6-2027/ (Hadar, 2026-12-11).
Anyone in speakers.csv who isn't on it, including session chairs, is held, and a post already queued in Buffer for
them is taken back out. If the page can't be read from GitHub Actions, the saved copy in site_speakers.txt is used
instead (refresh it when speakers are added); if neither is available, nothing new is scheduled. status.json lists the held people under `not_listed_as_speaker`.
