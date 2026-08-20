"""Remove the Google Analytics / Tag Manager snippet from the repo copies.

Two reasons, both real:

1. Anyone who forks or self-hosts these pages would report traffic into the Kyros
   GA4 property, contaminating numbers that are already hard to read.
2. An open-source repo that ships a third-party tracking beacon reads badly to
   the exact audience this repo is for.

The live site keeps its analytics - it is deployed separately. This only touches
the copies in this repository.

    python scripts/strip_analytics.py
    python scripts/strip_analytics.py --check     # exit 1 if any tag remains
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = REPO_ROOT / "tools"

PATTERNS = (
    # <script async src="https://www.googletagmanager.com/gtag/js?id=..."></script>
    re.compile(r"[ \t]*<script[^>]*googletagmanager\.com[^>]*>\s*</script>\s*",
               re.IGNORECASE),
    # the inline gtag('config', 'G-XXXX') bootstrap block
    re.compile(r"[ \t]*<script>\s*window\.dataLayer.*?</script>\s*",
               re.IGNORECASE | re.DOTALL),
    # noscript GTM iframe, if present
    re.compile(r"[ \t]*<noscript>\s*<iframe[^>]*googletagmanager\.com.*?</noscript>\s*",
               re.IGNORECASE | re.DOTALL),
    # In-app event calls, already guarded by a typeof check. Inert once the
    # loader is gone, but a leftover reference reads like a beacon.
    re.compile(r"^[ \t]*if \(typeof gtag === ['\"]function['\"]\)\s*gtag\(.*?\);[ \t]*\r?\n",
               re.MULTILINE),
)

LEFTOVER = re.compile(r"googletagmanager\.com|gtag\(|G-[A-Z0-9]{8,}|GTM-[A-Z0-9]{6,}")


def strip(text: str) -> str:
    for pattern in PATTERNS:
        text = pattern.sub("", text)
    return text


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="report remaining tags instead of stripping")
    args = parser.parse_args(argv)

    files = sorted(TOOLS_DIR.glob("*/index.html"))
    if not files:
        sys.stderr.write(f"no tool pages under {TOOLS_DIR}. "
                         f"Run scripts/fetch_tools.py first.\n")
        return 2

    dirty = []
    for path in files:
        original = path.read_text(encoding="utf-8", errors="replace")

        if args.check:
            if LEFTOVER.search(original):
                dirty.append(path)
            continue

        cleaned = strip(original)
        if cleaned != original:
            path.write_text(cleaned, encoding="utf-8")
            print(f"stripped {path.relative_to(REPO_ROOT)}")
        if LEFTOVER.search(cleaned):
            dirty.append(path)

    if dirty:
        print(f"\n{len(dirty)} file(s) still contain analytics markers:")
        for path in dirty:
            print(f"  {path.relative_to(REPO_ROOT)}")
        return 1

    print(f"clean - {len(files)} file(s), no analytics tags.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
