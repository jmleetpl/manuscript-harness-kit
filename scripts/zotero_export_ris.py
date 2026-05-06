#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path


DEFAULT_DB_CANDIDATES = [
    Path.home() / "Zotero" / "zotero.sqlite",
    Path.home() / "Library" / "Application Support" / "Zotero" / "zotero.sqlite",
]

FIELD_MAP = {
    "publicationTitle": "JO",
    "journalAbbreviation": "J2",
    "volume": "VL",
    "issue": "IS",
    "pages": "SP",
    "DOI": "DO",
    "url": "UR",
    "publisher": "PB",
    "place": "CY",
}

RIS_TYPE_MAP = {
    "journalArticle": "JOUR",
    "book": "BOOK",
    "bookSection": "CHAP",
    "conferencePaper": "CPAPER",
    "report": "RPRT",
    "thesis": "THES",
    "webpage": "ELEC",
    "document": "GEN",
    "manuscript": "MANSCPT",
    "preprint": "UNPB",
}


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


def load_item(conn: sqlite3.Connection, item_id: int) -> dict | None:
    item = conn.execute(
        """
        SELECT i.itemID, i.key, it.typeName
        FROM items i
        JOIN itemTypes it ON i.itemTypeID = it.itemTypeID
        WHERE i.itemID = ?
        """,
        (item_id,),
    ).fetchone()
    if not item:
        return None

    data = {"itemID": item["itemID"], "key": item["key"], "typeName": item["typeName"]}
    fields = conn.execute(
        """
        SELECT f.fieldName, v.value
        FROM itemData d
        JOIN fields f ON d.fieldID = f.fieldID
        JOIN itemDataValues v ON d.valueID = v.valueID
        WHERE d.itemID = ?
        """,
        (item_id,),
    ).fetchall()
    for field in fields:
        data[field["fieldName"]] = field["value"]

    creators = conn.execute(
        """
        SELECT c.firstName, c.lastName, c.fieldMode, ic.orderIndex
        FROM itemCreators ic
        JOIN creators c ON ic.creatorID = c.creatorID
        WHERE ic.itemID = ?
        ORDER BY ic.orderIndex
        """,
        (item_id,),
    ).fetchall()
    data["creators"] = creators
    return data


def ris_lines(item: dict) -> str:
    ris_type = RIS_TYPE_MAP.get(item["typeName"], "GEN")
    lines = [f"TY  - {ris_type}"]
    for creator in item.get("creators", []):
        if creator["fieldMode"] == 1:
            author = creator["lastName"]
        else:
            author = ", ".join(part for part in [creator["lastName"], creator["firstName"]] if part)
        lines.append(f"AU  - {author}")

    if item.get("title"):
        lines.append(f"TI  - {item['title']}")
    if item.get("date"):
        lines.append(f"PY  - {str(item['date'])[:4]}")

    for field_name, ris_tag in FIELD_MAP.items():
        value = item.get(field_name)
        if value:
            lines.append(f"{ris_tag}  - {value}")
    if item.get("PMID"):
        lines.append(f"M3  - PMID:{item['PMID']}")

    lines.append(f"N1  - ZoteroKey:{item['key']}")
    lines.append("ER  - ")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Export local Zotero items to RIS.")
    parser.add_argument("--db", default=None, help="Path to zotero.sqlite")
    parser.add_argument("--item-id", action="append", type=int, default=[], help="Repeatable Zotero itemID")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    db_path = resolve_db(args.db)
    conn = connect(db_path)
    entries = []
    for item_id in args.item_id:
        item = load_item(conn, item_id)
        if item:
            entries.append(ris_lines(item))

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n\n".join(entries) + ("\n" if entries else ""), encoding="utf-8")
    print(out)
    print(f"exported_items={len(entries)}")


if __name__ == "__main__":
    main()
