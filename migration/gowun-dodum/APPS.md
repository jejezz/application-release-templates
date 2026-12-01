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
| (비공개 2개) | todo | `gh repo list` 와 `git ls-files` 로 찾는다. woff2 교체, 서버 배포는 하지 않음 |

## 2순위: 공개 Flutter 앱

| 저장소 | 폴더 | 상태 | 굵기 300 | 비고 |
| --- | --- | --- | --- | --- |
| `snapdock-flutter` | 루트 | todo | | `phosphor_duotone.ttf` 는 그대로 |
| `dove-zip-flutter` | 루트 | todo | 있음(light 글꼴 사용) | |
| `daylight-terminal-flutter` | 루트 | todo | | `agave_nerd_font_mono_*` 는 그대로, 라이선스 별도 확인 |
| `daylight-broom-flutter` | 루트 | todo | | |
| `daylight-taskbench` | 루트 | 위 "완료" 참고 | | |
| `allwinner-flashing-tool-macos` | `gui/` | todo | 있음(light 글꼴 사용) | |
| `notes2hub-flutter` | 루트 | todo | | |
| `lab-daemon-flutter` | 루트 | todo | | |
| `daylight-pdf-flutter` | 루트 | todo | | |
| `code-profiler-flutter` | `app/` | todo | | |
| `bank-service-killer` | 루트 | todo | | |
| `portside-flutter` | 루트 | todo | | `clipartkorea_*` 글꼴: 라이선스 확인 필요 |
| `news-feeder` | 루트 | todo | | `clipartkorea_*` 글꼴: 라이선스 확인 필요 |

## 3순위: 공개 Avalonia 앱

| 저장소 | 글꼴 폴더 | 상태 | 비고 |
| --- | --- | --- | --- |
| `daylight-compare-avalonia` | `src/DaylightCompare.App/Assets/Fonts/` | todo | 라이선스 `Assets/seoul-namsan.txt` |
| `daylight-commander-avalonia` | `src/DaylightCommander.App/Assets/Fonts/` | todo | 라이선스 `Assets/seoul-namsan.txt` |
| `jacksbean-avalonia` | `src/JackBean.App/Assets/Fonts/` | todo | 라이선스 `Assets/Licenses/seoul-namsan.txt` |

## 4순위: 비공개 Flutter 앱

| 저장소 | 상태 | 굵기 300 | 비고 |
| --- | --- | --- | --- |
| (비공개 약 10개) | todo | 일부 있음(light 글꼴 사용 앱 존재) | `gh repo list jejezz --visibility private` 로 찾는다. 이름은 이 표에 쓰지 않는다 |

## 라이선스 확인이 필요한 다른 글꼴 (건드리지 않고 사용자에게 알림)

- `clipartkorea_*.ttf` (공개 앱 2곳), `payback.ttf`, `tway_air.ttf`(비공개 앱) — 재배포 조건 미확인
- `agave_nerd_font_mono_*.ttf` — 별도 라이선스 확인

## 작업 후 남는 일 (사용자 몫)

- 버전을 올려 새 설치 파일을 릴리스해야 이후 배포본에서 서울남산체가 빠진다(이미 나간 설치 파일 안의 글꼴은 못 지움).
- git 기록에 남은 옛 글꼴 파일은 그대로 둔다(결정됨).
