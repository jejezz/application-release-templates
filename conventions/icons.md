# 아이콘 규칙

앱 아이콘(런처·Dock·설치 프로그램)과 앱 안 UI 아이콘 두 가지를 다룹니다.

## 현재 상태

- **앱 아이콘은 두 가지 방식 중 하나를 고릅니다**(아래 "앱 아이콘 방식: 두 가지 선택지").
  방식 1은 아래에서 설명하는 "소품 + 고양이 배지 + 판 색"이고, 방식 2(2026-12-18 추가)는
  "판 없는 대표 모양 + 발자국 도장"입니다. 방식 2를 쓴 앱: daylight-pdf, daylight-terminal,
  daylight-commander, daylight-tube, daylight-sound-lab, daylight-darkroom, daylight-compare,
  daylight-taskbench, android-analyzer, hawk-flasher(allwinner-flashing-tool-macos), bank-service-killer,
  cuckoo-clock, notes2hub, snapdock, daylight-notebook, daylight-broom, rs485-pc-emulator,
  lab-daemon, daylight-cinema. 나머지는 방식 1입니다.
- 앱 아이콘은 **앱 소품(큰 그림) + 고양이 배지**입니다. 소품이 정중앙의 주인공이고
  모든 앱이 같은 고양이를 오른쪽 아래 작은 배지로 씁니다. 판 색과 소품으로 앱을
  구분합니다.
- 새 방식으로 아이콘을 다시 생성해 병합한 앱(2026-11-04): daylight-terminal,
  daylight-commander, dove-zip, notes2hub, rs485-pc-emulator, allwinner-phoenix,
  branch-dock(daylight-taskbench), android-analyzer, bank-service-killer,
  cuckoo-clock, daylight-pdf, snapdock.
- 아직 옛 방식(큰 고양이 + 소품 배지)인 앱: portside, flutty-dock,
  kamailio-sip-client, macbroom, stevedore, webservice-central. 앱의
  `tool/icon/generate_icons.py`를 이 저장소의 새 버전으로 교체하고 다시 실행하면
  바뀝니다.

## 변경 이력

| 날짜 | 변경 | 이유 |
|---|---|---|
| 2026-11-04 | 소품(캔버스의 76%, 정중앙)이 큰 그림, 고양이(42%, 오른쪽 아래)가 배지. 이전에는 고양이가 68%로 크고 소품이 42% 배지 | 고양이만 크게 보여 앱이 구분되지 않았습니다. 처음에는 소품을 왼쪽 위(68%)에 두었는데 한쪽으로 쏠려 보여 정중앙으로 옮기고 키웠습니다 |
| 2026-12-18 | 방식 2(대표 모양 + 발자국 도장) 추가 | 고양이 배지 방식은 Windows 탐색기가 문서 연결 아이콘으로 앱 아이콘을 그대로 써서, 판 위의 소품 + 고양이가 파일 아이콘이 되는 문제가 있었습니다. 판 없는 문서·폴더 모양이면 파일 아이콘으로도 자연스럽습니다. 사용자가 새 디자인을 마음에 들어 해 다른 앱에도 쓸 수 있게 둡니다 |

- 같은 종류의 소품을 쓰는 앱(문서 아이콘 등)은 판 색만으로는 구분이 약합니다.
  소품 글리프에 글자나 색 띠를 합성할 수 있습니다(daylight-pdf: 빨간 "PDF" 띠,
  앱에 있는 글꼴 사용). 합성하면 `source_glyph.png`는 Icons8 원본이 아니라 그
  결과이므로 합성 방법을 커밋 메시지에 남깁니다.
- 폴더처럼 앱이 이미 가진 Icons8 SVG를 소품으로 쓸 수 있습니다(daylight-commander).
  macOS 렌더러(`render_svg.swift`)가 없으면 PNG를 직접 그려 만듭니다.

- 소품 글리프가 없는 앱(janus-webrtc-client, tiki-taka, saturn-mobile-client,
  flutter_baresip, flutter_drag_out)은 아직 옮기지 않았습니다.
- 원본 이미지는 전부 Icons8입니다(고양이, 소품 글리프). Icons8은 유료 플랜으로 쓰고
  있습니다.
- UI 아이콘은 Material Icons(portside, allwinner, saturn)와 Icons8 "Windows
  11 Color" SVG(daylight, dove-zip)로 나뉩니다.

