# 글꼴 전략

## 현재 상태

- 기본 글꼴은 **고운돋움**(Gowun Dodum, SIL OFL 1.1)입니다. 이 저장소의
  `fonts/`에 `GowunDodum-Regular.ttf`와 라이선스 `OFL-GowunDodum.txt`를 둡니다.
  - 이전에는 서울남산체를 썼습니다. 서울시 서울서체 안내가 "판매·유상양도·무단배포는
    허용되지 않음"이라 글꼴 파일을 저장소나 설치 파일에 넣어 배포할 수 없어 교체했습니다.
    OFL은 라이선스 전문과 저작권 표시를 함께 두면 번들 배포를 허용합니다.
  - `fonts/`의 TTF는 **KS X 1001 서브셋**(완성형 한글 2,350자 + 기호 + 라틴)이라 약
    1.3 MB입니다(원본은 7.2 MB). 굵기가 하나뿐이라 앱당 글꼴 용량은 약 1.3 MB입니다.
    자세한 내용은 [fonts/README.md](../fonts/README.md)를 봅니다.
- 기본 글꼴 지정은 `ThemeData(fontFamily: 'GowunDodum')`입니다.
- 고정폭 글꼴 지정이 앱마다 다릅니다 (아래 §4 참고).
- 글꼴 라이선스 파일을 넣은 앱이 없었습니다.
- 이미 만들어진 앱은 이 규칙으로 따로 옮겨야 합니다 (이 저장소만 먼저 바꿨습니다).

## 규칙

### 1. 기본 글꼴: GowunDodum

- UI 전체에 고운돋움을 씁니다. 한국어와 영어 모두 이 글꼴로 표시합니다.
- 고운돋움은 **굵기가 400(Regular) 하나뿐**입니다 (글꼴 파일의
  `OS/2.usWeightClass`가 400). 굵은 글씨(w700 등)는 굵은 글꼴 파일이 없으므로
  Flutter가 합성(faux bold)할지는 확인하지 못했습니다. 앱에서 굵은 글씨 모양을
  확인해야 합니다.
  - portside처럼 전체 굵기를 강제로 낮추는 것은 금지합니다.
- 글꼴 파일 위치와 선언은 아래로 통일합니다. 파일은 이 저장소 `fonts/`에서 복사합니다.
  ```yaml
  flutter:
    fonts:
      - family: GowunDodum
        fonts:
          - { asset: assets/fonts/GowunDodum-Regular.ttf, weight: 400 }
  ```
- 서브셋: 이 저장소의 TTF는 KS X 1001 한글 2,350자 + 라틴 문자 등으로 줄인
  파일입니다. OFL은 수정본 배포를 허용하고, 이 글꼴의 `OFL.txt` 머리말에는
  Reserved Font Name 지정이 없어 이름은 `Gowun Dodum` 그대로 씁니다. 사용자가
  임의의 한글을 입력하는 화면은 아래 §2의 폴백 글꼴로 표시되니 `fontFamilyFallback`을
  꼭 지정합니다. 전체 한글 11,172자가 필요하면 `tools/build_font_subset.py`로
  전체 한글 버전(약 7 MB)을 만들어 씁니다.

### 2. 대체 글꼴 (fallback)

고운돋움에 없는 글자는 OS 한글 글꼴로 넘깁니다. 원본 글꼴 파일을 확인한 결과
(fontTools로 읽음) 고운돋움은 한글 11,172자와 호환 자모(U+3131–318E) 94자,
ASCII 95자를 담고 있지만 **한자(U+4E00–9FFF)는 하나도 없습니다**. 이 저장소의
서브셋 파일은 그 가운데 KS X 1001 한글 2,350자만 담으므로 그 밖의 음절도
대체 글꼴로 갑니다. 한자나 기호, 다른 언어 글자도 대체 글꼴이 필요합니다. 이렇게 하면
사용자가 만든 파일 이름이나 외부 데이터에 어떤 문자가 와도 두부(□)가 나오지
않습니다.

