# Flutter 데스크톱 릴리스 워크플로 템플릿

macOS/Windows/Linux용 Flutter 데스크톱 앱의 설치 파일을 만들어 GitHub
Release에 올리는 구성입니다. 공개 저장소는 **CI**, 비공개 저장소는 **로컬
패키징**이 기본입니다 ([규칙](../conventions/workflow.md)). 릴리스는 사용자가
Daylight Taskbench에서 하며, 에이전트는 시키지 않는 한 하지 않습니다. macOS는 Developer ID 서명 + 공증까지
포함합니다 — [portside-flutter](https://github.com/jejezz/portside-flutter)
저장소에서 실제로 검증한 뒤 이 템플릿으로 일반화했습니다.

모바일(iOS/Android)용 템플릿은 여기가 아니라 [../mobile/](../mobile/)입니다 — 배포 방식(스토어 심사 vs GitHub Release 직접 배포)이 근본적으로 달라서 별도로 관리합니다.

## 구성

| 것 | 위치 |
|---|---|
| 로컬 방식: 패키징·업로드 스크립트 | [`scripts/package.sh`](scripts/package.sh) |
| CI 방식: `publish` 입력으로 게시하는 워크플로 | [`.github/workflows/release-ci.yml`](.github/workflows/release-ci.yml) |
| 비공개 저장소의 선택: Windows만 GitHub에서 빌드 | [`.github/workflows/build-windows.yml`](.github/workflows/build-windows.yml) |
| 릴리스 노트 머리말 | [`.github/release-notes-header.md`](.github/release-notes-header.md) |
| Windows Inno Setup 스크립트 | [`installer/windows/app.iss`](installer/windows/app.iss) |
| Linux 설치 스크립트 | [`linux/install.sh`](linux/install.sh) |

## 로컬 방식 (비공개 저장소)

태그를 `main`에 푸시한 뒤, 앱이 지원하는 OS마다 태그와 같은 커밋에서
실행합니다 (Windows는 Git Bash).

```bash
scripts/package.sh --upload v1.4.2
```

`--upload` 없이 실행하면 `dist/`에 만들기만 합니다 (빌드 확인용). 업로드하면
릴리스가 없을 때는 **초안**으로 만들고, `SHA256SUMS.txt`에서 이 OS의 줄만
갱신합니다. 모든 OS를 올린 뒤 게시합니다.

```bash
gh release edit v1.4.2 --draft=false
```

[Daylight Taskbench](https://github.com/jejezz/daylight-taskbench)의 릴리스
흐름은 `scripts/package.sh`가 있는 저장소에서 같은 일을 버튼으로 합니다.

컴퓨터마다 한 번 필요한 준비입니다. 빠진 것은 설치 명령과 함께 한 번에
확인할 수 있습니다.

```bash
scripts/package.sh --check
```


| OS | 준비 |
|---|---|
| 공통 | Flutter(`package.sh`의 `FLUTTER_VERSION`과 같게), `gh auth login` |
| macOS | Xcode, CocoaPods(`macos/Podfile`이 있을 때), `brew install create-dmg`, 키체인에 "Developer ID Application" 인증서, 공증 정보 저장: `xcrun notarytool store-credentials daylight-notary --apple-id <Apple ID> --team-id <Team ID>` (앱 암호를 물어봅니다) |
| Windows | Git for Windows, Visual Studio(C++를 사용한 데스크톱 개발), Inno Setup 6 |
| Linux | `clang cmake ninja-build pkg-config libgtk-3-dev liblzma-dev` |

### Windows PC 없이 Windows 설치 파일 만들기

`build-windows.yml`을 함께 복사해 두면 원할 때만 GitHub에서 Windows 설치 파일을
만들 수 있습니다. 비공개 저장소의 Actions 사용 시간을 쓰므로 손으로만 실행합니다.

```bash
gh workflow run build-windows.yml --ref staging      # 시험용, 이름에 커밋이 붙음
gh workflow run build-windows.yml --ref v1.4.2       # 릴리스에 올릴 것
gh run download <실행 번호> --name windows-installer
```

빌드 내용은 `scripts/package.sh`를 그대로 따릅니다. `app_tools`에 Flutter와 Inno
Setup 말고 다른 준비물을 적은 앱은 워크플로에 설치 단계를 더합니다. 규칙은
[workflow.md](../conventions/workflow.md)의 "비공개 저장소의 예외"에 있습니다.

## CI 방식 (공개 저장소)

태그(`vX.Y.Z`, `vX.Y.Z-rc.N`)를 `main`에 푸시한 뒤, 그 태그에서
`publish=true`로 실행하면 GitHub Actions가 빌드해서 게시합니다. 태그 푸시만으로는
아무것도 돌지 않습니다. [Daylight
Taskbench](https://github.com/jejezz/daylight-taskbench)의 릴리스 흐름이 같은
일을 버튼으로 합니다.

```bash
gh workflow run release-ci.yml --ref v1.4.2 -f publish=true
```

빌드만 확인하려면 `publish` 없이 실행합니다 (게시하지 않습니다).

```bash
gh workflow run release-ci.yml --ref main
```

다음 순서로 돕니다.

1. **`check`** — 다음 중 하나라도 해당하면 여기서 멈춥니다.
   - 태그가 `pubspec.yaml` 버전과 다름
   - `Cargo.toml` 버전이 다름 (파일이 있을 때)
   - `lib/app_identity.dart`의 표시 이름이 `PRODUCT_NAME`과 다름
   - 번역이 빠짐 (`l10n.yaml`이 있을 때)

   이 잡은 표시 이름(`PRODUCT_NAME`), 파일 이름(표시 이름에서 공백 제거),
   버전을 뒤 잡에 넘깁니다.
2. **`build-macos` / `build-windows` / `build-linux`** 를 병렬로 돌립니다.
3. **`release`** — 셋 다 성공했을 때만 `SHA256SUMS.txt`를 만들고, GitHub
   Release를 한 번에 만듭니다.
   - 제목: `<표시 이름> vX.Y.Z`
   - 노트: 머리말 + 자동 생성 노트
   - 프리릴리스 태그면 `--prerelease`로 만듭니다.

하나라도 실패하면 릴리스가 만들어지지 않습니다. `publish=true`가 아니거나
브랜치에서 실행하면 1~2단계만 도는 빌드 확인이고 릴리스를 만들지 않습니다.

산출물 이름 ([packaging.md](../conventions/packaging.md) §1):
`DoveZip-1.4.2-macos-universal.dmg`, `DoveZip-1.4.2-windows-x64-setup.exe`,
`DoveZip-1.4.2-linux-x64.tar.gz`, `SHA256SUMS.txt`

## 사용 방법

1. macOS/Windows/Linux 플랫폼 폴더가 먼저 있어야 합니다:
   ```bash
   flutter create --platforms=macos,windows,linux .
   ```
2. 이 폴더의 내용을 새 앱 저장소의 같은 경로에 복사합니다.
   - `.github/release-notes-header.md` → 저장소 루트 `.github/`
   - `installer/windows/app.iss` → 저장소 루트 `installer/windows/`
   - **저장소 공개 여부에 맞는 방식** (다른 쪽은 선택):
     - 로컬(비공개): `scripts/package.sh` → 저장소 루트 `scripts/` (실행 권한 유지).
       `.gitignore`에 `/dist/`를, `.gitattributes`에 `*.sh text eol=lf`를
       더합니다 (Windows에서 CRLF로 받으면 Git Bash가 실행하지 못합니다).
       앱마다 다른 것(지원 OS, macOS 아키텍처, `.desktop` 분류·MIME,
       dart-define, 추가 준비물, 빌드 앞뒤 단계)은 스크립트 위쪽 "this app"
       블록에만 적습니다. 그래야 템플릿이 바뀌었을 때 그 블록만 남기고
       통째로 바꿀 수 있습니다.
     - 로컬 방식의 선택: `.github/workflows/build-windows.yml` → 저장소 루트
       `.github/workflows/`
     - CI(공개): `.github/workflows/release-ci.yml` → 저장소 루트
       `.github/workflows/`
   - `linux/install.sh` → 저장소 루트 `linux/`
   - **방식과 상관없이** `.gitattributes`에 Flutter가 다시 만드는 등록 파일을 LF로 고정하는
     세 줄을 더합니다. Windows(`core.autocrlf=true`)에서는 `pub get`·빌드마다 줄바꿈만 달라져
     "수정됨"이 되고, 체크아웃이 태그와 같을 때 `package.sh`가 "tracked files have uncommitted
     changes"로 멈춥니다. 앱에 없는 플랫폼의 줄은 빼도 됩니다 (Linux는 `linux/flutter/…`).
     ```
     macos/Flutter/GeneratedPluginRegistrant.swift text eol=lf
     windows/flutter/generated_plugin_registrant.* text eol=lf
     windows/flutter/generated_plugins.cmake text eol=lf
     ```
   - [`../common/`](../common/)도 함께 적용합니다. 특히 아이콘 스크립트가
     만드는 `linux/runner/resources/app_icon.png`가 없으면 Linux 빌드가
     실패합니다.
3. **이름과 식별자를 맞춥니다** ([identity.md](../conventions/identity.md)).
   - `macos/Runner/Configs/AppInfo.xcconfig`의 `PRODUCT_NAME`: 표시 이름.
     CI는 표시 이름과 파일 이름을 여기서 읽습니다.
   - `linux/CMakeLists.txt`의 `APPLICATION_ID`: `com.example.*`이면 CI가
     실패합니다.
4. **`installer/windows/app.iss`에서 두 곳을 고칩니다.** 나머지는 CI가
   넘겨줍니다.
   - `AppId`: GUID를 새로 발급해서 넣습니다.
   - `MyAppURL`: 이 앱의 GitHub 저장소 주소.
   ```powershell
   [guid]::NewGuid()
   ```
   `AppId`는 한 번 릴리즈를 낸 뒤에는 절대 바꾸지 마십시오 — 바꾸면
   Windows가 다음 버전을 다른 앱으로 인식해서 업그레이드/제거가 깨집니다.
5. `.github/release-notes-header.md`의 `__MIN_MACOS__`를 앱의 최소 macOS
   버전으로 바꿉니다.
6. **CI 방식일 때만**: 저장소 Settings → Secrets and variables →
   Actions 에 아래 시크릿을 등록합니다.

   | 플랫폼 | 시크릿 | 비고 |
   |---|---|---|
   | macOS | `MACOS_CERTIFICATE_P12_BASE64` | Developer ID Application 인증서를 `.p12`로 내보낸 뒤 `base64 -i cert.p12 \| pbcopy` |
   | macOS | `MACOS_CERTIFICATE_PASSWORD` | 위 `.p12` 내보낼 때 지정한 암호 |
   | macOS | `MACOS_KEYCHAIN_PASSWORD` | CI가 빌드 중에만 쓰는 임시 키체인 암호 — 아무 문자열이나 새로 만들어서 등록 |
   | macOS | `APPLE_ID` | 노터라이즈용 Apple ID 이메일 |
   | macOS | `APPLE_ID_PASSWORD` | **앱 암호(app-specific password)** — [appleid.apple.com](https://appleid.apple.com)에서 발급. 계정 비밀번호 아님 |
   | macOS | `APPLE_TEAM_ID` | [developer.apple.com/account](https://developer.apple.com/account) → Membership details의 10자리 Team ID (iOS와 같은 값이면 재사용 가능) |
   | Windows | 없음 | 서명하지 않는 인스톨러 — SmartScreen이 "확인되지 않은 게시자" 경고를 띄우지만 "추가 정보 → 실행"으로 넘어갈 수 있음 |
   | Linux | 없음 | tarball만 생성, 서명 개념 자체가 없음 |

   `APPLE_TEAM_ID`는 iOS 템플릿([../mobile/](../mobile/))에서
   이미 등록했다면 같은 값을 그대로 재사용하면 됩니다. 다만 `APPLE_ID`/
   `APPLE_ID_PASSWORD`/인증서는 목적(노터라이즈 vs match)이 다르므로 새로
   준비해야 합니다.
7. **`windows/CMakeLists.txt`의 `APPLY_STANDARD_SETTINGS`에 `/utf-8`을 더합니다.**
   `flutter create`가 만든 파일이라 템플릿에 없습니다. 한국어 Windows(코드 페이지 949)는 UTF-8
   소스를 잘못 읽어 비ASCII 문자(`©`, `—` 등)가 든 플러그인(`media_kit_video`,
   `connectivity_plus`, `printing` 등)에서 경고 C4819를 내고, 같은 함수의 `/WX` 때문에 빌드가
   실패합니다. 지금 플러그인이 안전해도 나중에 추가·갱신할 때 터지므로 처음부터 넣습니다.
   ```cmake
   target_compile_options(${TARGET} PRIVATE /utf-8)
   ```

## Developer ID 인증서가 아직 없다면

당장 서명 없이 먼저 배포해보고 싶다면 `release-ci.yml`의 "Import Developer ID
certificate", "Sign app", "Notarize DMG" 세 스텝을 지우십시오. `flutter
build macos --release`가 만드는 애드혹(ad-hoc) 서명 그대로 DMG를 만들어
올리며, 받는 사람 Mac에서는 Gatekeeper가 "확인되지 않은 개발자" 경고를
띄웁니다 — 나중에 인증서가 생기면 이 템플릿의 해당 스텝을 다시 가져오면
됩니다.

## 검증 상태

**로컬 패키징 (2026-12-08)**: `scripts/package.sh`는 가짜 `flutter`·`gh`로
업로드, 체크섬 합치기, 잘못된 태그 거부만 확인했습니다. **실제 빌드·서명·
공증·업로드는 세 OS 모두 아직 돌려 보지 않았습니다.** 처음 적용하는 앱에서
프리릴리스 태그로 확인하고 결과를 여기에 적습니다. 아래 기록은 CI 방식
(당시 파일 이름 `release.yml`) 쪽입니다.

**"this app" 블록과 앱 18개 적용 (2026-12-08)**: CI를 쓰던 Flutter 데스크톱
앱 18개를 로컬 방식으로 옮기면서, 앱마다 다른 것을 위쪽 블록(설정 + 훅
`app_tools`/`app_before_build`/`app_after_build`)으로 모았습니다. Windows에서
`scripts/package.sh`(업로드 없이)로 모든 앱의 설치 프로그램까지 만들어
확인했습니다. 그 과정에서 두 가지를 고쳤습니다.
- Git Bash가 내보내는 환경 변수 `OS=Windows_NT`를 스크립트의 `OS`가 덮어써
  MSBuild(.NET NativeAOT)가 다른 OS로 판단했습니다 → 변수 이름을 `TARGET_OS`로.
- Windows 파이썬이 콘솔 코드 페이지(cp949)로 출력해 `check_readme.py`가
  `—`에서 멈췄습니다 → `PYTHONUTF8=1`.
macOS·Linux 빌드와 실제 업로드는 아직입니다.

**conventions-v1 개편 (2026-09-24)**: `check` 잡, 산출물 이름 규칙,
프리릴리스, `SHA256SUMS.txt`, Linux `.desktop`·아이콘·`install.sh`,
Inno Setup 한/영 설치 화면을 더했습니다. 아래 두 가지는 빈 Flutter 앱으로
로컬에서 확인했습니다.
- `check` 잡의 스크립트: 태그 불일치, `Cargo.toml` 불일치, 표시 이름
  불일치, 프리릴리스 판별, 번역 누락 검출
- Linux 패키징 단계와 `install.sh`: 설치와 제거

**`publish` 입력 방식 (2026-12-09)**: 태그 push 트리거를 없애고 태그에서
`publish=true`로 실행할 때만 게시하도록 바꿨습니다. Daylight Taskbench의
`detectReleaseWorkflows`가 이 파일을 CI 릴리스 워크플로로 인식하는 것은
확인했지만, **GitHub 러너에서 이 방식의 게시는 아직 돌려 보지 않았습니다.**

**GitHub 러너에서 태그 릴리스를 끝까지 돌려 본 것은 아직입니다.** 이
템플릿을 처음 적용하는 앱에서 `v0.1.0`으로 확인하고, 결과를 여기에
적습니다.

이전 버전의 검증 기록:

`build-macos`(서명+공증 포함) / `build-windows` / `build-linux` / `release`
네 잡 모두 [portside-flutter](https://github.com/jejezz/portside-flutter)에서
실제 태그 릴리즈로 끝까지 통과하는 것을 확인했습니다 — 다운로드한 macOS DMG를
`spctl -a -t execute`로 검사해 `accepted, source=Notarized Developer ID`가
뜨는 것까지 확인했습니다 (2026-09-21).

**수정 (2026-09-24)**: [dove-zip-flutter](https://github.com/jejezz/dove-zip-flutter)에
적용하다가 `build-windows`의 "Package installer" 단계가 ISCC의 `You may not
specify more than one script filename` 오류로 실패했습니다. Git Bash가
`/DMyAppName=...` 같은 ISCC 옵션을 POSIX 경로로 보고 Windows 경로로 바꿔
넘긴 것이 원인이라, 이 단계에 `MSYS_NO_PATHCONV=1` /
`MSYS2_ARG_CONV_EXCL=*`를 설정해 인자를 그대로 넘기도록 고쳤습니다(Windows
러너에서 설치 프로그램 생성 확인). 이 설정이 없던 portside 검증 당시에는
드러나지 않았습니다 — 이 템플릿을 이미 복사해 쓰는 앱이 있다면 같은 두 줄을
더하십시오.

## 참고: 나중에 Windows 코드 서명이 필요해지면

fastlane 생태계가 Windows를 사실상 지원하지 않으므로, 코드 서명
인증서(EV 인증서 권장 — SmartScreen 평판이 즉시 쌓임)로 `signtool.exe`를
직접 호출하는 스텝을 `build-windows` 잡에 추가해야 합니다. 지금은 이게
필요해지는 시점에, 그때 쓸 인증서를 기준으로 다시 설계하는 편이 낫습니다.