## 앱 아이콘 방식: 두 가지 선택지

앱마다 아래 둘 중 하나를 고릅니다. 한 앱 안에서 섞지 않습니다. 아래 "앱 아이콘" 절의
원본 파일·생성 스크립트·판 색 설명은 **방식 1** 기준이고, 방식 2는 이 절에 따로 적습니다.

| | 방식 1: 소품 + 고양이 배지 | 방식 2: 대표 모양 + 발자국 도장 |
|---|---|---|
| 그림 | Icons8 소품(큰 그림, 정중앙) + 고양이(오른쪽 아래 배지) | 앱의 정체를 보여 주는 **대표 모양 하나**(문서·폴더·창 등)를 직접 그리고, 오른쪽 아래에 흰 원 도장 안의 고양이 발자국 |
| 앱 구분 | **판 색**(hue)이 첫째 단서, 소품이 둘째 | **모양과 색 자체**(모양 색 = 도장 테두리·발자국 색). 판은 모두 같다 |
| macOS·iOS 판 | 앱마다 다른 색의 그라디언트 판 | 크림색(`#F3EEE8`) 단색 판 하나(앱 사이에 같다) |
| Windows·Linux | Windows는 판 없이 소품 + 고양이. Linux는 판 있음 | **둘 다 판 없이 대표 모양만**(투명 배경) |
| 원본 | Icons8 소품 + 유료 고양이 이미지(저장소에 두지 않음) | 없음. 그림은 스크립트가 Pillow로 그린다 — Icons8·고양이 원본이 필요 없다 |
| 설정 | `assets/icon/cat.json`(`app_id`, `hue`, `prop_tile`) | 없음. 색은 스크립트 안의 상수 |
| 스크립트 | 공통 `generate_icons.py` + 고양이 이미지 경로 | 앱의 `tool/icon/make_<앱>_icon.py`가 그림을 그리고 `generate_icons.py`의 함수를 그대로 쓴다 |
| 쓸 때 | 앱을 나타낼 만한 Icons8 소품이 있고 판 색으로 구분해도 충분할 때 | 앱이 **파일 형식을 맡을 때**(문서 뷰어·편집기 등 — 파일 아이콘이 앱 아이콘이 된다), 또는 소품이 도형 몇 개로 그려질 때. 작은 크기에서 모양이 더 잘 읽힌다 |
| 단점 | 같은 소품이면 판 색만으로 구분이 약하다. 유료 원본 필요 | 직접 그려야 해서 복잡한 소품(동물·기기)은 어렵다. 판이 모두 같아 macOS Dock에서는 색 구분이 모양에 달렸다 |

### 방식 2의 규칙

- **그리는 좌표**: 180 x 180 단위 캔버스에 4096px(`K = 4096 / 180`)로 그린 뒤 -6°(반시계, `rotate(6)`)
  기울입니다. 모양은 대략 (10..170) 안에 두고, 약간 기울어 "놓여 있는" 느낌을 냅니다.
- **도장 크기는 모든 앱이 같다**: 마스터 1024px 기준 바깥 지름 **388px**(흰 원 지름 340px, 발자국 크기도 같은 비율).
  모양의 크기가 앱마다 달라 그린 좌표 그대로 두면 최종 크기가 달라지므로(모양을 캔버스에 맞춰 키우기 때문),
  스크립트가 모양을 키운 뒤의 도장 지름이 388px가 되도록 도장 배율을 조정한다(`STAMP_PX`, `draw_glyph`의 반복 계산).
  daylight-pdf의 값이 기준이다. 아래 숫자는 배율 1일 때의 좌표다.
- **높이**: 정사각 캔버스에서 모양+도장의 높이가 약 91%가 되게 한다(작업 표시줄에서 파일 탐색기 아이콘과 비슷한 크기). 도장이 모양 아래로 삐져나오는 것은 괜찮다.
- **도장**: 중심 (136, 140), 바깥 반지름 32(모양 색) → 안쪽 28(흰색) → 발자국(중심 y=143, 배율 0.8, 모양 색).
  발자국 = 큰 타원 하나 + 작은 타원 네 개(`paw()`). 기울인 **뒤에** 그려 도장이 똑바로 선다.
  도장이 모양의 오른쪽 아래를 가린다. 가려져도 알아볼 수 있게 모양의 중요한 부분(글씨·화살표)은 그 자리를 비운다.