```dart
const kFontFallback = [
  'Apple SD Gothic Neo', // macOS, iOS
  'Malgun Gothic',       // Windows
  'Noto Sans CJK KR',    // Linux, Android
  'Noto Sans KR',
];
ThemeData(fontFamily: 'GowunDodum', fontFamilyFallback: kFontFallback);
```

### 3. 사용자 콘텐츠는 시스템 글꼴 사용

파일 이름, 경로, 사용자가 입력한 긴 텍스트 등 **앱이 통제하지 않는
문자열**은 시스템 UI 글꼴로 표시합니다. 이는 daylight `UI_UX.md` §5의
원칙을 공통 규칙으로 올린 것입니다. `fontFamily`를 지정하지 않고
fallback 목록만 준 `TextStyle`을 쓰면 됩니다.

### 4. 고정폭 글꼴

`'monospace'` 같은 일반 이름은 Flutter 데스크톱에서 제대로 해석되지
않으므로, 플랫폼별 이름을 목록으로 줍니다.

```dart
const kMonoFamily = 'Menlo';
const kMonoFallback = ['SF Mono', 'Consolas', 'Cascadia Mono',
    'DejaVu Sans Mono', 'Noto Sans Mono', 'Courier New'];
```

- 쓰는 곳: 로그, 16진수 덤프, 터미널, 코드, 체크섬.
- 표 안의 숫자는 고정폭 글꼴 대신
  `fontFeatures: [FontFeature.tabularFigures()]`로 자릿수를 맞춥니다
  (MacBroom 방식).
- 터미널 앱(portside)은 사용자가 글꼴을 고르게 할 수 있지만, 기본값은 위
  목록을 따릅니다.

### 5. 크기

글꼴 크기 체계는 [ui-ux.md](ui-ux.md)의 밀도 표를 따릅니다.
`Theme.of(context).textTheme`의 스타일을 쓰고, 위젯 안에 숫자를 직접 적지
않습니다.

**크기 보정 ×1.05.** 고운돋움은 같은 px에서 서울남산체보다 작게 그려집니다
(UPM 1000 기준 실측: 영문 x-height 0.540 ↔ 0.617 = −12.5%, 한글 글자 높이
0.863 ↔ 0.904 = −4.5%, 영문 평균 폭 −7%, 한글 폭은 같음). 그래서 표의 크기는
"설계 크기"로 두고, 테마가 `AppFonts.scale = 1.05`를 곱해 실제 크기를 정합니다
(`app_theme.dart`의 `_base`). 규칙:
- 배율은 한 곳(`AppFonts.scale`)에서만 정합니다. 앱마다 다른 값을 쓰지 않습니다.
- 글자 크기를 직접 정하는 스타일(버튼, 앱 바, 스낵바 등)도 `s()`를 거칩니다.
- 영문·숫자 위주 화면은 1.08이 남산체와 더 비슷하지만 하나로 통일하기로 했습니다.
- 줄 높이는 고운돋움의 hhea 기준이 1.448로 남산체(1.185)보다 큽니다. 줄 간격이
  넓어 보이면 `TextStyle.height`로 줄입니다. 이번에는 바꾸지 않았습니다.

### 6. 글자 크기 조절 (선택)

앱 바 팝업 메뉴에 두지 않고 [settings.md](settings.md)의 설정 창("글자 크기", `SegmentedButton`)에 둡니다.

daylight의 글자 크기 조절(1.0 / 1.15 / 0.9)은 **선택 사항**입니다.
넣는다면 다음을 지킵니다.
- 구현은 `MediaQuery.textScaler`로 합니다.
- 설정 키는 `text_scale`입니다 ([localization.md](localization.md)의 설정
  키 규칙).

### 7. 라이선스

고운돋움의 OFL 1.1 전문(`fonts/OFL-GowunDodum.txt`)을 앱의
`assets/licenses/gowun-dodum.txt`에 두고 `LicenseRegistry`에 등록합니다
([licensing.md](licensing.md)). 저작권 표시는 `Copyright 2021 The Gowun Dodum
Project Authors (https://github.com/yangheeryu/Gowun-Dodum)`입니다.
