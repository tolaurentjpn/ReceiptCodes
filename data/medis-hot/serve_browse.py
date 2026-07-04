#!/usr/bin/env python3
"""Build browse data if needed and serve the HOT master browser locally."""

from __future__ import annotations

import argparse
import http.server
import socketserver
import subprocess
import sys
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BROWSE_DIR = ROOT / "browse"
DB = BROWSE_DIR / "hot_master.db"
BUILD = ROOT / "build_browse_data.py"


def ensure_data() -> None:
    if DB.exists():
        return
    print("Browse database not found — building from Shift_JIS source …")
    subprocess.check_call([sys.executable, str(BUILD)], cwd=ROOT)


def main() -> None:
    parser = argparse.ArgumentParser(description="Browse MEDIS HOT master locally")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--rebuild", action="store_true", help="Force rebuild SQLite/CSV")
    parser.add_argument("--no-open", action="store_true", help="Do not open browser")
    args = parser.parse_args()

    if args.rebuild and DB.exists():
        DB.unlink()

    ensure_data()

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=str(BROWSE_DIR), **kw)

    url = f"http://127.0.0.1:{args.port}/"
    print(f"Serving HOT browser at {url}")
    print("Press Ctrl+C to stop.")

    if not args.no_open:
        webbrowser.open(url)

    with socketserver.TCPServer(("127.0.0.1", args.port), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
