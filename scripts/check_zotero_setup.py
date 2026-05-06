#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path


DEFAULT_DB_CANDIDATES = [
    Path.home() / "Zotero" / "zotero.sqlite",
    Path.home() / "Library" / "Application Support" / "Zotero" / "zotero.sqlite",
]

DEFAULT_PROFILE_CANDIDATES = [
    Path.home() / "Library" / "Application Support" / "Zotero" / "profiles.ini",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Check whether a local Zotero setup is available.")
    parser.add_argument("--db", default=None, help="Optional explicit zotero.sqlite path")
    parser.add_argument("--profiles-ini", default=None, help="Optional explicit profiles.ini path")
    args = parser.parse_args()

    db_candidates = [Path(args.db)] if args.db else DEFAULT_DB_CANDIDATES
    profile_candidates = [Path(args.profiles_ini)] if args.profiles_ini else DEFAULT_PROFILE_CANDIDATES

    db_found = next((p for p in db_candidates if p.exists()), None)
    profile_found = next((p for p in profile_candidates if p.exists()), None)

    print("Zotero setup check")
    print(f"- sqlite found: {bool(db_found)}")
    if db_found:
        print(f"  - db path: {db_found}")
    print(f"- profiles.ini found: {bool(profile_found)}")
    if profile_found:
        print(f"  - profiles.ini path: {profile_found}")

    if db_found:
        print("- RIS export/search support: available")
    else:
        print("- RIS export/search support: unavailable until a Zotero sqlite path is configured")

    print("- Word live citation insertion: requires Zotero Word plugin on the user's machine")


if __name__ == "__main__":
    main()
