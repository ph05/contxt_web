"""Serve this folder on your Mac the way GitHub Pages serves contxt.app.

    python3 serve.py [port]       (default 8000; then open http://127.0.0.1:8000)

Like Pages: /privacy serves privacy.html, a folder serves its index.html, anything else that isn't
a file answers 404 with 404.html, and an extensionless file such as the association file goes out
as application/octet-stream. Names match case as Pages does (/Privacy answers 404), though the Mac's
disk doesn't. Files the site doesn't publish answer 404 too: this script, the README, _config.yml,
auth/ (the account email page, which waits for Firebase Hosting) and names that start with a dot
or an underscore, except .well-known.
"""
from __future__ import annotations

import http.server
import os
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
UNPUBLISHED = {"serve.py", "README.md", "_config.yml", "auth"}


def published(path: Path) -> bool:
    rel = path.relative_to(ROOT).parts
    if not rel or rel[0] in UNPUBLISHED:
        return False
    return all(not (p.startswith((".", "_")) and p != ".well-known") for p in rel)


def exact(path: Path) -> bool:
    """The path is a file, not a link, whose every part is spelled as on disk, case included."""
    if not path.is_file() or path.resolve() != path:
        return False
    here = ROOT
    for part in path.relative_to(ROOT).parts:
        if part not in os.listdir(here):
            return False
        here = here / part
    return True


def resolve(url_path: str) -> Path | None:
    raw = unquote(urlsplit(url_path).path)
    target = Path(os.path.normpath(ROOT / raw.lstrip("/")))
    if target != ROOT and ROOT not in target.parents:
        return None
    candidates = [target / "index.html"] if raw.endswith("/") else [target, target.with_name(target.name + ".html"),
                                                                     target / "index.html"]
    for c in candidates:
        if exact(c) and published(c):
            return c
    return None


class Pages(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_head(self):
        found = resolve(self.path)
        status = 200
        if found is None:
            found, status = ROOT / "404.html", 404
        ctype = self.guess_type(str(found))
        data = found.read_bytes()
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self._body = data
        return None

    def do_GET(self):
        self.send_head()
        self.wfile.write(self._body)

    def do_HEAD(self):
        self.send_head()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print(f"Serving {ROOT} at http://127.0.0.1:{port}", flush=True)
    http.server.ThreadingHTTPServer(("127.0.0.1", port), Pages).serve_forever()
