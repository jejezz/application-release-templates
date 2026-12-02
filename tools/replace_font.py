#!/usr/bin/env python3
"""Flutter 앱의 서울남산체를 고운돋움(SIL OFL)으로 바꾼다.

    python -I tools/replace_font.py [--dry-run|--apply] <앱 저장소 폴더>

기본은 --dry-run (바뀔 내용만 출력). --apply 로 실제로 쓴다. 두 번 실행해도 결과가 같다(멱등).
원본 글꼴과 라이선스는 이 저장소의 fonts/GowunDodum-Regular.ttf, fonts/OFL-GowunDodum.txt.

하는 일
  1. assets/fonts/seoul_namsan_*.ttf, assets/licenses/seoul-namsan.txt 삭제
  2. 같은 폴더에 GowunDodum-Regular.ttf, gowun-dodum.txt 추가
  3. pubspec.yaml 의 `family: SeoulNamsan` 블록을 고운돋움 한 줄로 교체
  4. 추적 중인 텍스트 파일의 문구 치환 (SeoulNamsan→GowunDodum, 파일 이름, README 글꼴 크레딧 등)
  5. 리포트: FontWeight 사용 횟수, w300 여부, 자동으로 못 바꾼 namsan|남산 참조(파일:줄)

줄바꿈(CRLF/LF)은 파일마다 그대로 두고 UTF-8 로 읽고 쓴다. 외부 파일에서 코드를 실행하지 않는다.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
FONT_SRC = HERE / "fonts" / "GowunDodum-Regular.ttf"
LICENSE_SRC = HERE / "fonts" / "OFL-GowunDodum.txt"

NEW_FONT = "GowunDodum-Regular.ttf"
NEW_LICENSE = "gowun-dodum.txt"

FAMILY_BLOCK = [
    "- family: GowunDodum",
    "  fonts:",
    "    - { asset: assets/fonts/GowunDodum-Regular.ttf, weight: 400 }",
]

CREDIT_EN = "- Font: [Gowun Dodum](https://github.com/yangheeryu/Gowun-Dodum) (SIL Open Font License)"
CREDIT_KO = "- 글꼴: [고운돋움](https://github.com/yangheeryu/Gowun-Dodum) (SIL OFL)"

TEXT_EXT = {".dart", ".md", ".yaml", ".yml", ".html", ".css", ".arb", ".txt", ".json", ".toml", ".xml", ".plist", ".gradle", ".kts"}
SKIP_PARTS = ("/.dart_tool/", "/build/", "/third_party/", "/node_modules/")


def git_files(root: Path):
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout
    return [p for p in out.decode("utf-8").split("\0") if p]


def read_text(path: Path):
    raw = path.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    try:
        text = raw[3:].decode("utf-8") if bom else raw.decode("utf-8")
    except UnicodeDecodeError:
        return None, False
    return text, bom


def write_text(path: Path, text: str, bom: bool):
    data = text.encode("utf-8")
    path.write_bytes((b"\xef\xbb\xbf" + data) if bom else data)


def replace_pubspec_family(text: str):
    """`- family: SeoulNamsan` 블록(들여쓰기가 더 깊은 줄들)을 고운돋움 블록으로 바꾼다."""
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    out, i, changed = [], 0, False
    while i < len(lines):
        m = re.match(r"^(\s*)- family:\s*SeoulNamsan\s*$", lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        indent = m.group(1)
        j = i + 1
        while j < len(lines):
            ln = lines[j]
            if ln.strip() == "":
                break
            lead = len(ln) - len(ln.lstrip())
            if lead <= len(indent):
                break
            j += 1
        out.extend(indent + b for b in FAMILY_BLOCK)
        i, changed = j, True
    return nl.join(out), changed


_LOOP_RE = re.compile(
    r"^([ \t]*)for \(final (\w+) in \[(?:'(?:regular|bold|extra_bold|light)'(?:,\s*)?)+\]\) \{\r?\n"
    r"((?:\1[ \t]+.*\r?\n)+?)\1\}\r?\n",
    re.M,
)


def collapse_weight_loops(text: str):
    """굵기별로 글꼴 파일을 읽던 for 반복문을 고운돋움 한 파일을 읽는 코드로 합친다.

        for (final f in ['regular', 'bold', 'extra_bold']) {
          app.addFont(bytes('assets/fonts/seoul_namsan_$f.ttf'));
        }
    →   app.addFont(bytes('assets/fonts/GowunDodum-Regular.ttf'));
    """
    count = 0

    def fix(m):
        nonlocal count
        indent, var, body = m.group(1), m.group(2), m.group(3)
        marker = "seoul_namsan_$%s.ttf" % var
        marker2 = "seoul_namsan_${%s}.ttf" % var
        if marker not in body and marker2 not in body:
            return m.group(0)
        count += 1
        body = body.replace(marker, NEW_FONT).replace(marker2, NEW_FONT)
        out = []
        for ln in body.splitlines(keepends=True):
            out.append(ln[2:] if ln.startswith(indent + "  ") else ln)  # 한 단계 내어쓰기
        return "".join(out)

    return _LOOP_RE.sub(fix, text), count


def replace_text(rel: str, text: str):
    """문구 치환. (새 텍스트, 바뀐 규칙 이름 목록) 을 돌려준다."""
    rules = []
    text, n_loops = collapse_weight_loops(text)
    if n_loops:
        rules.append(f"weight loop×{n_loops}")

    def sub(pattern, repl, flags=0, name=None):
        nonlocal text
        new, n = re.subn(pattern, repl, text, flags=flags)
        if n:
            text = new
            rules.append(name or pattern)

    if rel.endswith(("pubspec.yaml",)):
        text2, ch = replace_pubspec_family(text)
        if ch:
            text, _ = text2, rules.append("pubspec family block")
    # README 글꼴 크레딧
    # CRLF 파일에서도 맞도록 줄 끝은 `(?=\r?$)` 로 본다
    sub(r"^- Font: \[SeoulNamsan\]\([^)]*\) \(Seoul Metropolitan Government\)[ \t]*(?=\r?$)", CREDIT_EN, re.M, "credit(en)")
    sub(r"^- 글꼴: \[서울남산체\]\([^)]*\) \(서울특별시\)[ \t]*(?=\r?$)", CREDIT_KO, re.M, "credit(ko)")
    # HTML @font-face: 700/800 선언을 지우고 400 은 새 파일로
    sub(r"^[ \t]*@font-face \{ font-family: \"SeoulNamsan\"; font-weight: (?:700|800);[^\r\n]*\}\r?\n", "", re.M, "css 700/800 removed")
    sub(r"seoul_namsan_regular\.ttf", NEW_FONT, name="regular file")
    sub(r"seoul-namsan\.txt", NEW_LICENSE, name="license file")
    sub(r"SeoulNamsan 400/700/800", "GowunDodum 400", name="weights text")
    sub(r"SeoulNamsan 400 / 700 / 800", "GowunDodum 400", name="weights text 2")
    sub(r"SeoulNamsan", "GowunDodum", name="SeoulNamsan→GowunDodum")
    sub(r"서울남산체", "고운돋움", name="서울남산체→고운돋움")
    return text, rules


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("app", type=Path)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--dry-run", action="store_true", help="기본값")
    g.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    root = a.app.resolve()
    apply = a.apply
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if not FONT_SRC.exists() or not LICENSE_SRC.exists():
        sys.exit(f"원본이 없다: {FONT_SRC} / {LICENSE_SRC}")
    if FONT_SRC.read_bytes()[:4] != b"\x00\x01\x00\x00":
        sys.exit("fonts/GowunDodum-Regular.ttf 가 TrueType 이 아니다")

    files = git_files(root)
    mode = "APPLY" if apply else "DRY-RUN"
    print(f"[{mode}] {root}")

    # 1/2. 글꼴 파일 삭제·추가
    namsan_fonts = [f for f in files if re.search(r"(^|/)assets/fonts/seoul_namsan_[^/]*\.ttf$", f)]
    namsan_lic = [f for f in files if re.search(r"(^|/)assets/licenses/seoul-namsan\.txt$", f)]
    font_dirs = sorted({Path(f).parent.as_posix() for f in namsan_fonts})
    lic_dirs = sorted({Path(f).parent.as_posix() for f in namsan_lic})
    for f in namsan_fonts + namsan_lic:
        if not (root / f).exists():  # 이미 지워졌다(멱등)
            continue
        print(f"  delete  {f}")
        if apply:
            (root / f).unlink()
    for d in font_dirs:
        dst = root / d / NEW_FONT
        print(f"  add     {d}/{NEW_FONT}" + ("  (이미 있음)" if dst.exists() else ""))
        if apply and not dst.exists():
            dst.write_bytes(FONT_SRC.read_bytes())
    if not lic_dirs and font_dirs:
        # 라이선스 파일이 원래 없던 앱: 새로 두되 pubspec 에 등록됐는지 사람이 확인해야 한다
        lic_dirs = [(Path(font_dirs[0]).parent / "licenses").as_posix()]
        print("  WARN    기존 서울남산체 라이선스 파일이 없다 → 새로 만든다. pubspec 의 assets 에 등록됐는지 확인할 것")
    for d in lic_dirs:
        dst = root / d / NEW_LICENSE
        print(f"  add     {d}/{NEW_LICENSE}" + ("  (이미 있음)" if dst.exists() else ""))
        if apply and not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(LICENSE_SRC.read_bytes())

    # 3/4. 텍스트 치환
    changed = 0
    weights = {}
    for rel in files:
        p = root / rel
        if p.suffix.lower() not in TEXT_EXT or not p.exists():
            continue
        if any(s in "/" + rel for s in SKIP_PARTS):
            continue
        if rel in namsan_lic or rel in namsan_fonts:
            continue
        text, bom = read_text(p)
        if text is None:
            continue
        if p.suffix == ".dart":
            for w in re.findall(r"FontWeight\.(w\d+|bold|normal)", text):
                weights[w] = weights.get(w, 0) + 1
        if not re.search(r"namsan|남산", text, re.I):
            continue
        new, rules = replace_text(rel, text)
        if new != text:
            changed += 1
            print(f"  edit    {rel}  [{', '.join(rules)}]")
            if apply:
                write_text(p, new, bom)

    # 5. 리포트
    print(f"  files edited: {changed}")
    if weights:
        print("  FontWeight 사용: " + ", ".join(f"{k}×{v}" for k, v in sorted(weights.items())))
    if "w300" in weights:
        print("  >>> 굵기 300 앱: 고운돋움에는 300 이 없어 보통 굵기로 보인다")

    # 남은 참조 (apply 후에는 디스크 기준, dry-run 에서는 예상 결과 기준으로 보려면 --apply 해서 본다)
    left = []
    for rel in git_files(root):
        p = root / rel
        if not p.exists() or p.suffix.lower() not in TEXT_EXT:
            continue
        if any(s in "/" + rel for s in SKIP_PARTS):
            continue
        text, _ = read_text(p)
        if text is None:
            continue
        for n, ln in enumerate(text.splitlines(), 1):
            if re.search(r"namsan|남산", ln, re.I):
                left.append(f"{rel}:{n}: {ln.strip()[:150]}")
    if apply:
        print(f"  남은 참조 {len(left)}건 (직접 처리 필요)")
        for x in left:
            print("    " + x)
    else:
        print("  (남은 참조는 --apply 뒤에 출력된다)")


if __name__ == "__main__":
    main()
