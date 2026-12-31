"""Make the screens' own typeface from two open ones: letters from Exo 2, digits for clocks and setpoints from Oxanium
(both SIL Open Font License 1.1, fonts/NeoCockpit-OFL.txt).

    python3 tools/make_fonts.py <folder>    the unpacked npm packages @fontsource/exo-2 and @fontsource/oxanium under it

The npm packages hold a typeface cut into subsets. This puts every glyph into one TrueType file, scaled so a capital is
0.711 of the size and a line 1.17 of it, which the layouts are worked out with (packages/looks/), and gives every digit
the same width so a running timer keeps still.
"""
import glob
import sys
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
UPM, CAP, ASCENT, DESCENT = 2048, 1456, 1900, -500


def make(name, style, sources, target, narrow=1.0):
    glyphs, metrics, cmap = {'.notdef': TTGlyphPen(None).glyph()}, {'.notdef': (UPM // 2, 0)}, {}
    fonts = [TTFont(path) for path in sources]
    digits = max(f['hmtx'][f.getBestCmap()[ord(d)]][0] for f in fonts for d in '023456789' if ord(d) in f.getBestCmap())
    for font in fonts:
        scale = CAP / (0.69 * font['head'].unitsPerEm)  # a capital of either typeface is 0.69 of its size
        shapes = font.getGlyphSet()
        for code, glyph in font.getBestCmap().items():
            if code in cmap:
                continue
            width, shift = font['hmtx'][glyph][0], 0
            if chr(code) in '0123456789':
                shift, width = (digits - width) / 2, digits
            pen = TTGlyphPen(None)
            whole = DecomposingRecordingPen(shapes)
            shapes[glyph].draw(whole)
            whole.replay(TransformPen(pen, (scale * narrow, 0, 0, scale, shift * scale * narrow, 0)))
            key = f'u{code:04X}'
            glyphs[key], cmap[code] = pen.glyph(), key
            metrics[key] = (round(width * scale * narrow), 0)
    build = FontBuilder(UPM, isTTF=True)
    build.updateHead(created=3881260800, modified=3881260800)  # the same file from every run
    build.setupGlyphOrder(list(glyphs))
    build.setupCharacterMap(cmap)
    build.setupGlyf(glyphs)
    table = build.font['glyf']
    build.setupHorizontalMetrics({key: (width, getattr(table[key], 'xMin', 0) or 0) for key, (width, _) in metrics.items()})
    build.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT)
    build.setupNameTable({'familyName': name, 'styleName': str(style), 'uniqueFontIdentifier': f'{name}-{style}',
                          'fullName': f'{name} {style}', 'psName': f'{name}-{style}', 'version': 'Version 1.0',
                          'copyright': 'Copyright 2013 The Exo 2 Project Authors; Copyright 2019 The Oxanium Project Authors',
                          'licenseDescription': 'SIL Open Font License, Version 1.1'})
    build.setupOS2(sTypoAscender=ASCENT, sTypoDescender=DESCENT, sTypoLineGap=0, usWinAscent=ASCENT,
                   usWinDescent=-DESCENT, sCapHeight=CAP, usWeightClass=style)
    build.setupPost()
    build.font.recalcTimestamp = False
    build.save(target)
    print(target.name, len(cmap), 'characters,', target.stat().st_size, 'bytes')


def subsets(folder, family, weight, names):
    found = [path for name in names for path in glob.glob(f'{folder}/**/{family}-{name}-{weight}-normal.woff2', recursive=True)]
    if not found:
        raise SystemExit(f'no {family} {weight} under {folder}')
    return found


def main():
    folder = sys.argv[1]
    # As narrow as the words were in Tessera's Roboto, so every translation fits where it did.
    for weight, narrow in ((400, 0.92), (500, 0.92), (700, 0.895)):
        make('NeoCockpit', weight, subsets(folder, 'exo-2', weight, ('latin', 'latin-ext', 'extra', 'cyrillic', 'cyrillic-ext')),
             ROOT / f'fonts/NeoCockpit-{weight}.ttf', narrow=narrow)
    make('NeoDigits', 500, subsets(folder, 'oxanium', 500, ('latin', 'latin-ext')), ROOT / 'fonts/NeoDigits-500.ttf', narrow=0.93)


if __name__ == '__main__':
    main()
