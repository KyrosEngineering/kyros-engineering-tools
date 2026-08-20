"""Pull the live tool pages from kyrosengineering.com/apps into this repo.

The tools are already published and free to use; this repo is their source. The
canonical copy currently lives on the web host, so the first population of the
repo is a fetch. After that, the repo is the source and the site is deployed
from it.

    python scripts/fetch_tools.py            # fetch everything into tools/
    python scripts/fetch_tools.py --dry-run  # show what it would do
    python scripts/fetch_tools.py --only power bom
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

BASE_URL = "https://kyrosengineering.com/apps"
REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = REPO_ROOT / "tools"

#: slug -> human name, as listed on the apps index page.
TOOLS = {
    "power": "Power Budget Calculator",
    "bom": "BOM Cost Estimator",
    "planner": "Architecture Planner",
    "firmwareviz": "FirmwareViz",
    "compliance": "Firmware Compliance Checker",
    "coverage": "Test Coverage Analyzer",
    "decoder": "Protocol Decoder",
    "timing": "Timing Diagram Editor",
    "eetoolbox": "EE Toolbox",
    "filter": "Filter Designer Pro",
    "sensor": "Sensor Signal Conditioner",
    "emc": "EMC Pre-Compliance Checker",
    "dfm": "DFM ScoreCard",
    "harness": "Wire Harness Designer",
    "regulatory": "Regulatory Pathway Finder",
}


def fetch(slug: str, timeout: int = 30) -> bytes:
    import requests
    url = f"{BASE_URL}/{slug}/"
    response = requests.get(url, timeout=timeout,
                            headers={"User-Agent": "kyros-engineering-tools/fetch"})
    response.raise_for_status()
    return response.content


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", nargs="*", metavar="SLUG",
                        help="fetch only these slugs")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    slugs = args.only or list(TOOLS)
    unknown = [s for s in slugs if s not in TOOLS]
    if unknown:
        sys.stderr.write(f"unknown slug(s): {', '.join(unknown)}\n")
        return 2

    failures = []
    for slug in slugs:
        target = TOOLS_DIR / slug / "index.html"
        if args.dry_run:
            print(f"would fetch {BASE_URL}/{slug}/ -> {target}")
            continue
        try:
            body = fetch(slug)
        except Exception as exc:                       # noqa: BLE001 - report and continue
            failures.append((slug, exc))
            print(f"FAILED {slug}: {exc}")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body)
        print(f"wrote {target} ({len(body)} bytes)")

    if failures:
        print(f"\n{len(failures)} of {len(slugs)} failed. "
              f"If the pages are JS-rendered or behind Cloudflare, copy the source "
              f"off the web host instead - this script is a convenience, not the "
              f"only path.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
