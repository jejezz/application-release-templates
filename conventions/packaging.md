# OS별 패키징 규칙

## 현재 상태: 파일 이름이 앱마다, OS마다 다름

| 앱 | macOS | Windows | Linux |
|---|---|---|---|
| portside | `Portside-v0.1.8.dmg` | `PortsideSetup-0.1.8.exe` | `Portside-v0.1.8-linux-x64.tar.gz` |
| daylight | `DaylightCommander-macos.dmg` (버전 없음) | `DaylightCommander-Setup.exe` | `DaylightCommander-linux.tar.gz` |
| allwinner | `Allwinner Flasher-v1.1.2.dmg` (공백) | `AllwinnerFlasherSetup-1.1.2.exe` | `aw_flasher-v1.1.2-linux-x64.tar.gz` |
| dove-zip | `DoveZip-v0.1.1.dmg` | `DoveZipSetup-0.1.1.exe` | `dove_zip-v0.1.1-linux-x64.tar.gz` |
| MacBroom | `MacBroom-1.0.1.dmg` + `.zip` | — | — |

`v`가 붙는지, 이름 형식(PascalCase / snake_case / 공백), OS·아키텍처 표기가
모두 섞여 있습니다.

## 규칙

### 1. 산출물 파일 이름

```
<FileName>-<버전>-<os>-<arch>[-setup].<ext>
```

- `<FileName>`은 [identity.md](identity.md)의 파일 이름(PascalCase, 공백
  없음)입니다.
- `<버전>`에는 `v`를 붙이지 않습니다 (예: `1.4.2`, `1.5.0-rc.1`).
- `<os>`는 `macos`, `windows`, `linux`, `android`, `ios` 중 하나입니다.
- `<arch>`는 `universal`(Flutter macOS 기본), `arm64`, `x64` 중 하나입니다.

| OS | 파일 | 예 |
|---|---|---|
| macOS | DMG | `DoveZip-1.4.2-macos-universal.dmg` |
| Windows | Inno Setup 설치 프로그램 | `DoveZip-1.4.2-windows-x64-setup.exe` |
| Linux | tarball | `DoveZip-1.4.2-linux-x64.tar.gz` |
| 모두 | 체크섬 | `SHA256SUMS.txt` |

Rust 등 네이티브 코드 때문에 한 아키텍처만 빌드되면(allwinner는 arm64만),
그 아키텍처를 적습니다.

### 2. macOS

- 형식은 DMG이고, `create-dmg`로 Applications 링크가 있는 창을 만듭니다.
  창 크기와 배치는 템플릿 값(500×300, 아이콘 100, 링크 380,120)을
  그대로 씁니다.
- 서명은 Developer ID Application + hardened runtime + `--timestamp`로
  합니다.
- 공증은 `notarytool submit --wait` 후 `stapler staple`로 합니다. 받은
  DMG를 `spctl -a -t execute`로 검사해 `Notarized Developer ID`가
  나와야 완료입니다.
- 볼륨 이름은 표시 이름(공백 허용)입니다.
- 최소 macOS 버전의 원본은 `macos/Runner.xcodeproj/project.pbxproj`의
  `MACOSX_DEPLOYMENT_TARGET`입니다 (Flutter 3.47은 Swift Package Manager를
  써서 Podfile이 없을 수 있습니다. Podfile이 있으면 같은 값으로 맞춥니다).
  이 값을 릴리스 노트 헤더의 `__MIN_MACOS__`에 적습니다.
- 메뉴바 전용 앱(MacBroom)은 `LSUIElement = true`로 둡니다. 이런 앱도
  정보 창 진입 경로는 필요합니다 ([about-dialog.md](about-dialog.md)).

### 3. Windows (Inno Setup)

템플릿 [`../desktop/installer/windows/app.iss`](../desktop/installer/windows/app.iss)
기준이며, 아래 항목을 필수로 둡니다.

| 지시어 | 값 |
|---|---|
| `AppId` | 앱마다 새 GUID. 릴리스 후 변경 금지 |
| `AppName` | 표시 이름. `package.sh`·CI가 `AppInfo.xcconfig`의 `PRODUCT_NAME`에서 읽습니다 (dove-zip 방식). `pubspec.yaml`의 `name:`을 쓰면 snake_case가 됩니다 |
| `AppVersion`, `VersionInfoVersion` | 태그에서 `v`를 뺀 값 |
| `AppPublisher`, `AppPublisherURL`, `AppCopyright` | [identity.md](identity.md) 값 |
| `OutputBaseFilename` | `{#MyFileName}-{#MyAppVersion}-windows-x64-setup` |
| `SetupIconFile`, `UninstallDisplayIcon` | 앱 아이콘 |
| `MyFirstReleaseYear` | 첫 릴리스 연도 (2026이 아닌 해에 시작한 앱은 고칩니다) |
| `[InstallDelete]` | 예전 설치 프로그램이 다른 위치(시작 메뉴 폴더 등)에 만든 바로가기를 지웁니다. 템플릿으로 바꾸는 기존 앱만 필요합니다 |
| `[Languages]` | `english` + `korean`. 설치 프로그램 문구는 이 파일의 번역을 따르고 `.iss`에 한국어를 하드코딩하지 않습니다 |

