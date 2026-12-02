#!/usr/bin/env python3
"""고운돋움 서브셋 TTF 를 만든다 (fonts/GowunDodum-Regular.ttf 를 다시 만들 때 쓴다).

    python -I tools/build_font_subset.py <원본 GowunDodum-Regular.ttf> <출력 폴더>

출력 폴더에 두 파일이 생긴다.
  GowunDodum-Regular-ksx1001.ttf     완성형 한글 2,350자 + KS X 1001 기호 + 라틴/문장부호/호환 자모 (약 1.3 MB)
                                     ← 이 저장소 fonts/GowunDodum-Regular.ttf 로 쓰는 것
  GowunDodum-Regular-fullhangul.ttf  현대 한글 11,172자 전체 + 같은 기호 (약 7.0 MB)

글리프 외곽선, 글자 폭, 줄 높이는 원본과 같고 힌팅만 제거한다(Flutter 는 힌팅을 거의 쓰지 않는다).
OpenType 레이아웃 기능(GPOS)과 이름·저작권 정보는 그대로 둔다.
원본 OFL 에는 Reserved Font Name 지정이 없어 글꼴 이름은 바꾸지 않았다.

필요: pip install fonttools
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

if len(sys.argv) != 3:
    sys.exit(__doc__)
SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
cmap = set(TTFont(SRC).getBestCmap())


def ksx1001():
    """KS X 1001 의 한글 2,350자와 기호(로마자·전각·자모 등)를 euc-kr 코덱으로 구한다."""
    hangul, symbols = set(), set()
    for lead in range(0xB0, 0xC9):
        for trail in range(0xA1, 0xFF):
            try:
                hangul.add(ord(bytes([lead, trail]).decode("euc-kr")))
            except UnicodeDecodeError:
                pass
    for lead in range(0xA1, 0xAD):
        for trail in range(0xA1, 0xFF):
            try:
                symbols.add(ord(bytes([lead, trail]).decode("euc-kr")))
            except UnicodeDecodeError:
                pass
    return hangul, symbols


ks_hangul, ks_sym = ksx1001()
common = set()
for a, b in (
    (0x20, 0x7E),      # ASCII
    (0xA0, 0xFF),      # 라틴-1
    (0x2010, 0x2027),  # 문장부호
    (0x2030, 0x203E),
    (0x20A9, 0x20A9),  # ₩
    (0x20AC, 0x20AC),  # €
    (0x2190, 0x2199),  # 화살표
    (0x3130, 0x318F),  # 호환 자모
    (0x3000, 0x303F),  # CJK 기호
):
    common |= set(range(a, b + 1))
all_hangul = set(range(0xAC00, 0xD7A4))


def build(chars, path):
    want = sorted(c for c in chars if c in cmap)
    opts = subset.Options()
    opts.layout_features = ["*"]
    opts.name_IDs = ["*"]
    opts.name_languages = ["*"]
    opts.notdef_outline = True
    opts.hinting = False
    opts.glyph_names = False
    opts.legacy_kern = True
    opts.drop_tables += ["DSIG"]
    f = TTFont(SRC)
    s = subset.Subsetter(opts)
    s.populate(unicodes=want)
    s.subset(f)
    f.save(path)
    return len(want)


n1 = build(ks_hangul | ks_sym | common, OUT / "GowunDodum-Regular-ksx1001.ttf")
n2 = build(all_hangul | ks_sym | common, OUT / "GowunDodum-Regular-fullhangul.ttf")
print("ksx1001 chars", n1, "| fullhangul chars", n2)
print("KS hangul in font", len(ks_hangul & cmap), "/", len(ks_hangul),
      "| full hangul in font", len(all_hangul & cmap), "/ 11172")
