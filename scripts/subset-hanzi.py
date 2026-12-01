"""Build public/fonts/hanzi-site.woff2: the hanzi of the tiles, from Noto Sans SC.

Usage: python3 scripts/subset-hanzi.py path/to/NotoSansSC[wght].ttf
The variable font is in https://github.com/google/fonts (ofl/notosanssc). The file written holds only
the CJK characters the tiles can show (run this again whenever a new hanzi is used on a tile), at one
weight (500). Requires fontTools and brotli (pip install fonttools brotli).
"""
import glob
import sys

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

import re

# Tiles only: the long word lists (data/book.ts, the textbook comparison) are set in other fonts, and
# from data/topics.ts the tiles show just the words listed for each situation, not the rest.
SKIP = ('book.ts', 'book-fixes.json', 'topics.ts')
text = ''.join(
    open(f, encoding='utf-8').read()
    for f in glob.glob('src/**/*.*', recursive=True)
    if f.endswith(('.astro', '.ts', '.json')) and not f.endswith(SKIP)
)
topics = open('src/data/topics.ts', encoding='utf-8').read()
for block in re.findall(r'"words": \[(.*?)\]', topics, flags=re.S):
    text += ''.join(re.findall(r'"hanzi": "([^"]+)"', block))
cjk = ''.join(sorted({c for c in text if '　' <= c <= '鿿' or '＀' <= c <= '￯'}))

font = TTFont(sys.argv[1])
font = instancer.instantiateVariableFont(font, {'wght': 500})
opts = subset.Options()
opts.flavor = 'woff2'
opts.layout_features = ['*']
sub = subset.Subsetter(opts)
sub.populate(text=cjk)
sub.subset(font)
font.flavor = 'woff2'
font.save('public/fonts/hanzi-site.woff2')
print(f'{len(cjk)} CJK characters → public/fonts/hanzi-site.woff2')
