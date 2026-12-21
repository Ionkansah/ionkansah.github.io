"""Build assets/Opoku Isaac CV.pdf from _cv/cv.html.

Run from the repository root:
    pip install playwright && python -m playwright install chromium
    python _cv/build.py
"""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "Opoku Isaac CV.pdf"

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROME_PATH"), args=["--allow-file-access-from-files"])
    page = browser.new_page()
    page.goto((ROOT / "_cv" / "cv.html").as_uri())
    page.evaluate("document.fonts.ready")
    height_mm = page.evaluate("document.body.scrollHeight") / 96 * 25.4
    page.pdf(path=str(OUT), prefer_css_page_size=True, print_background=True, tagged=True)
    browser.close()
print(f"{OUT.name}: content is {height_mm:.0f} mm tall (A4 is 297)")