- **색**: 모양마다 서로 다른 계열 하나. 어두운 모양(터미널)은 밝은 테두리(`#8C93B0`, 3단위)를 둘러
  어두운 작업 표시줄에서도 윤곽이 보이게 한다. 앱 간 hue는 아래 표처럼 나눈다.
- **16~32px**: 큰 단색 면이 먼저 읽히고 도장은 색 덩어리로 보입니다. 모양 안의 가는 요소(글씨·점)는
  16px에서 사라져도 괜찮게 설계합니다. 도장이 모양과 같은 색이어야 작은 크기에서 덩어리로 합쳐집니다.
- **글씨**: 대문자 약어(PDF)처럼 모양에 글씨를 넣을 때는 Windows 굵은 글꼴을 찾고 없으면 DejaVu Sans Bold를 씁니다(`FONTS` 목록).
- **플랫폼 산출물은 `generate_icons.py`의 함수를 그대로 쓴다**(공통 파일은 고치지 않는다):
  `gi.gradient`를 크림 단색 함수로 바꾸고 `gi.MAC_GLYPH = 620`, `gi.DESKTOP_GLYPH_FRACTION = 0.80`,
  `gi.WINDOWS_GLYPH_FRACTION = 1.0`으로 둔 뒤 `macos_icon`, `write_windows`, `write_linux`(판 없는 모양)를 부른다.
  Avalonia 앱은 `windows_icon()`으로 `.ico`를, 마스터 1024를 `installer/macos/`에 둬서 `.icns`를 만든다.
- 결과 `assets/icon/source_glyph.png`(대표 모양 + 도장, 투명 배경 1024px)와 `app_icon_1024.png`·`app_icon.png`는
  방식 1과 같은 이름·위치입니다. 손으로 고치지 않고 스크립트를 다시 실행합니다.
- 앱의 CLAUDE.md에 "방식 2, 스크립트 이름, 이유"를 한 줄 적습니다. 방식 1의 `cat.json`은 지웁니다.

### 방식 2 색·모양 배정 (2026-12-18)

모양과 색이 서로 달라야 작업 표시줄에서 구분됩니다. 새 앱은 아래와 가까운 색을 피합니다.

| 앱 | 대표 모양 | 모양 색 |
|---|---|---|
| daylight-pdf | 접힌 귀 문서 + 흰 "PDF" 글씨 | 붉은색 `#A82226`(귀 `#6E1417`) |
| daylight-terminal | 제목줄 있는 터미널 창 + 초록 `>_` | 숯색 `#1F2336` + 밝은 테두리 |
| daylight-commander | 겹친 폴더 두 개 | 노랑 `#F2A900`(뒤 폴더 `#B97800`) |
| daylight-tube | 받침 있는 모니터(흰 화면) + 붉은 재생 삼각형 | 선명한 붉은색 `#E8101C` |
| daylight-sound-lab | 둥근 카드 + 흰 파형 | 청록 `#0E9AA7` |
| daylight-darkroom | 액자 속 풍경 사진 | 남청 `#2F3B52` 테두리 |
| daylight-compare | 문서 두 장 + 화살표 | 파랑 `#2F7FD8` |
| daylight-taskbench | git 브랜치 | 연두 `#6FA81A` |
| android-analyzer | 안드로이드 로봇 | 초록 `#2DB56A` |
| hawk-flasher | 정사각형 칩(핀 달림) | 흑청 `#16233B` |
| bank-service-killer | 연두 윤곽 방패 + 전원 기호 | 연두 `#1FD566` |
| cuckoo-clock | 뻐꾸기 한 마리 | 파랑 `#4C9BE8` |
| notes2hub | 문서 + "Memo" 글씨 | 밝은 파랑 `#3FA7F5` |
| snapdock | 정사각형 카드 + 흰 캡처 프레임 | 검정 `#15171C` |
| daylight-notebook | 현재 스프링 노트·연필 그림 + 도장 | 도장 남색 `#3F51B5` |
| daylight-broom | 현재 빗자루 그림 + 도장 | 도장 주황 `#D98A2B` |
| rs485-pc-emulator | 현재 장치 그림 + 도장 | 도장 남색 `#3E4A8F` |
| lab-daemon | 현재 서버 3단 그림 + 도장 | 도장 남색 `#2E3350` |
| daylight-cinema | 영화표 + 검은 재생 삼각형 | 붉은색 `#FF0000` |
| (시안) daylight-hwp | 문서 + "HWP" 글씨 | 파랑 `#2A5CAA` |

