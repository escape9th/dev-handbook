"""Optional local browser test; pip install playwright && python -m playwright install chromium."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright, expect


def check(root):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for width in (320, 390, 1280):
                page = browser.new_page(viewport={"width": width, "height": 800})
                page.goto((root / "index.html").as_uri())
                expect(page.locator(".card:visible")).to_have_count(9)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), f"root overflow at {width}"
                hrefs = page.locator(".grid .card").evaluate_all("cards => cards.map(c => c.href)")
                page.locator("#chapter-search").fill("TCP")
                expect(page.locator(".card:visible")).to_have_count(1)
                expect(page.locator(".card:visible")).to_contain_text("计算机网络")
                page.locator("#chapter-search").fill("zz-no-results")
                expect(page.locator("#no-chapters")).to_be_visible()
                page.locator("#clear-search").click()
                expect(page.locator(".card:visible")).to_have_count(9)
                for href in hrefs:
                    page.goto(href)
                    heading = page.locator("h1").text_content()
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), f"{heading} overflow at {width}"
                    if width <= 900:
                        toc = page.locator("details.mobile-toc")
                        expect(toc).to_be_visible()
                        toc.locator("summary").click()
                        links = toc.locator("a").evaluate_all("links => links.map(a=>a.hash)")
                        assert links and all(page.evaluate("id=>!!document.getElementById(id.slice(1))", link) for link in links), f"broken anchors: {heading}"
                        toc.locator("a").first.click()
                        assert '#' in page.url
                    else:
                        expect(page.locator("nav")).to_be_visible()
                page.close()
            print("Browser smoke passed: 9 chapters at 320, 390 and 1280px; search and mobile section links.")
        finally:
            browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    check(parser.parse_args().root.resolve())
