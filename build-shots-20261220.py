#!/usr/bin/env python3
"""Build shots/release-20261220 from the approved 1.1.7 store artwork."""
import hashlib
import json
import subprocess
from pathlib import Path

SITE = Path(__file__).resolve().parent
SRC = SITE.parent / 'docs/designs/store-previews-2026-12-20'
OUT = SITE / 'shots/release-20261220'
LOCALES = ['en', 'zh-Hans', 'zh-Hant', 'ja', 'ko', 'es', 'fr', 'de', 'pt-BR', 'ru', 'ar', 'hi', 'id']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dims(path):
    out = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', str(path)],
                         capture_output=True, text=True, check=True).stdout
    w = int(out.split('pixelWidth:')[1].split()[0])
    h = int(out.split('pixelHeight:')[1].split()[0])
    return w, h


def convert(src, dst, w, h):
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '82',
                    '-z', str(h), str(w), str(src), '--out', str(dst)],
                   capture_output=True, check=True)
    subprocess.run(['sips', '-z', str(h), str(w), str(dst)],
                   capture_output=True, check=True)


SPECS = [
    ('iphone', 'iphone/exports/{loc}/01-01-watch.png', '01', (660, 1434), '01'),
    ('iphone', 'iphone/exports/{loc}/05-04-replay.png', '04-replay', (660, 1434), '02'),
    ('iphone', 'iphone/exports/{loc}/04-06-summary-export.png', '06-summary-export', (660, 1434), '03'),
    ('ipad', 'ipad/exports/{loc}/02-02-transcript.png', '02-transcript', (1032, 1376), '01'),
    ('watch', 'watch/exports/{loc}/02-start.png', '02-start', (416, 496), '01'),
]

images = []
for loc in LOCALES:
    for platform, pattern, theme, size, number in SPECS:
        src = SRC / pattern.format(loc=loc)
        dst = OUT / platform / loc / f'{number}.jpg'
        convert(src, dst, *size)
        sw, sh = dims(src)
        ow, oh = dims(dst)
        assert (ow, oh) == size, (dst, ow, oh, size)
        images.append({
            'platform': platform, 'locale': loc, 'theme': theme,
            'source': f'docs/designs/store-previews-2026-12-20/{pattern.format(loc=loc)}',
            'sourceSha256': sha(src), 'sourceDimensions': [sw, sh],
            'output': f'shots/release-20261220/{platform}/{loc}/{number}.jpg',
            'outputSha256': sha(dst), 'outputDimensions': [ow, oh],
            'outputBytes': dst.stat().st_size,
        })

manifest = {
    'schemaVersion': 1,
    'releaseDate': '2026-12-21',
    'storeVersion': 'iOS 1.1.7',
    'sourceRoot': 'docs/designs/store-previews-2026-12-20',
    'keptMacScreenshots': 'shots/release-20261114/mac',
    'generator': 'build-shots-20261220.py (sips)',
    'imageCount': len(images),
    'totalBytes': sum(i['outputBytes'] for i in images),
    'evidenceStatement': '13 locales x (3 iPhone + 1 iPad + 1 Watch) from the approved 1.1.7 store previews',
    'images': images,
}
(OUT / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('built', len(images), 'images', manifest['totalBytes'], 'bytes')
