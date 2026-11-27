#!/usr/bin/env python3
"""Check a GameSpace language file against the English template before merging it.

    python3 tools/check_language.py Language/es.xml            # report
    python3 tools/check_language.py Language/es.xml --credits  # also print the TRANSLATORS.md row

Uses the same rules as the app's importer: XML must parse, string names must exist in Language/en.xml, every
placeholder (%1$s, %d, %%, ...) must match the English text exactly, and the header should carry credit fields.
Exit code 1 when the app would refuse the file. Python 3, standard library only.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PLACEHOLDER = re.compile(r"%(\d+\$)?[-#+ 0,(]*\d*(\.\d+)?[sdfxXcbeEgGoh%]")
REQUIRED = ["language", "locale", "country", "translator", "description", "app_version"]


def load(path):
    text = Path(path).read_text(encoding="utf-8-sig")
    if "<!DOCTYPE" in text or "<!ENTITY" in text:
        raise SystemExit(f"{path}: DTD/entity declarations are not allowed")
    root = ET.fromstring(text)
    if root.tag != "resources":
        raise SystemExit(f"{path}: root element must be <resources>")
    strings = {}
    for el in root.findall("string"):
        name = el.get("name")
        if name:
            strings[name] = "".join(el.itertext())
    return root.attrib, strings


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    here = Path(__file__).resolve().parent.parent
    _, english = load(here / "Language" / "en.xml")
    meta, theirs = load(args[0])
    errors, warnings = [], []

    for field in REQUIRED:
        if not meta.get(field, "").strip():
            warnings.append(f'header: "{field}" is empty (translator credit / info)')
    if meta.get("translator", "").strip().lower() in ("", "your name"):
        warnings.append("header: translator name is missing")

    unknown = [n for n in theirs if n not in english]
    if unknown:
        warnings.append(f"{len(unknown)} unknown name(s) skipped by the app: {', '.join(unknown[:5])}{' ...' if len(unknown) > 5 else ''}")

    translated = 0
    for name, value in theirs.items():
        if name not in english:
            continue
        en = english[name]
        if value.strip() and value != en:
            translated += 1
        if not value.strip():
            continue
        want = sorted(m.group(0) for m in PLACEHOLDER.finditer(en))
        got = sorted(m.group(0) for m in PLACEHOLDER.finditer(value))
        if want != got:
            errors.append(f'"{name}": placeholders {want} expected, found {got}')

    total = len(english)
    pct = 100.0 * translated / total if total else 0
    print(f"{meta.get('language', '?')} ({meta.get('locale', '?')}) by {meta.get('translator', '?')} "
          f"for app {meta.get('app_version', '?')}: {translated}/{total} strings translated ({pct:.0f}%)")
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    if "--credits" in sys.argv:
        print(f"| {meta.get('language', '')} | `{meta.get('locale', '')}` | {meta.get('country', '')} | "
              f"{meta.get('translator', '')} | {meta.get('app_version', '')} | [`{Path(args[0]).name}`]({Path(args[0]).name}) |")
    if errors:
        print(f"\n{len(errors)} error(s): the app would refuse this file.")
        return 1
    print("OK: the app can import this file.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