표의 "(시안)" 앱은 아직 적용하지 않았습니다. "현재 그림 + 도장" 앱(notebook·broom·rs485·lab-daemon)은 기존 소품 그림을 `assets/icon/source_prop.png`로 두고 스크립트가 그 위에 도장을 붙여 `source_glyph.png`를 만듭니다. 앱마다 `tool/icon/make_<앱>_icon.py`를 새로 쓰며, 같은 틀(도장 크기 보정·높이 약 91%)이라 daylight-terminal·soundlab 등의 스크립트를 복사해 모양 부분만 바꾸면 된다.

## 앱 아이콘

### 1. 원본 파일 (저장소에 커밋)

```
assets/icon/
├── source_glyph.svg     # 앱 소품 글리프 원본 (Icons8, 있으면)
├── source_glyph.png     # 앱 소품 글리프: 투명 배경 1024px
├── cat.json             # 고양이 모드 설정 (아래)
├── app_icon_1024.png    # 생성 결과: 모든 플랫폼의 기준 이미지
└── app_icon.png         # 앱 안에서 쓰는 256px 사본 (정보 창 등)
```

- **고양이 원본은 저장소에 두지 않습니다.** Icons8에서 유료로 받은
  `icons8-grinning-cat-1024.png`이고, 저장소가 공개라서 원본은 커밋하지 않습니다.
  스크립트가 경로를 인자로 받습니다. 생성된 아이콘 PNG에는 고양이가 들어갑니다.
- 소품은 앱을 나타내는 Icons8 글리프입니다. 앱의 `source_glyph.png`가 곧 소품이며
  고양이 모드에서는 이 파일이 아이콘 전체를 대신하지 않고 정중앙의 큰 그림이 되고, 고양이가 오른쪽 아래 배지가 됩니다.
- 소품은 **투명 배경 1024px PNG**로 받습니다(SVG면 더 좋습니다). 스티커형(흰 테두리 +
  그림자), 컬러, 흰색 단색 모두 쓸 수 있습니다.
- SVG는 macOS 렌더러([`render_svg.swift`](../common/tool/icon/render_svg.swift))로
  PNG를 만듭니다. ImageMagick 내장 렌더러는 Icons8 SVG의 외곽선을 빠뜨리고
  도형 위치를 틀리게 그리므로 쓰지 않습니다.
- 소품은 앱마다 달라야 합니다. 같은 소품(예: 터미널)을 쓰는 앱은 판 색으로만
  구분되고, 작은 크기에서는 그 구분이 약합니다.
- 캐릭터·브랜드처럼 제3자 권리가 있는 그림은 쓰지 않습니다. Icons8
  라이선스는 Icons8의 권리만 허락합니다. 앱 아이콘 용도 허용 여부는 구입한 플랜의
  라이선스로 확인합니다.

### 2. 한 스크립트로 모든 플랫폼 생성

[`common/tool/icon/generate_icons.py`](../common/tool/icon/generate_icons.py)를
앱의 `tool/icon/`에 복사해서 씁니다. 앱에 있는 플랫폼 폴더만 처리합니다.

```bash
pip3 install pillow
python3 tool/icon/generate_icons.py <고양이 이미지 경로>   # assets/icon/cat.json의 설정으로 생성
```

`assets/icon/cat.json`은 이 앱의 아이콘 설정입니다. 명령줄 옵션
(`--app-id`, `--hue`, `--prop-tile`)이 있으면 그쪽이 우선합니다.

```json
{
  "app_id": "stevedore",
  "hue": 172,
  "prop_tile": true
}
```

| 키 | 뜻 |
|---|---|
| `app_id` | 필수. 이 값의 SHA-256으로 판 hue를 정합니다 |
| `hue` | 선택. 0~360도. 해시 대신 hue를 직접 지정합니다 |
| `prop_tile` | 큰 소품을 어두운 둥근 타일(흰 스티커 테두리) 위에 얹습니다. **모든 앱이 `true`** 입니다 |

스크립트가 만드는 것:

