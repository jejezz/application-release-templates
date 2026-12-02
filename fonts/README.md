# fonts/

앱에 복사해 넣는 글꼴 원본입니다. 앱의 `assets/fonts/`와 `assets/licenses/`로 복사합니다.

| 파일 | 설명 |
| --- | --- |
| `GowunDodum-Regular.ttf` | 고운돋움 Regular **서브셋**(약 1.3 MB). 완성형 한글 2,350자(KS X 1001) + KS X 1001 기호 + 라틴·숫자·문장부호·화살표·호환 자모·₩/€. 파일 이름은 원본과 같게 두었습니다. |
| `OFL-GowunDodum.txt` | SIL Open Font License 1.1 전문. 앱에서는 `assets/licenses/gowun-dodum.txt`로 둡니다. |

## 서브셋이라는 점

- 원본(Google Fonts `ofl/gowundodum`, 7.2 MB)에서 글리프를 골라낸 파일입니다. 외곽선, 글자 폭, 줄 높이(ascent 1160 / descent -288)는 원본과 같고 힌팅만 뺐습니다. OpenType 레이아웃 기능(GPOS)과 이름·저작권 정보는 남겼습니다.
- 원본 OFL 머리말에 Reserved Font Name 지정이 없어 글꼴 이름은 그대로 `Gowun Dodum`입니다. OFL은 수정본(서브셋 포함) 배포를 허용하며, 라이선스 전문과 저작권 표시를 함께 두는 조건은 그대로입니다.
- KS X 1001에 없는 음절(예: 똠, 쀍, 뷁, 힣)은 이 파일에 없어 [fonts.md](../conventions/fonts.md)의 폴백 글꼴로 표시됩니다. 일반 문장에는 드뭅니다. 앱이 통제하지 않는 문자열은 시스템 글꼴로 표시한다는 규칙(§3)과도 맞습니다.
- 다시 만들거나 전체 한글 11,172자 버전(7.0 MB)이 필요하면 `python -I tools/build_font_subset.py <원본.ttf> <출력 폴더>`를 씁니다(`pip install fonttools` 필요).
