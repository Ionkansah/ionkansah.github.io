"""Open each Streamlit app, wake it if it is asleep, and check it loads without errors.

Used by .github/workflows/keep-apps-awake.yml. Run locally with:
    pip install playwright && python -m playwright install chromium
    python scripts/wake_apps.py
"""
import sys

from playwright.sync_api import TimeoutError as PlaywrightTimeout
from playwright.sync_api import sync_playwright

APPS = {
    "Credit risk scorecard": "https://credit-scorecard-ion.streamlit.app/",
    "Pump failure dashboard": "https://pumpfailureprediction-bi95cz.streamlit.app/",
    "Term deposit targeting": "https://term-deposit-predictive-model-by-ion.streamlit.app/",
    "Tweet topic classifier": "https://ion-multi-class-classification.streamlit.app/",
    "NETs clinical registry": "https://nets-demo-isaac.streamlit.app/",
}
WAKE_BUTTON = "Yes, get this app back up"


def check(page, name: str, url: str) -> bool:
    page.goto(url, wait_until="domcontentloaded", timeout=90_000)
    page.wait_for_timeout(5_000)
    button = page.get_by_role("button", name=WAKE_BUTTON)
    if button.count():
        print(f"{name}: asleep, waking it")
        button.first.click()
        try:
            page.get_by_text(WAKE_BUTTON).wait_for(state="detached", timeout=180_000)
        except PlaywrightTimeout:
            print(f"{name}: still starting after 3 minutes")
    # The app itself runs inside an iframe at /~/+/; open it directly to check for errors.
    page.goto(url.rstrip("/") + "/~/+/", wait_until="domcontentloaded", timeout=180_000)
    try:
        page.locator('[data-testid="stMain"], [data-testid="stAppViewContainer"]').first.wait_for(timeout=180_000)
        page.wait_for_timeout(20_000)  # let the first run (and model training) finish
    except PlaywrightTimeout:
        print(f"{name}: did not load within 3 minutes")
        return False
    errors = page.locator('[data-testid="stException"]').count()
    title = page.title()
    if errors:
        print(f"{name}: loaded but shows {errors} error(s) ({title})")
        return False
    print(f"{name}: awake ({title})")
    return True


def main() -> int:
    ok = True
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        for name, url in APPS.items():
            try:
                ok = check(page, name, url) and ok
            except Exception as exc:  # noqa: BLE001
                print(f"{name}: check failed: {exc}")
                ok = False
        browser.close()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
