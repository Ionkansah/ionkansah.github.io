"""Build assets/Opoku Isaac CV.pdf from _cv/cv.html.

Run from the repository root:
    pip install playwright && python -m playwright install chromium
    python _cv/build.py
"""
import os
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "Opoku Isaac CV.pdf"

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROME_PATH"), args=["--allow-file-access-from-files"])
    page = browser.new_page()
    page.goto((ROOT / "_cv" / "cv.html").as_uri())
    page.evaluate("document.fonts.ready")
    page.pdf(path=str(OUT), prefer_css_page_size=True, print_background=True, tagged=True)
    browser.close()
pages = len(re.findall(rb"/Type\s*/Page\b", OUT.read_bytes()))
print(f"{OUT.name}: {pages} page(s)")
if pages != 1:
    raise SystemExit("The CV has run onto another page. Cut some words and build again.")
