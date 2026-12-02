# 대상 앱과 진행 상태

작업 중에 Claude 가 이 표를 갱신한다(상태: `todo` → `branch 커밋됨` → `푸시됨` → `병합됨`, 막히면 `blocked: 이유`). 비공개 저장소의 이름은 이 공개 저장소에 쓰지 않는다.

굵기 열: 코드에서 `FontWeight.w300`(가는 글씨)을 쓰면 고운돋움(400 하나)에서는 보통 굵기로 보인다 → "굵기 300 앱"으로 표시.

## 완료

| 저장소 | 상태 | 비고 |
| --- | --- | --- |
| `application-release-templates` | 병합됨 | 템플릿, 감사 도구(`audit_app.py`)가 고운돋움 기준으로 갱신됨 |
| `daylight-office-family` | 병합됨 | Electron 앱, 기본 인터페이스 글꼴 고운돋움 |
| `daylight-taskbench` | Mac 로컬 브랜치 `chore/gowun-dodum`(`6ef7af1`), 원격 없음 | 사용자가 직접 써 보고 확인함. 원격에 같은 브랜치가 없으면 이 작업에서 다시 한다 |

## 1순위: 웹 사이트 형태 저장소 (글꼴 파일을 방문자에게 직접 내려 줌)

| 저장소 | 상태 | 비고 |
| --- | --- | --- |
| (비공개 2개) | 병합됨 | woff2 를 고운돋움 서브셋(약 182KB)으로 교체하고 CSS 의 `@font-face` 를 400 하나로 줄임. 서버 배포는 하지 않음(서버는 `git pull`). 소개 문구(제품의 배포 정책 설명)는 그대로 둠. 한 곳의 `docs/downloads` PDF 2개에는 서울남산체 서브셋이 내장되어 있으나, **PDF 같은 문서는 그대로 두기로 결정함**(다시 만들지 않음). 안내서 스타일(`guide.css`)은 고운돋움을 가리키므로 나중에 다시 만들면 서울남산체가 들어가지 않음 |

## 2순위: 공개 Flutter 앱

