#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build a release catalog from real ZIP assets; never modifies pack contents."""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

MAX_SIZE = 64 * 1024 * 1024
VERSION = re.compile(r'[0-9]+\.[0-9]+\.[0-9]+')
# Pack kind -> manifest file that must sit at the ZIP root (the app detects the type from it).
MANIFESTS = {'character': 'mascot.json', 'mtp': 'mtp.json', 'music': 'music.json', 'barrage': 'barrage.json'}
MUSIC_FILE = re.compile(r'[a-z0-9][a-z0-9_.-]{0,80}\.(mp3|ogg|m4a|aac|flac|wav|opus)')


def check_music(filename, z, data):
    """Same rules as the app's music pack importer: listed tracks only, safe audio names, nothing else."""
    tracks = data.get('tracks') or []
    if not re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,47}', str(data.get('id', ''))) or not 1 <= len(tracks) <= 40:
        raise ValueError(f'{filename}: music.json needs an id and 1 to 40 tracks')
    names = {n.rsplit('/', 1)[-1].lower() for n in z.namelist() if not n.endswith('/')}
    for t in tracks:
        f = str(t.get('file', '')).lower()
        if not MUSIC_FILE.fullmatch(f) or f not in names:
            raise ValueError(f'{filename}: track file {f!r} is missing or not an allowed audio name')
    extra = [n for n in names if n != 'music.json' and not n.endswith(('.txt', '.md')) and not MUSIC_FILE.fullmatch(n)]
    if extra:
        raise ValueError(f'{filename}: unexpected files {extra[:3]}')


def build(assets, version, plan):
    if not VERSION.fullmatch(version):
        raise ValueError('Version must use major.minor.patch')
    if not 1 <= len(plan) <= 100:
        raise ValueError('Expected 1 to 100 entries')
    ids, files, packs, sums = set(), set(), [], []
    for item in plan:
        pack_id, kind, filename = item['id'], item['kind'], item['filename']
        if not re.fullmatch(r'[a-z0-9_-]{1,64}', pack_id) or pack_id in ids:
            raise ValueError('Invalid or duplicate pack ID')
        if kind not in MANIFESTS:
            raise ValueError(f'Unsupported pack kind {kind!r} (use {", ".join(MANIFESTS)})')
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,110}\.zip', filename) or filename in files:
            raise ValueError('Invalid or duplicate ZIP filename')
        if not VERSION.fullmatch(item['version']):
            raise ValueError('Invalid individual pack version')
        if not item['name'].strip() or len(item['name']) > 100:
            raise ValueError('Invalid display name')
        path = assets / filename
        size = path.stat().st_size
        if not 1 <= size <= MAX_SIZE:
            raise ValueError(f'{filename}: size must be 1 byte to 64 MiB')
        with zipfile.ZipFile(path) as z:
            manifest = MANIFESTS[kind]
            if manifest not in z.namelist():
                if kind != 'mtp' or not z.namelist() or z.namelist()[0] != 'companion.json':
                    raise ValueError(f'{filename}: missing root {manifest}')
                marker = json.loads(z.read('companion.json'))
                if marker.get('format') != 1 or marker.get('mtp') != 'mtp.zip':
                    raise ValueError(f'{filename}: invalid companion marker')
                expected = {'companion.json', 'mtp.zip'} | {p['file'] for p in marker['characters']}
                if set(z.namelist()) != expected or len(z.namelist()) != len(expected):
                    raise ValueError(f'{filename}: unexpected companion contents')
                manifest = 'companion.json'
            if z.testzip():
                raise ValueError(f'{filename}: damaged ZIP')
            data = json.loads(z.read(manifest))
            if kind == 'music':
                check_music(filename, z, data)
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            for chunk in iter(lambda: stream.read(65536), b''):
                digest.update(chunk)
        sha = digest.hexdigest()
        packs.append(dict(id=pack_id, kind=kind, name=item['name'], version=item['version'],
                          origin='official', filename=filename, sha256=sha, bytes=size))
        sums.append(f'{sha}  {filename}\n')
        ids.add(pack_id)
        files.add(filename)
    catalog = dict(schema_version=1, version=version, packs=packs)
    (assets / 'packs.json').write_text(json.dumps(catalog, indent=2) + '\n', encoding='utf-8')
    (assets / 'SHA256SUMS.txt').write_text(''.join(sums), encoding='utf-8')
    return catalog


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assets', required=True, type=Path)
    parser.add_argument('--version', required=True)
    parser.add_argument('--plan', type=Path, default=Path(__file__).resolve().parents[1] / 'release-plan.json')
    args = parser.parse_args()
    try:
        result = build(args.assets, args.version, json.loads(args.plan.read_text(encoding='utf-8')))
    except (ValueError, OSError, KeyError, zipfile.BadZipFile) as error:
        parser.exit(1, f'Catalog not generated: {error}\n')
    print(f"Generated catalog {result['version']} with {len(result['packs'])} verified ZIP assets.")
