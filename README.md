# ionkansah.github.io

Portfolio site of Isaac Opoku Nkansah, data scientist: **https://ionkansah.github.io/**

A single static page (HTML, CSS and a few lines of JavaScript), served by GitHub Pages. Fonts are self-hosted (Bricolage Grotesque and Source Serif 4, SIL Open Font License).

```
index.html                 the page
assets/css/site.css        styles
assets/js/site.js          small enhancements; the page works without JavaScript
assets/img/                portrait, project screenshots, link preview image, favicon
assets/fonts/              self-hosted fonts and their licences
scripts/wake_apps.py       opens each Streamlit app and wakes it if it is asleep
.github/workflows/         Pages deployment and the keep-awake schedule
```

## Keep-awake job

Free Streamlit apps sleep after a period without visitors. The `Keep Streamlit apps awake` workflow opens each app every eight hours and presses the wake button if needed. It fails, and GitHub emails a notice, if an app shows an error after loading. Run it by hand from the **Actions** tab with **Run workflow**.

GitHub pauses scheduled workflows in a repository that has had no commits for 60 days. If that happens, re-enable it from the Actions tab.
