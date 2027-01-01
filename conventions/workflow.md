# 릴리스 빌드 규칙 (CI 또는 로컬 패키징)

## 누가 릴리스하나

**릴리스(버전 올림·태그·업로드·게시)는 사용자가 [Daylight
Taskbench](https://github.com/jejezz/daylight-taskbench)에서 합니다.**
에이전트(Claude 등)는 사용자가 시키지 않는 한 하지 않습니다. 에이전트가 하는
일은 점검, 워크플로·스크립트 준비, 게시하지 않는 빌드 확인까지입니다.

## 원칙: 데스크톱 릴리스의 기본 방식은 저장소 공개 여부로 정한다

| 저장소 | 기본 방식 | 이유 |
|---|---|---|
| **공개(public)** | **CI** | 공개 저장소의 GitHub Actions는 무료이고 사용 시간 제한이 없다 |
| **비공개(private)** | **로컬** | 비공개 저장소는 무료 사용 시간에 한도가 있다 (macOS 러너는 10배로 차감) |

| | CI | 로컬 |
|---|---|---|
| 복사하는 파일 | [`.github/workflows/release-ci.yml`](../desktop/.github/workflows/release-ci.yml) | [`scripts/package.sh`](../desktop/scripts/package.sh) |
| 게시를 시작하는 것 | 태그에서 `publish=true`로 실행 | OS마다 `--upload` 후 초안 게시 |
| 태그를 푸시하면 | 아무것도 공개되지 않음 | 아무것도 공개되지 않음 |
| 필요한 것 | GitHub 시크릿 | 지원하는 OS의 컴퓨터, 컴퓨터마다 서명 준비 |

공개 여부는 `gh repo view --json visibility`로 확인합니다.

- 공개 저장소에는 `release-ci.yml`이, 비공개 저장소에는 `scripts/package.sh`가
  **있어야** 합니다.
- 다른 쪽 파일도 함께 둘 수 있습니다. 둘 다 저절로 돌지 않고, Daylight
  Taskbench가 공개 여부에 맞는 쪽을 기본으로 고르며 사용자가 저장소별로 바꿀
  수 있습니다. 두 파일이 다 있으면 패키징 단계를 함께 고칩니다.
- 비공개 저장소는 Windows 설치 파일만 GitHub에서 만들 수 있습니다 (아래 "비공개
  저장소의 예외").
- 앱의 `CLAUDE.md`에 쓰는 방식을 적습니다.
- 태그 push로 게시하는 데스크톱 워크플로는 쓰지 않습니다. `package.sh --upload`는
  그런 워크플로가 있으면 멈춥니다.

(2026-12-08에 로컬을 기본으로 정했다가, 2026-12-09에 공개 여부로 나누고 CI를
태그 push 대신 `publish` 입력으로 시작하도록 바꿨습니다. 아래 "현재 상태" 표는
그 전의 CI 방식 기록입니다.)

### CI 방식

- 태그를 `main`에 푸시한 뒤, Daylight Taskbench가 그 태그에서 워크플로를
  실행합니다. 같은 일을 하는 명령은 다음과 같습니다.
  ```bash
  gh workflow run release-ci.yml --ref vX.Y.Z -f publish=true
  ```
- 검사·빌드·게시를 한 번에 합니다.
- `publish` 없이(또는 브랜치에서) 실행하면 빌드 확인이며 게시하지 않습니다.
- Daylight Taskbench는 `publish` 입력을 보고 CI 릴리스 워크플로로 인식하므로
  입력 이름을 바꾸지 않습니다.

### 로컬 방식

- OS마다 그 컴퓨터에서 `scripts/package.sh --upload vX.Y.Z`를 실행해 같은
  GitHub Release에 올립니다 (Daylight Taskbench의 버튼이 같은 일을 합니다).
- 릴리스는 **초안**으로 만들고, 지원하는 OS를 모두 올린 뒤 게시합니다.
  일부 OS 자산만 붙은 릴리스가 공개되지 않게 하기 위해서입니다 (앱의
  업데이트 확인에 잡힙니다).
- 스크립트는 아래 검사 잡과 같은 항목을 빌드 전에 확인하고, 체크아웃이
  태그와 다르면 멈춥니다.
- `SHA256SUMS.txt`는 하나이고, 각 OS는 자기 줄만 갱신합니다.

### 비공개 저장소의 예외: 원할 때만 Windows를 GitHub에서

비공개 저장소의 기본은 그대로 **로컬**입니다. Windows PC를 쓰기 어려울 때만
[`build-windows.yml`](../desktop/.github/workflows/build-windows.yml)을 **손으로**
실행합니다 (2027-01-02에 정함).

```bash
gh workflow run build-windows.yml --ref <브랜치 또는 vX.Y.Z>
```

- Windows만 빌드합니다. macOS 러너는 비싸므로 macOS는 로컬로 만듭니다.
- 빌드는 `scripts/package.sh`가 합니다. 워크플로에 빌드 명령을 따로 적지
  않습니다.
- `push`·`schedule` 트리거를 두지 않고, 태그와 릴리스를 만들거나 바꾸지
  않습니다. 결과는 5일 뒤 지워지는 아티팩트 `windows-installer` 하나입니다.
- 브랜치에서 만든 파일 이름에는 커밋이 들어갑니다. **릴리스에는 그 태그에서
  실행해 만든 파일만** 올리고, `SHA256SUMS.txt`에 줄을 더합니다 (Daylight
  Taskbench가 커밋을 확인하고 올립니다).
- 워크플로가 기본 브랜치에 있어야 실행할 수 있습니다.
- 공개 저장소에는 두지 않습니다. `release-ci.yml`이 모든 OS를 빌드합니다.

모바일(TestFlight / Play)은 이 선택의 대상이 아니며 태그로 CI가 올립니다.

## GitHub Actions

구체적인 YAML은 [`../desktop/.github/workflows/release-ci.yml`](../desktop/.github/workflows/release-ci.yml)과
[`../mobile/.github/workflows/`](../mobile/.github/workflows/)에 있습니다.
이 문서는 템플릿을 고치거나 앱에 맞게 바꿀 때 지켜야 할 규칙입니다.

## 현재 상태

| 앱 | 구조 | Flutter 버전 | 태그와 pubspec 검사 | 릴리스 노트 |
|---|---|---|---|---|
| portside | macOS 잡이 릴리스를 만들고, win/linux가 나중에 자산을 업로드 | `3.47.1` 고정 | ✗ | generate-notes |
| daylight | 3개 병렬 빌드 → `release` | `3.47.1` 고정 | ✗ | 헤더 파일 + generate-notes |
| allwinner | 3개 병렬 빌드 → `release` (+ Rust) | stable | ✗ | generate-notes |
| dove-zip | `check-version` → 3개 병렬 빌드 → `release` | stable | ✓ | generate-notes |
| saturn (mobile) | iOS / Android 각각 | stable | ✗ | — |

## 규칙

### 1. 트리거

- 데스크톱(`release-ci.yml`)은 `workflow_dispatch`만 씁니다. boolean 입력
  `publish`(기본 `false`)가 켜져 있고 태그에서 실행했을 때만 게시합니다
  ([tagging.md](tagging.md) §3). `push: tags`는 두지 않습니다.
- 비공개 저장소의 `build-windows.yml`도 `workflow_dispatch`만 씁니다.
- 모바일은 `push: tags: ["v*.*.*"]`로 트리거하고, `workflow_dispatch`(build
  number 덮어쓰기용)를 허용합니다.

### 2. 잡 구조: 검사 → 병렬 빌드 → 한 번에 릴리스

```
check ──┬─ build-macos ───┐
        ├─ build-windows ─┼─ release (태그 + publish=true일 때만: SHA256SUMS + gh release create)
        └─ build-linux ───┘
```

- **검사 잡은 필수입니다.** 데스크톱은 `check`, 모바일은
  `check-version`이라는 이름입니다. dove-zip에서 검증한 잡을 확장한 것으로,
  다음 경우 빌드를 중단합니다.
  - 태그와 `pubspec.yaml` 버전이 다름
  - `Cargo.toml` 버전이 다름 (파일이 있을 때)
  - `lib/app_identity.dart`의 `displayName`이 `PRODUCT_NAME`과 다름
  - 번역이 빠짐 (`l10n.yaml`이 있을 때)
  - README가 규칙에 어긋남 (`tool/readme/check_readme.py`가 있을 때).
    프리릴리스 태그는 구조만, 정식 태그는 전체를 검사합니다
- 데스크톱 `check` 잡은 표시 이름, 파일 이름, 버전, 프리릴리스 여부를
  출력하고, 빌드 잡은 이 값으로 산출물 이름을 짓습니다.
- 모든 플랫폼이 성공했을 때만 `release` 잡이 Release를 만듭니다.
  portside처럼 한 잡이 먼저 Release를 **공개로** 만들고 나머지가 업로드하는
  구조는 쓰지 않습니다. 일부 플랫폼 자산만 붙은 릴리스가 공개되기
  때문입니다 (로컬 패키징은 초안으로 이를 막습니다).
- `release` 잡만 `permissions: contents: write`를 가집니다.

### 3. 도구 버전 고정

```yaml
env:
  FLUTTER_VERSION: "3.47.1"
```

- Flutter는 `channel: stable` 대신 **버전을 고정**합니다. 같은 태그를
  다시 빌드해도 같은 결과가 나와야 하기 때문입니다. 올릴 때는 PR로
  올립니다.
- macOS 러너는 `macos-26`처럼 **이름을 명시**합니다. `macos-latest`는
  Xcode SDK가 예고 없이 바뀝니다.
- 액션은 메이저 버전으로 고정합니다 (`@v4`).

### 4. 릴리스 제목과 노트

- 제목은 `<표시 이름> v1.4.2`입니다 (예: `Dove Zip v1.4.2`).
- 노트는 GitHub가 만든 "What's Changed"(`releases/generate-notes` API)
  **뒤에** `.github/release-notes-header.md`(설치 안내)를 붙여 만듭니다.
  앱의 업데이트 팝업은 본문 앞부분만 보여 주므로 변경 내용이 위에 와야 합니다.
  (`gh release create --generate-notes`는 `--notes-file` 뒤에 붙으므로 순서를
  바꿀 수 없어 API로 따로 생성합니다.) 이 파일에는 다음을 적습니다.
  - OS별로 어떤 파일을 받아야 하는지
  - Windows SmartScreen 경고를 넘기는 방법 (코드 서명 전까지)
  - macOS 최소 버전
- 체크섬 파일 `SHA256SUMS.txt`를 함께 첨부합니다 ([packaging.md](packaging.md)).

### 5. 시크릿 이름

템플릿 README에 있는 이름을 그대로 씁니다. 앱마다 다른 이름을 만들지
않습니다.

| 용도 | 이름 |
|---|---|
| macOS 서명·공증 | `MACOS_CERTIFICATE_P12_BASE64`, `MACOS_CERTIFICATE_PASSWORD`, `MACOS_KEYCHAIN_PASSWORD`, `APPLE_ID`, `APPLE_ID_PASSWORD`, `APPLE_TEAM_ID` |
| iOS | `MATCH_*`, `APP_STORE_CONNECT_API_*`, `APPLE_TEAM_ID` |
| Android | `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD`, `PLAY_STORE_SERVICE_ACCOUNT_JSON` |

같은 계정의 여러 저장소에서 반복 등록하지 않으려면, 조직 수준 시크릿이나
`gh secret set --repos`를 사용합니다.

### 6. 템플릿과의 관계

- 워크플로 파일 첫 주석에 원본 템플릿과 적용한 규약 버전을 적습니다.
  ```yaml
  # From jejezz/application-release-templates desktop/ @ conventions-v1
  ```
- 앱에서 고친 내용이 다른 앱에도 필요하면 **먼저 템플릿에 반영**한 뒤 앱으로
  가져옵니다. dove-zip의 Windows ISCC 경로 문제가 이 순서로 처리된 사례입니다.