| 플랫폼 | 산출물 | 형태 |
|---|---|---|
| macOS | `macos/Runner/Assets.xcassets/AppIcon.appiconset/` 16~1024 | 1024 캔버스 안 824px 둥근 사각형 판(반경 185, Apple 그리드)과 아래 그림자. 소품+고양이가 판의 약 80% |
| Windows | `windows/runner/resources/app_icon.ico` (256/128/64/48/40/32/24/20/16) | **판 없이 소품+고양이만**(투명 배경, 캔버스의 96%). 크기마다 따로 그리고 48px 이하는 가볍게 선명화합니다 — 아래 "Windows 예외" 참고 |
| Linux | `linux/runner/resources/app_icon.png` 512px. 릴리스 tarball에 이 파일이 들어갑니다 | 캔버스를 꽉 채운 판(모서리 12%) 위에 소품+고양이가 캔버스의 80% |
| iOS | `ios/Runner/Assets.xcassets/AppIcon.appiconset/` | 꽉 찬 사각형 판. **알파 채널 제거** (App Store 거부 방지) |
| Android | 레거시 mipmap + adaptive (`mipmap-anydpi-v26`) | 전경 = 소품+고양이(안전 영역 66% 안), 배경 = 판 그라데이션 이미지 |

#### 고양이와 소품의 배치

- 소품은 정중앙(캔버스의 76%), 고양이 배지는 오른쪽 아래(42%, 모서리에서 6%
  안쪽)입니다. 고양이가 소품의 오른쪽 아래 모서리를 가립니다.
- 소품과 고양이 모두 아래쪽 그림자를 넣습니다.
- 어두운 타일(`#2A2D45`)은 흰색 단색 글리프를 판 색과 분리합니다. 이 타일이 없으면
  흰색 단색 글리프는 판 위에서 묻히고, 밝은 배경(Windows)에서는 보이지 않습니다.
  스티커형 소품도 타일 안에서 600px로 키워 같은 크기와 모양으로 보이게 합니다.
- Android adaptive는 소품 모서리가 안전 영역 안에 들어오도록 전경을 캔버스의
  46%로 줄입니다.

#### Windows 예외: 판 없이 고양이+소품만

작업 표시줄과 탐색기 목록에는 작은 아이콘이 나란히 놓입니다. 판을 씌우면 판
색만으로 앱을 구분해야 하는데, 고양이가 모든 앱에 같아서 판이 없으면 소품이
유일한 구분 요소입니다. 소품이 큰 그림이라 작은 크기에서도 구분됩니다. macOS Dock은 아이콘이 크고 판 색이 보여 문제가 되지
않습니다. 그래서 Windows `.ico`만 판을 빼고 소품 타일과 고양이의 실루엣을 그대로
씁니다(이 판 규칙의 유일한 예외).

- 1024px 원본 하나를 줄이면 윤곽선이 뭉개집니다. 16~256px을 크기마다 따로
  그립니다.
- Windows는 125~150% 배율에서 20/24/40px을 요청합니다. 없으면 이웃 크기를
  늘리거나 줄여 흐려지므로 같이 넣습니다.
- 소품 타일이 어둡고 흰 테두리가 있어서, 어두운 작업 표시줄과 밝은 테마 모두에서
  윤곽이 보입니다.
- 16px에서는 고양이 배지가 색 덩어리로만 보입니다. 작은 크기용 단순화 고양이는
  아직 없습니다.

### 3. 판 색상

판 색이 앱을 구분하는 첫째 단서입니다. 같은 고양이가 앱마다 다른 색 판 위에
놓입니다.

- **hue는 앱 ID의 SHA-256에서 정합니다.** 같은 ID는 항상 같은 색이라 기본적으로는
  색을 따로 기록하지 않아도 됩니다.
- 채도·명도는 고정해 시리즈의 통일감을 유지합니다. 위는 밝고(채도 55%, 명도 95%)
  아래는 어두운(85%, 55%) 세로 그라데이션이고, 고양이 뒤에 옅은 원형 후광이
  있습니다.
- 고양이(주황·노랑)와 겹치는 hue 구간(약 10°~72°)은 제외합니다.
- **해시 hue가 다른 앱과 가까우면 `cat.json`의 `hue`로 직접 지정합니다.** 앱이
  13개를 넘으면 해시만으로는 비슷한 색이 나옵니다. 새 앱은 기존 앱의 hue와
  **20° 이상** 떨어지게 하고, 그렇지 않으면 hue를 고정합니다.

