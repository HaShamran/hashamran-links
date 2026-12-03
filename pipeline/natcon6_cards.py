"""Renders a speaker card (1600x900 PNG) for every speaker in natcon6/speakers.csv that has no card yet.

    python pipeline/natcon6_cards.py            # only missing cards
    python pipeline/natcon6_cards.py --all      # re-render every card

The headshot is natcon6/headshots/<id>.jpg (or .png/.webp); without one the card is text only. Speakers whose
`image` column names a ready-made graphic are skipped: drop that file into natcon6/cards/ instead.
Needs Playwright with Chromium.
"""
import argparse
import base64
import html
import mimetypes

from natcon6 import CARDS, DIR, card_file, load_speakers

SIZE = {"width": 1600, "height": 900}


def headshot(sp):
    for ext in ("jpg", "jpeg", "png", "webp"):
        p = DIR / "headshots" / f"{sp['id']}.{ext}"
        if p.exists():
            data = base64.b64encode(p.read_bytes()).decode()
            return f'<img class=p src="data:{mimetypes.guess_type(p.name)[0]};base64,{data}">'
    return ""


def card_html(sp):
    tpl = (DIR / "card.html").read_text(encoding="utf-8")
    return (tpl.replace("{{PHOTO}}", headshot(sp)).replace("{{NAME}}", html.escape(sp["name"]))
            .replace("{{TITLE}}", html.escape(sp.get("title", ""))))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args(argv)
    from playwright.sync_api import sync_playwright
    todo = [s for s in load_speakers() if not s.get("image") and (args.all or not (CARDS / card_file(s)).exists())]
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport=SIZE)
        for sp in todo:
            page.set_content(card_html(sp), wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            page.screenshot(path=str(CARDS / card_file(sp)), clip={"x": 0, "y": 0, **SIZE})
            print("card:", card_file(sp))
        browser.close()


if __name__ == "__main__":
    main()