| 저장소 | 폴더 | 상태 | 굵기 300 | 비고 |
| --- | --- | --- | --- | --- |
| `snapdock-flutter` | 루트 | 병합됨 ([#49](https://github.com/jejezz/snapdock-flutter/pull/49), `30cae55`) | | `phosphor_duotone.ttf` 는 그대로 |
| `dove-zip-flutter` | 루트 | 병합됨 ([#71](https://github.com/jejezz/dove-zip-flutter/pull/71), `1119cf8`) | 이 클론에서는 없음 | |
| `daylight-terminal-flutter` | 루트 | 병합됨 ([#88](https://github.com/jejezz/daylight-terminal-flutter/pull/88), `d0b89bc`) — `staging` 에 병합했고 `main` 에는 `staging` 릴리스 때 반영됨 | | `agave_nerd_font_mono_*`, `phosphor_duotone` 는 그대로, 라이선스 별도 확인. 기존 analyze 5건 |
| `daylight-broom-flutter` | 루트 | 병합됨 ([#44](https://github.com/jejezz/daylight-broom-flutter/pull/44), `c0ab101`) | | |
| `daylight-taskbench` | 루트 | 병합됨 ([#29](https://github.com/jejezz/daylight-taskbench/pull/29), `c510310`) | | 위 "완료"의 Mac 브랜치(`6ef7af1`)는 원격에 없고 이 병합과 별개 커밋이라, Mac 에서 병합 결과를 받아 그 브랜치를 정리해야 함. 기존 테스트 실패 50개(Windows 임시 폴더 삭제 오류) |
| `allwinner-flashing-tool-macos` | `gui/` | 병합됨 ([#37](https://github.com/jejezz/allwinner-flashing-tool-macos/pull/37), `d6e21d9`) | 이 클론에서는 없음 | Windows 빌드만 검증(macOS 빌드 검증 없음) |
| `notes2hub-flutter` | 루트 | 병합됨 ([#58](https://github.com/jejezz/notes2hub-flutter/pull/58), `596ca1e`) | 있음(w300 1곳) | 알람 시간 선택기의 숫자 세로 보정(`_digitDrop`)을 0.158em → 0 으로 바꿈(고운돋움은 숫자 중심 차이 0.016em). 화면 확인 필요 |
| `lab-daemon-flutter` | 루트 | 병합됨 ([#4](https://github.com/jejezz/lab-daemon-flutter/pull/4), `03a8688`) | | 기존 테스트 실패 1개(`netcheck_test`, 실제 네트워크 점검) |
| `daylight-pdf-flutter` | 루트 | 병합됨 ([#33](https://github.com/jejezz/daylight-pdf-flutter/pull/33), `ae401f7`) | | SVG→PDF 대체 글꼴의 bold 칸에 Regular 를 넣어 SVG 의 굵은 글씨가 PDF 에서 보통 굵기로 나옴. 기존 테스트 실패 9개 |
| `code-profiler-flutter` | `app/` | 병합됨 ([#3](https://github.com/jejezz/code-profiler-flutter/pull/3), `99bf10b`) | | 지난 작업 기록 문서의 글꼴 언급은 그대로 둠 |
| `bank-service-killer` | 루트 | 병합됨 ([#16](https://github.com/jejezz/bank-service-killer/pull/16), `6b3fa23`) | | 기존 analyze 11건 |
| `portside-flutter` | 루트 | 병합됨 ([#28](https://github.com/jejezz/portside-flutter/pull/28), `09ed98d`) | **있음(텍스트 테마 전체 w300)** | 가는 글씨가 보통 굵기로 보여 앱의 가벼운 인상이 달라짐(`DESIGN.md` Phase 16 에 기록). 저장소에는 `clipartkorea_*` 파일이 없음 |
| `news-feeder` | 루트 | 병합됨 ([#8](https://github.com/jejezz/news-feeder/pull/8), `77120cb`) | 이 클론에서는 없음 | 기본 브랜치 `master`. 라이선스 파일이 원래 없어 새로 넣고 pubspec assets 에 등록 |

## 3순위: 공개 Avalonia 앱

| 저장소 | 글꼴 폴더 | 상태 | 비고 |
| --- | --- | --- | --- |
| `daylight-compare-avalonia` | `src/DaylightCompare.App/Assets/Fonts/` | 병합됨 ([#37](https://github.com/jejezz/daylight-compare-avalonia/pull/37), `7ebf1bd`) | 라이선스 `Assets/gowun-dodum.txt`. 기존 App 테스트 실패 2개 그대로(새 실패 없음). 굵은 글씨 합성·세로 위치 확인 필요 |
| `daylight-commander-avalonia` | `src/DaylightCommander.App/Assets/Fonts/` | 병합됨 ([#36](https://github.com/jejezz/daylight-commander-avalonia/pull/36), `0588430`) | 라이선스 `Assets/gowun-dodum.txt`. 테스트 전부 통과. 굵은 글씨 합성·세로 위치 확인 필요 |
| `jacksbean-avalonia` | `src/JackBean.App/Assets/Fonts/` | 병합됨 ([#39](https://github.com/jejezz/jacksbean-avalonia/pull/39), `0fa19ae`) | 라이선스 `Assets/Licenses/gowun-dodum.txt`. 테스트 전부 통과. 굵은 글씨 합성·세로 위치 확인 필요 |

Avalonia 공통: 앱 창을 띄우지 못해 **굵은 글씨(700/800) 합성 여부**와 **글자의 세로 위치**(`UI_UX.md` 는 서울남산체의 hhea 줄 상자에 맞춰 패딩을 정했다)는 확인하지 못했다.

## 4순위: 비공개 Flutter 앱

| 저장소 | 상태 | 굵기 300 | 비고 |
| --- | --- | --- | --- |
| (비공개 7개: 로컬에서 확인) | 7개 모두 병합됨(회사 조직 저장소 2곳 포함) | 1곳(light 글꼴 파일 + weight 300 선언, 병합하며 지움) | 이름은 이 표에 쓰지 않는다. 이름이 든 목록은 로컬 전용 `LOCAL-APPS.md`(git 제외). 그 가운데 2개는 회사 조직(org) 저장소라 범위 포함 여부를 사용자가 정한다. `gh repo list jejezz --visibility private` 로 더 있는지 확인 |

## 로컬 조사 결과 (2026-12-02, 읽기 전용)

`FLUTTER`, `CSHARP` 폴더의 저장소에서 `git ls-files`/`git grep` 으로 `namsan|남산` 을 찾은 결과.

- 서울남산체 파일(`seoul_namsan_*` 3~4개 + 라이선스 1개)이 있는 저장소: **21개** = Flutter 18(공개 11, 비공개 7) + Avalonia 3(공개). 서울남산체가 없는 `WebSocketServer`, `RtpVideoPlayer` 는 대상에서 자동 제외.
- 이 컴퓨터 폴더에 **없는** 저장소: `portside-flutter`, `news-feeder`, 웹 사이트 형태 비공개 저장소 2개.
- **작업 전 먼저 정리해야 하는 공개 저장소**: `snapdock-flutter`(브랜치 `feat/video-player`, 미커밋 변경 19개), `code-profiler-flutter`(미커밋 변경 3개), `notes2hub-flutter`(미커밋 변경 1개), `dove-zip-flutter`(main 이 아닌 `fix/windows-test-failures` 브랜치). 비공개 중 1곳도 미커밋 변경이 있다. PROMPT.md §2-1 에 따라 `blocked` 로 둔다.
- **굵기 300 정정**: 이 컴퓨터의 클론에서 확인한 굵기 300(w300 또는 light 글꼴) 신호는 `notes2hub-flutter`(w300 1곳)와 비공개 1곳뿐이다. 위 2순위 표의 `dove-zip-flutter`, `allwinner-flashing-tool-macos` 는 글꼴 파일이 regular/bold/extra_bold 뿐이고 w300 도 없다(표시는 그대로 두고 작업 때 다시 확인).
- 앱 폴더가 루트가 아닌 곳: `allwinner-flashing-tool-macos`(`gui/`), `code-profiler-flutter`(`app/`).
- 다른 글꼴이 함께 번들된 앱(건드리지 않음): `snapdock-flutter`, `daylight-terminal-flutter`(`phosphor_duotone`, `agave_nerd_font_mono_*`).

## 진행 결과 (2026-12-02, Windows PC)

"깨끗한 앱"(미커밋 변경 없음, main 브랜치)만 진행했다. Flutter 13곳 + Avalonia 3곳, 모두 `chore/gowun-dodum` 브랜치를 푸시한 뒤 PR 로 병합함(`daylight-terminal-flutter` 는 `staging` 에). 각 저장소는 `origin/main`(터미널·노트북은 `origin/staging`)에서 `chore/gowun-dodum` 브랜치를 새로 만들었고, 이 컴퓨터의 로컬 `main` 이 원격보다 뒤처진 곳이 있어(Avalonia 3곳과 비공개 1곳, 2~7커밋) 원격 기준으로 갈라냈다.

- 도구: `tools/replace_font.py`(Flutter) 로 일괄 적용하고, Avalonia 는 직접 고쳤다. 남은 `namsan|남산` 참조는 지난 작업 기록 문서(`ROADMAP.md`, `UI_UX.md`)뿐.
- 검증: 변경 전후로 `flutter analyze`·`flutter test`(Avalonia 는 `dotnet build`·`test`)를 비교했다. **새로 생긴 실패는 없다.** 병렬 실행의 부하 때문에 한 번 실패했다 통과한 테스트(`huge_text_view_test`)와, 변경 전 main 에서도 똑같이 실패하는 테스트(`taskbench` 의 실제 git 테스트, `pdf`, `lab-daemon`, 비공개 1곳)는 "기존 실패"로 분류했다.
- 빌드: 12곳은 `flutter build windows --release` 성공(빌드 산출물의 FontManifest 에 고운돋움만 있음). 안드로이드 전용 앱 1곳은 Windows 빌드 대상이 아니라 건너뜀. macOS/iOS/Android 빌드는 검증하지 못했다.
- `tools/audit_app.py` 는 이 Windows PC 에서 중간에 오류로 멈춰서(`git` 출력 인코딩, README 검사 단계) 돌리지 못했다. 글꼴 항목은 pubspec 과 번들 파일을 직접 확인했다. 이번 변경과는 무관한 기존 문제.
- **굵기 300 앱**: 이번에 처리한 곳 중에는 없음(시계 설정의 w300 1곳은 monospace 글꼴용).
- 로컬 빌드 폴더(`build/`, git 제외)에는 예전 서울남산체 파일이 남은 곳이 많다. Release 산출물에서는 지웠지만 Debug 빌드와 테스트 캐시에 남아 있으니, 로컬에서 설치 파일을 만들기 전에 `flutter clean` 을 권한다.

### 작업 중인 변경이 있던 5곳 (이후 처리)

미커밋 변경이 있거나 main 이 아닌 브랜치에 있던 5곳은 사용자의 작업 폴더를 건드리지 않고, 별도 작업 폴더(`git worktree`)에서 `origin/main` 기준으로 같은 절차를 적용해 병합했다. 사용자가 수정 중이던 파일과 겹치는 파일(기록 문서 1개)은 바꾸지 않았다. 변경 전후 `analyze`·`test` 에서 새 실패는 없고(`snapdock` 의 임시 폴더 잠김 테스트는 가끔 실패하는 환경 문제), Windows 빌드는 4곳 성공(나머지 1곳은 모바일 전용). 이 앱들의 원래 폴더는 아직 `origin/main` 보다 뒤처져 있으니 사용자가 `git pull` 로 받으면 된다.

### 이 컴퓨터 폴더에 없던 저장소 (이후 처리)

`gh` 로 저장소 파일 목록(git tree)을 훑어 서울남산체 파일이 있는 곳을 찾았다. `portside-flutter`, `news-feeder`, 웹 사이트 형태 비공개 2곳은 위 표대로 병합했다.

- **표에 없던 비공개 Flutter 저장소 3곳**: 서울남산체 파일이 있었다. 2곳은 사용자가 범위에 넣어 같은 절차로 병합했다. 나머지 1곳은 `taskbench` 의 원본으로 "원본 앱은 수정하지 않는다"는 저장소 규칙이 있어 범위에서 뺐고, 서울남산체가 그대로 남아 있다(수정 여부는 사용자가 정한다).
- 대상이 아닌 곳: 곧 삭제할 옛 저장소 1곳, 보관(archived) 저장소 1곳, `application-release-templates`(이미 처리).
- `daylight-terminal-flutter` 는 `staging` 에만 병합돼 기본 브랜치(`main`)에는 아직 서울남산체가 남아 있다(`staging` 릴리스 때 반영).

## 릴리스 결과 (2026-12-02)

글꼴 교체를 반영한 새 설치 파일을 앱마다 버전을 올리고 태그를 달아 릴리스했다(`scripts/bump-version.sh`, Avalonia 는 `Directory.Build.props` 의 `AppVersion`·`AppBuild`). 버전 올리기 PR 을 병합한 뒤 `main` 에 `vX.Y.Z` 태그를 달았고, 릴리스 워크플로가 모두 성공해 GitHub Release 에 설치 파일과 `SHA256SUMS.txt` 가 올라왔다. 이 컴퓨터에서 앱 창을 띄워 보지는 못했다.

### 공개 저장소 (14곳)

| 저장소 | 릴리스 | 버전 폭 |
| --- | --- | --- |
| `daylight-broom-flutter` | [v0.8.1](https://github.com/jejezz/daylight-broom-flutter/releases/tag/v0.8.1) | 패치 |
| `daylight-terminal-flutter` | [v1.6.1](https://github.com/jejezz/daylight-terminal-flutter/releases/tag/v1.6.1) | 패치 |
| `bank-service-killer` | [v0.4.1](https://github.com/jejezz/bank-service-killer/releases/tag/v0.4.1) | 패치 |
| `daylight-taskbench` | [v0.7.1](https://github.com/jejezz/daylight-taskbench/releases/tag/v0.7.1) | 패치 |
| `lab-daemon-flutter` | [v0.3.1](https://github.com/jejezz/lab-daemon-flutter/releases/tag/v0.3.1) | 패치 |
| `dove-zip-flutter` | [v0.10.1](https://github.com/jejezz/dove-zip-flutter/releases/tag/v0.10.1) | 패치 |
| `portside-flutter` | [v0.4.1](https://github.com/jejezz/portside-flutter/releases/tag/v0.4.1) | 패치 |
| `daylight-pdf-flutter` | [v0.6.0](https://github.com/jejezz/daylight-pdf-flutter/releases/tag/v0.6.0) | 마이너 |
| `allwinner-flashing-tool-macos` | [v1.7.0](https://github.com/jejezz/allwinner-flashing-tool-macos/releases/tag/v1.7.0) | 마이너 |
| `notes2hub-flutter` | [v0.5.0](https://github.com/jejezz/notes2hub-flutter/releases/tag/v0.5.0) | 마이너 |
| `snapdock-flutter` | [v0.9.0](https://github.com/jejezz/snapdock-flutter/releases/tag/v0.9.0) | 마이너 |
| `daylight-commander-avalonia` | [v1.5.2](https://github.com/jejezz/daylight-commander-avalonia/releases/tag/v1.5.2) | 패치 |
| `daylight-compare-avalonia` | [v0.4.0](https://github.com/jejezz/daylight-compare-avalonia/releases/tag/v0.4.0) | 마이너 |
| `jacksbean-avalonia` | [v0.2.0](https://github.com/jejezz/jacksbean-avalonia/releases/tag/v0.2.0) | 마이너 |

- 버전 폭은 마지막 태그 이후 `feat` 커밋이 있으면 마이너, 글꼴 수정뿐이면 패치로 정했다. 글꼴 외의 새 기능·수정(`snapdock` 의 편집기, `daylight-pdf-flutter` 의 HWP→PDF 변환, 업데이트 알림 개선 등)도 같은 릴리스에 함께 들어갔다.
- Avalonia 3곳의 릴리스 파일이 이전보다 하나 적은 4개인 것은 의도다(마지막 태그 이후 커밋에서 Windows 휴대용 zip 을 릴리스에서 뺐다).
- `daylight-terminal-flutter` 는 `staging` 이 아니라 `main` 에서 릴리스했다(`staging` 을 `main` 에 병합 완료).

### 비공개 저장소

- Flutter 앱 4곳(회사 조직 저장소 1곳 포함)을 같은 방식으로 릴리스했다. 이름은 이 표에 쓰지 않는다.
- 릴리스하지 않은 곳: 사용자가 따로 릴리스하는 1곳, 아직 개발 중인 첫 릴리스 전 앱 1곳, 모바일 전용(안드로이드·iOS)이라 이번 범위(데스크톱) 밖인 3곳.

### 릴리스하지 않은 공개 저장소

| 저장소 | 사유 |
| --- | --- |
| `code-profiler-flutter` | 아직 개발 중인 단계(첫 릴리스 전). 태그·릴리스가 없어 서울남산체 설치 파일이 배포된 적 없음. 글꼴 교체는 `main` 에 들어 있어 첫 릴리스 때 반영됨 |
| `news-feeder` | 개발 중단. 릴리스 워크플로·태그도 없음 |

### 릴리스 방식 메모 (이후 앱에 같은 일을 할 때)

- 임시 복제본에서 작업하면 사용자의 작업 폴더(미커밋 변경, 뒤처진 브랜치)를 건드리지 않는다.
- 태그 전에 기본 브랜치에 서울남산체 파일이 0개인지 확인했다.
- Windows 에서 `tools/audit_app.py` 는 `python3` 명령이 파이썬이 아니라서 중간에 멈춘다. 임시 복사본에서 `python3` 를 현재 파이썬으로 바꿔 돌렸다.
- GitHub 가 일시적으로 502 를 내는 경우가 있어 PR 생성은 재시도하는 편이 낫다.

## 라이선스 확인이 필요한 다른 글꼴 (건드리지 않고 사용자에게 알림)

- `clipartkorea_*.ttf` (공개 앱 2곳), `payback.ttf`, `tway_air.ttf`(비공개 앱) — 재배포 조건 미확인
- `agave_nerd_font_mono_*.ttf` — 별도 라이선스 확인

## 작업 후 남는 일 (사용자 몫)

- ~~버전을 올려 새 설치 파일을 릴리스해야 이후 배포본에서 서울남산체가 빠진다~~ → 정해진 범위는 위 "릴리스 결과"대로 릴리스했다. 이미 나간 설치 파일 안의 글꼴은 못 지운다.
- git 기록에 남은 옛 글꼴 파일은 그대로 둔다(결정됨).
