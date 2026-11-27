#!/usr/bin/env python3
"""Build Language/index.json, the list the app shows under Settings -> Language -> Download languages.

    python3 tools/build_language_index.py            # writes Language/index.json
    python3 tools/build_language_index.py --check    # only checks; exit 1 if index.json is out of date

Run it after adding or changing any file in Language/ and commit index.json together with the file.
The app downloads a language only when its size and SHA-256 match this index, so never edit index.json by hand.
Python 3, standard library only.
"""
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "Language"
FILE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,60}\.xml")
MAX_FILE = 1024 * 1024


def strings(text):
    root = ET.fromstring(text)
    if root.tag != "resources":
        raise ValueError("root element must be <resources>")
    return root.attrib, {el.get("name"): "".join(el.itertext()) for el in root.findall("string") if el.get("name")}


def clip(value, size):
    return " ".join((value or "").split())[:size]


def build():
    _, english = strings((ROOT / "en.xml").read_text(encoding="utf-8-sig"))
    entries = []
    for path in sorted(ROOT.glob("*.xml")):
        if not FILE.fullmatch(path.name):
            raise SystemExit(f"{path.name}: file name must be simple ASCII (letters, digits, - _ .)")
        data = path.read_bytes()
        if not 1 <= len(data) <= MAX_FILE:
            raise SystemExit(f"{path.name}: must be 1 byte to 1 MiB")
        text = data.decode("utf-8-sig")
        if "<!DOCTYPE" in text or "<!ENTITY" in text:
            raise SystemExit(f"{path.name}: DTD/entity declarations are not allowed")
        meta, theirs = strings(text)
        official = path.name == "en.xml"
        translated = sum(1 for k, v in theirs.items() if k in english and v.strip() and v != english[k])
        language = clip(meta.get("language"), 60)
        if not language:
            raise SystemExit(f'{path.name}: the header needs language="..."')
        entries.append(dict(
            file=path.name, language=language, locale=clip(meta.get("locale"), 16), country=clip(meta.get("country"), 40),
            translator=clip(meta.get("translator"), 60), description=clip(meta.get("description"), 240),
            app_version=clip(meta.get("app_version"), 20), official=official,
            translated=len(english) if official else translated, total=len(english),
            bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
        ))
    entries.sort(key=lambda e: (not e["official"], e["language"].lower()))
    return dict(schema_version=1, languages=entries)


def main():
    index = json.dumps(build(), indent=2, ensure_ascii=False) + "\n"
    target = ROOT / "index.json"
    if "--check" in sys.argv:
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        if current != index:
            print("Language/index.json is out of date. Run: python3 tools/build_language_index.py")
            return 1
        print("Language/index.json is up to date.")
        return 0
    target.write_text(index, encoding="utf-8")
    count = len(json.loads(index)["languages"])
    print(f"Wrote Language/index.json with {count} language file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
