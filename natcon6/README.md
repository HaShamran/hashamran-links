# NatCon 6 speaker announcements (@NatConTalk)

Three posts a day (9:00, 13:00, 18:00 Eastern) until NatCon 6, Washington, DC, January 11–13, 2027, each with the
speaker's card. GitHub Actions (`natcon6.yml`) runs daily and whenever this folder changes; each run schedules the
next speakers in Buffer so up to 9 posts are always waiting. Buffer publishes them on time.

## Add speakers
Add rows to `speakers.csv`, in posting order:

| column | |
|---|---|
| id | short unique id, e.g. `vance`. Never change it once posted. |
| name, title | used in the post text and on the card |
| text | optional: the full post text, overriding the template in `config.json` (`\n` for a new line) |
| image | optional: a ready-made graphic in `cards/`. Leave empty to render `cards/<id>.png` from `card.html` with `headshots/<id>.jpg` |

## Files
- `config.json`: times, time zone, first/last day, queue size, template, optional link.
- `scheduled.json`: every post sent to Buffer (never edit by hand; a speaker in here is never posted again).
- `status.json`: last run's counts and alerts. Alerts also open a "NatCon 6 posts alert" issue.

## One-time setup
Connect @NatConTalk in Buffer (free plan allows 3 channels). The `BUFFER_API_KEY` secret is shared with `social.yml`.
Check it: Actions → natcon6 → Run workflow → check.