| 앱 | hue | 정하는 방식 |
|---|---|---|
| branch-dock | 78° | 해시 |
| notes2hub | 98° | 고정 |
| macbroom | 124° | 고정 |
| daylight-terminal | 148° | 고정 |
| stevedore | 172° | 고정 |
| kamailio-sip-client | 182° | 해시 |
| flutty-dock | 214° | 해시 |
| webservice-central | 220° | 해시 |
| portside | 244° | 해시 |
| dove-zip | 259° | 해시 |
| rs485-pc-emulator | 285° | 고정 |
| daylight-commander | 309° | 해시 |
| allwinner-phoenix | 336° | 해시 |

- 가까운 쌍이 남아 있습니다: kamailio-sip-client 182°·stevedore 172°,
  flutty-dock 214°·webservice-central 220°(6°).
- 고양이 모드로 옮기지 않은 앱은 예전 판(왼쪽 위 → 오른쪽 아래 대각선
  `#7C6CFF → #E961FF`, 위쪽 절반에 흰색 11% 광택)을 그대로 씁니다. 이 판은
  옵션 없이 `generate_icons.py`를 실행할 때 나옵니다.

### 4. 트레이 / 메뉴바 아이콘

- macOS는 단색 검정 + 투명 PNG를 `isTemplate: true`로 설정합니다 (MacBroom
  방식). 이렇게 하면 라이트·다크 메뉴바에서 OS가 알아서 색을 바꿉니다.
- 크기는 22pt 기준 @1x/@2x/@3x(22/44/66px)입니다. 지금 MacBroom의 144px
  단일 파일은 여기에 맞춰 교체합니다.
- Windows 트레이 아이콘은 `.ico` 16/32입니다.

## 앱 안 UI 아이콘 테마

### 권고: 가능하면 Phosphor Duotone

