# ionkansah.github.io

Portfolio site of Isaac Opoku Nkansah, data scientist: **https://ionkansah.github.io/**

A static site (HTML, CSS and a few lines of JavaScript), served by GitHub Pages. Fonts are self-hosted (Bricolage Grotesque and Source Serif 4, SIL Open Font License).

```
index.html                 the page
assets/css/site.css        styles
assets/js/site.js          small enhancements; the page works without JavaScript
assets/img/                portrait, project screenshots, link preview image, favicon
assets/fonts/              self-hosted fonts and their licences
case-studies/              longer write-ups, one folder each
assets/Opoku Isaac CV.pdf  the CV behind the download buttons
_cv/                       CV source and build script (not published by Jekyll)
scripts/wake_apps.py       opens each Streamlit app and wakes it if it is asleep
.github/workflows/         Pages deployment and the keep-awake schedule
```

## Keep-awake job

Free Streamlit apps sleep after a period without visitors. The `Keep Streamlit apps awake` workflow opens each app every eight hours and presses the wake button if needed. It fails, and GitHub emails a notice, if an app shows an error after loading. Run it by hand from the **Actions** tab with **Run workflow**.

GitHub pauses scheduled workflows in a repository that has had no commits for 60 days. If that happens, re-enable it from the Actions tab.

## Updating the CV

Edit `_cv/cv.html`, then run `python _cv/build.py` from the repository root. It rebuilds the PDF and prints the page height, which must stay at 297 mm for one page.

## Visit counter

Both pages load [GoatCounter](https://www.goatcounter.com/), which uses no cookies. Links with `data-goatcounter-click` (CV downloads, app links, YouTube) are counted as clicks. The dashboard is at https://ionkansah.goatcounter.com.
