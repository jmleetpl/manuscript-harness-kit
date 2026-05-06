#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sqlite3
from pathlib import Path


DEFAULT_DB_CANDIDATES = [
    Path.home() / "Zotero" / "zotero.sqlite",
    Path.home() / "Library" / "Application Support" / "Zotero" / "zotero.sqlite",
]


def resolve_db(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit)
    for candidate in DEFAULT_DB_CANDIDATES:
        if candidate.exists():
            return candidate
    raise FileNotFoundError("No Zotero sqlite database found. Pass --db explicitly.")


def connect(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def get_items(conn: sqlite3.Connection, query: str, limit: int) -> list[dict]:
    sql = """
    WITH item_fields AS (
      SELECT
        i.itemID,
        i.key,
        i.libraryID,
        it.typeName,
        MAX(CASE WHEN f.fieldName='title' THEN v.value END) AS title,
        MAX(CASE WHEN f.fieldName='publicationTitle' THEN v.value END) AS publicationTitle,
        MAX(CASE WHEN f.fieldName='date' THEN v.value END) AS date,
        MAX(CASE WHEN f.fieldName='DOI' THEN v.value END) AS doi,
        MAX(CASE WHEN f.fieldName='PMID' THEN v.value END) AS pmid,
        MAX(CASE WHEN f.fieldName='url' THEN v.value END) AS url
      FROM items i
      JOIN itemTypes it ON i.itemTypeID = it.itemTypeID
      LEFT JOIN itemData d ON i.itemID = d.itemID
      LEFT JOIN fields f ON d.fieldID = f.fieldID
      LEFT JOIN itemDataValues v ON d.valueID = v.valueID
      GROUP BY i.itemID
    )
    SELECT * FROM item_fields
    WHERE
      LOWER(COALESCE(title,'')) LIKE '%' || LOWER(?) || '%'
      OR LOWER(COALESCE(publicationTitle,'')) LIKE '%' || LOWER(?) || '%'
      OR LOWER(COALESCE(doi,'')) LIKE '%' || LOWER(?) || '%'
      OR LOWER(COALESCE(pmid,'')) LIKE '%' || LOWER(?) || '%'
    ORDER BY itemID DESC
    LIMIT ?
    """
    rows = conn.execute(sql, (query, query, query, query, limit)).fetchall()
    results: list[dict] = []
    for row in rows:
        creators = conn.execute(
            """
            SELECT c.firstName, c.lastName, c.fieldMode, ic.orderIndex
            FROM itemCreators ic
            JOIN creators c ON ic.creatorID = c.creatorID
            WHERE ic.itemID = ?
            ORDER BY ic.orderIndex
            """,
            (row["itemID"],),
        ).fetchall()
        creator_names = []
        for creator in creators:
            if creator["fieldMode"] == 1:
                creator_names.append(creator["lastName"])
            else:
                creator_names.append(" ".join(part for part in [creator["firstName"], creator["lastName"]] if part))
        results.append(
            {
                "itemID": row["itemID"],
                "key": row["key"],
                "libraryID": row["libraryID"],
                "typeName": row["typeName"],
                "title": row["title"] or "",
                "publicationTitle": row["publicationTitle"] or "",
                "date": row["date"] or "",
                "doi": row["doi"] or "",
                "pmid": row["pmid"] or "",
                "url": row["url"] or "",
                "creators": creator_names,
            }
        )
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Search a local Zotero sqlite database.")
    parser.add_argument("query", help="Title, DOI, PMID, or journal fragment")
    parser.add_argument("--db", default=None, help="Path to zotero.sqlite")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    db_path = resolve_db(args.db)
    conn = connect(db_path)
    rows = get_items(conn, args.query, args.limit)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return

    print(f"db={db_path}")
    for idx, row in enumerate(rows, start=1):
        creators = ", ".join(row["creators"][:6])
        print(f"[{idx}] itemID={row['itemID']} key={row['key']} type={row['typeName']}")
        print(f"    title: {row['title']}")
        if row["publicationTitle"]:
            print(f"    source: {row['publicationTitle']}")
        if row["date"] or row["doi"] or row["pmid"]:
            print(f"    date: {row['date']} | DOI: {row['doi']} | PMID: {row['pmid']}")
        if creators:
            print(f"    creators: {creators}")
    if not rows:
        print("No matches found.")


if __name__ == "__main__":
    main()