- 설치 위치는 `{autopf}\<표시 이름>`입니다.
- 바탕화면 아이콘은 선택 항목이고 기본값은 체크 해제입니다.
- 설치 후 "앱 실행"은 `explorer.exe`를 거칩니다. 설치 프로그램이 바로 띄운
  앱은 RedirectionGuard를 물려받아 사용자가 만든 심볼릭 링크를 따라가지
  못합니다 (Flutter 플러그인 링크, winget 링크).
- 코드 서명은 아직 하지 않습니다. SmartScreen 안내는 릴리스 노트 헤더에
  적습니다.
- WiX, MSIX는 쓰지 않습니다. allwinner의 `.wxs`는 검증되지 않았으므로
  지웁니다.

### 4. Linux

- 형식은 `build/linux/x64/release/bundle`을 `<FileName>/` 폴더로 묶은
  tar.gz입니다.
- 번들 안에 다음 파일을 **함께 넣습니다** (지금은 어느 앱도 넣지 않음).
  - `<FileName>/share/icons/hicolor/512x512/apps/<app-id>.png`
  - `<FileName>/share/applications/<app-id>.desktop`
  - `<FileName>/install.sh`: `~/.local` 아래에 앱, 아이콘, 메뉴 항목을
    설치합니다. `--remove`로 제거합니다. 원본은
    [`desktop/linux/install.sh`](../desktop/linux/install.sh)이고, 앱의
    `linux/install.sh`로 복사해 둡니다.
  - `<app-id>`는 `linux/CMakeLists.txt`의 `APPLICATION_ID`입니다.
    `.desktop` 파일 이름이 이 값과 같아야 GNOME이 실행 중인 창과
    아이콘을 연결합니다. `com.example.*`이 남아 있으면 CI가 실패합니다.
- AppImage, deb, rpm은 요청이 생길 때 추가합니다.

### 5. Android / iOS

[`../mobile/`](../mobile/) 템플릿 방식입니다. Android는 AAB만 Play 내부
테스트 트랙으로, iOS는 TestFlight로 보냅니다. 파일 이름은 스토어로 바로
올라가므로 Flutter 기본값을 그대로 씁니다. 사이드로딩용 APK가 필요할
때만 위 1번 규칙으로 이름을 붙여 Release에 첨부합니다.

### 6. 로컬 패키징 스크립트

로컬 방식(비공개 저장소의 기본, [workflow.md](workflow.md))의 데스크톱 산출물은 `scripts/package.sh`
([`../desktop/scripts/package.sh`](../desktop/scripts/package.sh))로 만듭니다.
이름과 형식은 위 1~4번을 따릅니다.

- 앱마다 다른 로컬 릴리스 스크립트(`scripts/release.sh` 등)를 따로 두지
  않습니다. 앱 고유의 설정과 빌드 단계(Rust, 도우미 실행 파일, MIME 형식,
  dart-define 등)는 `package.sh` 위쪽 "this app" 블록에만 넣습니다 (지원 OS
  `PLATFORMS`, `MACOS_ARCH`, `DESKTOP_CATEGORIES`·`DESKTOP_MIME_TYPES`,
  `BUILD_ARGS`, `app_tools`·`app_before_build`·`app_after_build`). 나머지는
  템플릿과 같게 두어, 템플릿이 바뀌면 블록만 남기고 통째로 바꿉니다.
- Avalonia 앱은 [`../avalonia/scripts/package.sh`](../avalonia/scripts/package.sh)를
  씁니다. 규칙은 같습니다.
- 템플릿의 패키징 단계를 고칠 때는 `package.sh`와 `release-ci.yml`을 함께
  고칩니다. 어느 방식을 골라도 산출물이 같아야 합니다.
- 업로드(`--upload`)와 게시는 사용자가 합니다. 에이전트는 시키지 않는 한
  `--upload` 없는 빌드 확인까지만 합니다.
- 서명·공증 정보는 스크립트나 저장소에 적지 않고 키체인(macOS
  `notarytool store-credentials`)에 둡니다.
