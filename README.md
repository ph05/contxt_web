# contxt.app

## Run Guide

From this folder, serve the site on your Mac the way GitHub Pages does (it needs only Python 3):

```bash
python3 serve.py
```

Then open http://127.0.0.1:8000. Stop it with Ctrl+C.

## What it is

The website for Contxt, an iPhone app for logging what you tried and sharing it with the people you know. GitHub Pages publishes this repository's `main` at contxt.app.

- The landing page, the Privacy Policy, Terms of Service, Community Guidelines, the Consumer Health Data Privacy Policy, Report an intimate image, and Support.
- `/beta`, the page that leads to the TestFlight test.
- The pages behind links shared from the app: `/refer/…`, `/post/…`, `/user/…` and `/question/…`. Pages has no rewrites, so it answers them with `404.html`, and `link.js` shows the matching page (`refer.html`, `post.html`, `user.html` or `question.html`).
- `.well-known/apple-app-site-association`, which lets those links open the app and lets password managers tie a login to contxt.app, and `.well-known/security.txt`.
- `_config.yml` tells Pages to publish `.well-known` and to leave this README and `serve.py` off the site.

The fonts are Jost and Newsreader, under the SIL Open Font License (`fonts/`).