**모든 개발 환경(Flutter, Compose)에서 앱 안 UI 아이콘은 가능하면
[Phosphor Icons](https://phosphoricons.com)의 Duotone 세트로 표현합니다.** 필수가
아니라 권고입니다. Phosphor에 알맞은 아이콘이 없으면 아래 A·B로 대신합니다.

- **한 앱은 Duotone 하나로 통일합니다.** thin·light·regular·bold·fill을 섞지
  않습니다. 선택 상태처럼 강조가 필요하면 아이콘을 바꾸지 말고 색으로 표시합니다.
- Duotone은 한 색(`currentColor`)에 옅은 보조 면을 겹치는 방식이라 **테마 색을
  따릅니다.** 다크 모드용 변형 파일이 필요 없습니다 ([theming.md](theming.md) §5).
- **쓰는 곳**: 툴바·버튼·메뉴·빈 화면·설정 항목 등 UI 아이콘 전부. **쓰지 않는
  곳**: 앱 아이콘(런처·Dock·설치 프로그램)과 트레이 아이콘. 이들은 위
  "앱 아이콘"·"트레이 / 메뉴바 아이콘" 규칙을 따릅니다.
- **대신 쓰는 경우**: Phosphor에 없는 대상(파일 형식, 특정 기기, 브랜드)은 아래
  A(Icons8)로, 그 밖의 조작 아이콘이 없으면 B(Material Symbols Rounded)로 대신합니다.
  한 화면에서 둘 이상을 섞는 것은 피합니다.
- **기존 앱을 일괄로 바꾸지 않습니다.** 화면을 고칠 때 그 화면의 아이콘부터
  옮깁니다.
- 라이선스는 MIT입니다 ([licensing.md](licensing.md)).

| 환경 | 쓰는 방법 |
|---|---|
| Flutter | 패키지를 의존성으로 넣지 않고 **Duotone 글꼴만 가져옵니다**(아래 "Flutter에서 쓰는 법"). 공통 위젯 `AppIcon(AppIcons.…)` 하나로만 그립니다 |
| Compose | Phosphor 공식 SVG(`duotone` 폴더)를 벡터 리소스로 변환해 씁니다. 색은 `LocalContentColor`를 따르게 해 테마 색이 적용됩니다. 변환 방법은 Compose 규약([icons.md](../compose/conventions/icons.md))을 따릅니다 |

#### Flutter에서 쓰는 법

> **`phosphor_flutter`를 pubspec에 넣지 않습니다.** 2.1.0(2024-05, 2026-12 현재 최신)은
> `IconData`를 상속해서 `The class 'IconData' can't be extended outside of its library
> because it's a final class` 오류로 컴파일되지 않습니다. 고친 버전이 나오면 이 절을
> 다시 봅니다.

1. [`common/tool/icon/`](../common/tool/icon/)의 `phosphor_icons.py`와 `phosphor.json`을
   앱의 `tool/icon/`에 복사합니다.
2. `phosphor.json`에 앱이 쓰는 아이콘을 `"앱에서 부르는 이름": "Phosphor 이름"`으로 적습니다.
   Phosphor 이름은 camelCase입니다(`pencil-simple` → `pencilSimple`).
3. 앱 저장소 루트에서 실행합니다. 첫 줄은 PC마다 한 번이며, pubspec은 바뀌지 않습니다.

   ```sh
   dart pub cache add phosphor_flutter --version 2.1.0
   python3 tool/icon/phosphor_icons.py
   ```

   글꼴(`assets/fonts/phosphor_duotone.ttf`), 라이선스(`assets/licenses/phosphor.txt`),
   `lib/theme/app_icons.dart`가 생깁니다. 셋 다 커밋하므로 빌드와 CI에는 패키지가 필요
   없습니다.
4. pubspec에 글꼴을 등록합니다. 라이선스는 [licensing.md](licensing.md) §2대로
   `extra_licenses.dart`에 더합니다.

   ```yaml
   flutter:
     fonts:
       - family: PhosphorDuotone
         fonts:
           - { asset: assets/fonts/phosphor_duotone.ttf }
   ```

5. 화면에서는 `Icon(Icons.…)` 대신 `AppIcon(AppIcons.settings)`를 씁니다. Material 위젯이
   스스로 넣는 아이콘(뒤로·닫기 단추, `SegmentedButton`의 체크)은 테마에서 바꿉니다.

   ```dart
   ThemeData(
     actionIconTheme: ActionIconThemeData(
       backButtonIconBuilder: (_) => const AppIcon(AppIcons.back),
       closeButtonIconBuilder: (_) => const AppIcon(AppIcons.close),
     ),
     segmentedButtonTheme: const SegmentedButtonThemeData(selectedIcon: AppIcon(AppIcons.check)),
   )
   ```

`app_icons.dart`의 아이콘은 `const IconData`라서 release 빌드에서 쓰는 글자만 남습니다
(Snapdock에서 47개 아이콘이 약 15KB). 아이콘을 모두 옮긴 앱은 `lib/`에 `Icons.`가 없는지
검사하는 테스트를 두면 다시 섞이지 않습니다.

### 기존 선택지 (A·B)

두 가지가 섞여 있어서, 역할에 따라 나눠 씁니다.

| 선택지 | 쓰는 앱 | 장점 | 단점 |
|---|---|---|---|
| A. Icons8 "Windows 11 Color" SVG + `flutter_svg` | daylight, dove-zip | 컬러라 데스크톱 파일 관리자 느낌. 파일 형식 아이콘이 풍부함 | 에셋 관리 필요, 다크 모드에서 대비 확인 필요 |
| B. Material Symbols Rounded | portside, allwinner, saturn | 의존성 없음, 테마 색을 자동으로 따름 | 단색이라 앱마다 개성이 적음 |

규칙:
- **B** (Material Symbols Rounded): 툴바·버튼·메뉴 같은 UI 조작 아이콘.
  테마 색을 따라야 다크 모드가 자연스럽습니다.
- **A** (Icons8 Windows 11 Color): 파일 형식, 폴더, 기기처럼 **대상 자체를
  나타내는 아이콘**. daylight와 dove-zip이 실제로 이렇게 쓰고 있습니다.

A를 쓸 때 규칙:
- 경로는 `assets/icons/<분류>/icons8-<이름>-<크기>.svg`입니다 (다운로드
  원본 이름 유지).
- `ToolIcon` 같은 공통 위젯 하나로만 그립니다. daylight의
  `ToolIcon('icons8-information.svg')`가 그 예입니다.
- 쓰지 않는 에셋은 저장소에 두지 않습니다. portside의
  `assets/icons/icons8-*-500.png` 13개는 참조되는 곳이 없습니다.
- Icons8은 유료 플랜이라 저작자 표시 의무가 없습니다 ([licensing.md](licensing.md)).
