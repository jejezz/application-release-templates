# 공통 파일 (모든 앱)

플랫폼이나 배포 방식과 관계없이 모든 앱에 복사하는 파일입니다. 각 파일이
구현하는 규칙은 [`../conventions/`](../conventions/)에 있습니다.

| 파일 | 앱 안 위치 | 규약 |
|---|---|---|
| [`lib/main.dart`](lib/main.dart) | 새 앱: `lib/main.dart` / 기존 앱: 참고만 | 아래 모든 것의 연결 예시 (창, 라이선스, 설정, 테마, 언어, macOS 메뉴, 앱 바, 빈 상태) |
| [`lib/theme/app_theme.dart`](lib/theme/app_theme.dart) | `lib/theme/app_theme.dart` | [ui-ux.md](../conventions/ui-ux.md), [theming.md](../conventions/theming.md), [fonts.md](../conventions/fonts.md) |
| [`lib/settings/`](lib/settings/) | `lib/settings/` | 테마·색 구성·언어 저장과 설정 창("외형" 구역) — [settings-screen.md](../conventions/settings-screen.md), [theming.md](../conventions/theming.md) §3, [localization.md](../conventions/localization.md) §3–5 |
| [`lib/window/title_bar_style.dart`](lib/window/title_bar_style.dart), [`windows/runner/`](windows/runner/), [`macos/Runner/`](macos/Runner/) | `lib/window/`, `windows/runner/`, `MainFlutterWindow.swift`에 붙여 넣음 | 제목 표시줄을 앱 바와 같은 색으로 — [title-bar.md](../conventions/title-bar.md) "적용: Flutter" |
| [`lib/window/window_placement.dart`](lib/window/window_placement.dart) | `lib/window/window_placement.dart` | 시작할 때 창 위치(듀얼 모니터·배율이 다른 Windows) — [window-placement.md](../conventions/window-placement.md) |
| [`lib/about/app_menu_bar.dart`](lib/about/app_menu_bar.dart) | `lib/about/app_menu_bar.dart` | macOS 앱 메뉴 About — [about-dialog.md](../conventions/about-dialog.md) §1 |
| [`test/`](test/) | `test/` (`<package>`를 바꿈) | 정보 창·설정·테마(색 구성, 상태 표시줄) 테스트 |
| [`lib/update/`](lib/update/) | `lib/update/` | 업데이트 알림 · 내려받기 · 설치 안내 — 아래 '업데이트' 절, `../updater/` 패키지 |
| [`lib/interop/app_registry.dart`](lib/interop/app_registry.dart) (연동이 필요한 앱만) | `lib/interop/app_registry.dart` + `test/app_registry_test.dart` | [interop.md](../conventions/interop.md) — 공용 등록 파일, 앱 안에서 고치지 않는다 |
| [`lib/app_identity.dart`](lib/app_identity.dart) | `lib/app_identity.dart` | [identity.md](../conventions/identity.md) |
| [`lib/about/about_dialog.dart`](lib/about/about_dialog.dart) | `lib/about/about_dialog.dart` | [about-dialog.md](../conventions/about-dialog.md) |
| [`lib/about/extra_licenses.dart`](lib/about/extra_licenses.dart) | `lib/about/extra_licenses.dart` | [licensing.md](../conventions/licensing.md) §2 |
| [`l10n/common_ko.arb`](l10n/common_ko.arb), [`common_en.arb`](l10n/common_en.arb) | `lib/l10n/app_ko.arb`, `app_en.arb`에 **키를 합침** | [localization.md](../conventions/localization.md) |
| [`tool/icon/generate_icons.py`](tool/icon/generate_icons.py), [`render_svg.swift`](tool/icon/render_svg.swift) | `tool/icon/` | [icons.md](../conventions/icons.md) |
| [`tool/icon/phosphor_icons.py`](tool/icon/phosphor_icons.py), [`phosphor.json`](tool/icon/phosphor.json) (Phosphor Duotone을 쓸 때) | `tool/icon/` | [icons.md](../conventions/icons.md) "Flutter에서 쓰는 법" |
| [`scripts/bump-version.sh`](scripts/bump-version.sh) | `scripts/bump-version.sh` | [versioning.md](../conventions/versioning.md) §5 |
| [`google_client_asset/`](google_client_asset/) (Google Drive로 동기화하는 앱만) | `tool/google_client_asset/` | 모든 빌드에 Google 로그인 값을 넣는 에셋 변환기. [GOOGLE_DRIVE_SYNC.md](../GOOGLE_DRIVE_SYNC.md) 5절 |
| [`tool/readme/`](tool/readme/) | `tool/readme/` | [readme-guide.md](../conventions/readme-guide.md) — README 템플릿(en/ko), `init_readme.py`, `check_readme.py`, `capture.sh`(창 캡처·녹화·GIF), `frame.py` |

## 적용 순서

1. **파일 복사**
   ```bash
   T=path/to/application-release-templates/common
   cp -R "$T/lib/." lib/            # 기존 앱이면 main.dart는 빼고 복사
   cp -R "$T/tool" "$T/scripts" .
   mkdir -p test && cp "$T"/test/*.dart test/ && sed -i '' 's/<package>/<앱 package 이름>/' test/*_test.dart
   ```
2. **`lib/app_identity.dart`의 자리 표시자 채우기**
   - `__APP_DISPLAY_NAME__`: `macos/Runner/Configs/AppInfo.xcconfig`의
     `PRODUCT_NAME`과 **정확히 같은 값**. 데스크톱 릴리스 워크플로가 둘을
     비교합니다.
   - `__REPOSITORY__`: GitHub 저장소 이름
3. **l10n 설정** — `l10n.yaml`:
   ```yaml
   arb-dir: lib/l10n
   template-arb-file: app_ko.arb
   output-class: AppLocalizations
   nullable-getter: false
   untranslated-messages-file: build/untranslated.json
   ```
   `common_*.arb`의 키를 앱의 ARB에 합칩니다. 앱에 ARB가 아직 없으면
   파일을 그대로 `lib/l10n/app_ko.arb`, `app_en.arb`로 복사합니다.
   `(앱별)` / `(per app)`로 시작하는 값은 앱 문구로 바꿉니다. ARB를 고친
   뒤에는 `flutter gen-l10n`을 실행해야 새 키가 코드에 보입니다.
4. **pubspec.yaml**
   ```bash
   flutter pub add package_info_plus url_launcher shared_preferences intl:any 'flutter_localizations:{"sdk":"flutter"}'
   flutter pub add 'window_manager:^0.5.1' 'screen_retriever:^0.2.0'   # 데스크톱 앱
   ```
   두 패키지의 버전 제약은 빼지 않습니다 — 아래 '창 패키지 버전 고정'.
   ```yaml
   flutter:
     generate: true
     assets:
       - assets/icon/app_icon.png
       - assets/licenses/
   ```
5. **아이콘** — 앱 소품 글리프(Icons8)를 `assets/icon/source_glyph.svg`에 두고
   (PNG면 투명 배경 1024px를 `source_glyph.png`로), `assets/icon/cat.json`에
   앱 ID를 적고, 고양이 이미지 경로를 넘겨 실행합니다. 소품이 큰 그림,
   고양이가 오른쪽 아래 배지입니다 ([icons.md](../conventions/icons.md)):
   ```bash
   pip3 install pillow
   python3 tool/icon/generate_icons.py <고양이 이미지 경로>
   ```
6. **라이선스 원문** — `assets/licenses/gowun-dodum.txt` 등을 넣고
   `main()`에서 `runApp` 전에 `registerExtraLicenses()`를 부릅니다.
7. **정보 창 연결** — 앱 바 오른쪽 끝에:
   ```dart
   IconButton(
     tooltip: l10n.aboutTooltip,
     icon: const Icon(Icons.info_outline_rounded),
     onPressed: () => showAppAboutDialog(context,
         tagline: l10n.aboutTagline, description: l10n.aboutDescription),
   ),
   ```
   `aboutTagline`, `aboutDescription`은 앱마다 다른 문구라서 앱 ARB에
   직접 추가합니다.
8. **README** — `python3 tool/readme/init_readme.py`로 `README.md`와
   `README.ko.md`를 만들고 `{{TODO}}`를 채웁니다. `flutter create`가 만든
   기본 README는 그냥 교체되고, 아직 없는 스크린샷·데모 GIF는 "준비 중"
   이미지로 채워져 첫 릴리스 검사를 통과합니다 (캡처로 바꿀 때까지 경고). 스크린샷과 데모 GIF 만드는
   순서는 [readme-guide.md](../conventions/readme-guide.md)의 "도구" 절에 있습니다.

## 창 패키지 버전 고정

`window_manager`는 `^0.5.1`, `screen_retriever`는 `^0.2.0`으로 둡니다 (2026-12-08 결정).

- `window_manager` 0.6.0은 `nativeapi` 기반으로 전면 재작성되어 `window_manager.dart`가 새 API를 내보냅니다.
  `windowManager` · `WindowListener` · `WindowOptions`가 없어 `lib/main.dart`와 `lib/window/`가 컴파일되지 않습니다.
- 0.6.0의 `package:window_manager/legacy.dart`는 옛 API를 남긴 다리지만 전부 `@Deprecated`이고 다음에 없어질 예정입니다.
  창 이동 · 크기 이벤트도 달라져, `lib/window/window_placement.dart`는 배율이 다른 Windows 듀얼 모니터에서 다시 확인해야 합니다.
- 0.7.x는 Flutter 3.50 이상이 필요합니다.
- `screen_retriever` 0.3.0도 같은 재작성이고, `window_manager` 0.5.2는 0.2.x를 요구합니다.

새 API로 옮길 때는 템플릿 코드, 테스트, 이 설치 명령을 함께 바꾸고 실제 Windows 듀얼 모니터에서 확인합니다.
앱에서 `flutter pub upgrade --major-versions`를 쓸 때는 이 두 패키지가 올라가지 않았는지 확인합니다.

## 업데이트 (데스크톱 앱)

앱 시작 후 하루 1회 서버에 새 버전을 묻고, 있으면 알려서 **동의를 받은 뒤** 내려받아 SHA-256 을 검증하고 설치합니다.
로직은 [`../updater/`](../updater/) 패키지(순수 Dart), 화면과 연결은 `lib/update/` 이고 문구는 ARB 의 `update*` 키입니다.

1. `pubspec.yaml` 에 패키지를 더합니다 (`flutter pub add shared_preferences package_info_plus url_launcher` 는 위에서 이미).
   ```yaml
   dependencies:
     app_updater:
       git:
         url: https://github.com/jejezz/application-release-templates
         path: updater
         ref: updater-v0.2.0   # 업데이트 코드가 들어 있는 태그. conventions-v1 은 그보다 앞선 커밋이라 쓰지 않는다
   ```
   `updater/` 를 바꿀 때마다 새 태그(`updater-v0.1.1` …)를 달고, 앱은 그 태그로 올립니다 (git 의존성은 `ref` 를 고정해야 빌드가 재현됩니다).
2. `lib/update/` 와 `app_identity.dart` 의 `updateServerUrl` · `updateAppId` 를 복사하고, `common_*.arb` 의 `update*` 키를 앱 ARB 에 합칩니다.
3. `main.dart` 처럼 연결합니다: `UpdateService.create()` → `startAutomaticCheck(navigatorKey)`,
   정보 창과 macOS 메뉴에 `onCheckForUpdates` (정보 창 · `AppMenuBar`).
4. 테스트 `test/update_test.dart` 의 `<package>` 를 바꿉니다 (가짜 업데이터라 네트워크 불필요).

- **서버 주소**는 `AppIdentity.updateServerUrl` 기본값이고 `--dart-define=UPDATE_SERVER=https://…/repos` 로 덮어씁니다. **빈 값이면 업데이트 확인을 끕니다** (iOS 와, 설치기를 넘기지 않은 Android 앱은 `create()` 가 null).
- **`app` 이름**은 `AppIdentity.repositoryUrl` 의 마지막 경로(저장소 이름)입니다 — 따로 적을 것이 없습니다.
- 릴리스에 `SHA256SUMS.txt` 가 없거나 파일 이름이 [packaging.md](../conventions/packaging.md) §1 을 따르지 않으면 서버가 자동 설치를 막고 "릴리스 페이지에서 받기" 로 안내합니다.
- **macOS 샌드박스:** 규약 앱은 `com.apple.security.app-sandbox = false` 입니다 (portside · dove-zip). `flutter create` 의 기본(샌드박스 켜짐, 네트워크 권한 없음)을 그대로 쓰면 업데이트 확인이 연결되지 않습니다 — 샌드박스를 켠 채로 둔다면 `com.apple.security.network.client` 가 필요하고, DMG 열기(`open`)는 따로 확인해야 합니다.
- "종료하고 설치" 는 먼저 앱의 `didRequestAppExit` 를 거칩니다 — 종료 직전에 할 정리(로그 flush · 저장 · 저장 안 한 편집 묻기)는 거기에 둡니다. `cancel` 을 돌려주면 끝내지 않습니다.
  - **Windows** 는 그 뒤 `exit(0)` 으로 바로 끝냅니다. `exitApplication` 은 엔진이 스스로 내려가는 동안 창이 멈춘 채 9–13초 남았기 때문입니다 (daylight-broom 측정). macOS · Linux 는 정식 종료(`exitApplication(cancelable)`)를 그대로 씁니다.
  - **트레이 상주 앱**은 `UpdateService.create(quitApp: ...)` 에 자기 종료 함수(트레이 아이콘 제거 → 백그라운드 일 정지 → `exit(0)`)를 넘깁니다. 트레이 메뉴의 "종료" 도 같은 함수를 씁니다 — `windowManager.destroy()` 도 같은 이유로 Windows 에서 느립니다.
  - 이미 쓰는 앱은 `lib/update/update_service.dart` 를 새 템플릿대로 맞춥니다.
- **프리릴리스 버전 함정 (첫 태그 `v0.1.0-rc.1`):** macOS 는 Info.plist 에 숫자만 허용해서 `0.1.0-rc.1+1` 이 `0.1.0.1` 로 들어가고, `PackageInfo.version` 도 그 값이라 `AppUpdater` 가 `ArgumentError: currentVersion: not a version` 을 던진다. `main()` 이 `UpdateService.create()` 를 `runApp` 앞에서 기다리면 **앱이 시작하지 못해 창이 검게 남는다.** 템플릿은 두 겹으로 막는다:
  - `create()` 는 **절대 던지지 않는다** — 버전을 읽을 수 없으면 null(업데이트 확인 끔). 그래서 `main.dart` 에 try/catch 를 따로 둘 필요가 없다.
  - 정확한 버전은 릴리스 워크플로가 태그에서 `--dart-define=APP_VERSION=<버전>` 으로 넣는다 (`desktop/scripts/package.sh`, `desktop/.github/workflows/release-ci.yml`). 없으면 `x.y.z.n` 을 `x.y.z-rc.n` 으로 본다 (규약의 프리릴리스는 rc 뿐). 로컬 `flutter run` 은 define 없이도 이 대체 규칙으로 돈다.
  - 이미 쓰는 앱은 `lib/update/update_service.dart` 와 `package.sh`·`release-ci.yml` 의 `flutter build … --dart-define=APP_VERSION=${{ env.VERSION }}` 를 새 템플릿대로 맞춘다. `updater/` 는 바뀌지 않았으므로 `updater-v0.1.0` 태그는 그대로다.
- 시작 시 확인은 첫 화면이 뜬 뒤 5초 뒤에 하고, 실패하면 아무것도 띄우지 않습니다. 수동 "업데이트 확인" 은 항상 결과를 알려 줍니다.
- **릴리스 노트:** 새 버전 알림은 노트 원문(마크다운, 설치 안내)을 그대로 보이지 않고 `ReleaseNotesSummary` 로 뽑은 변경 항목(최대 6개 + "외 N건")만 글머리표로 보입니다.
  [릴리스 노트 보기] 는 창을 닫지 않고 `releaseUrl`(없으면 `repositoryUrl/releases/tag/<tag>`)을 브라우저로 엽니다.
  이 기능은 `updater-v0.2.0` 부터 있습니다 — 이미 쓰는 앱은 `ref` 를 올리고 `lib/update/update_dialogs.dart` · `update_service.dart` 와 ARB 의 `updateMoreChanges` · `updateViewReleaseNotes` 를 새 템플릿대로 맞춥니다.

### Android (APK 로 배포하는 앱)

스토어에 올리지 않고 GitHub Release 에 `<이름>-<버전>-android-<arch>.apk` 를 붙이는 앱만 켭니다. `app_updater` 0.3.0 이상이 필요합니다.
데스크톱 앱은 아무것도 넘기지 않으면 지금까지와 같습니다.

1. [`android/android_update.dart`](android/android_update.dart) → `lib/update/`, [`android/AppUpdate.kt`](android/AppUpdate.kt) → `MainActivity.kt` 옆(`__APPLICATION_ID__` 를 바꿈), [`android/app_update_paths.xml`](android/app_update_paths.xml) → `android/app/src/main/res/xml/`. pubspec 에 `path_provider`.
2. `MainActivity`:
   ```kotlin
   override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
       super.configureFlutterEngine(flutterEngine)
       AppUpdate.register(applicationContext, flutterEngine.dartExecutor.binaryMessenger)
   }
   ```
3. `AndroidManifest.xml` 에 `<uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES"/>`, `<application>` 안에:
   ```xml
   <provider
       android:name=".AppUpdateFileProvider"
       android:authorities="${applicationId}.appupdate"
       android:exported="false"
       android:grantUriPermissions="true">
       <meta-data
           android:name="android.support.FILE_PROVIDER_PATHS"
           android:resource="@xml/app_update_paths"/>
   </provider>
   ```
4. `main.dart`:
   ```dart
   final updates = await UpdateService.create(
     installer: Platform.isAndroid ? androidUpdateInstaller() : null,
     tempRoot: Platform.isAndroid ? await androidUpdateDirectory() : null,
   );
   ```

**서명 키를 바꾸면 업데이트되지 않습니다** — Android 가 설치를 거부하고, 앱을 지우고 다시 깔면 데이터가 사라집니다.

## 검증

이 폴더의 파일은 `flutter create`로 만든 빈 앱(Flutter 3.47.1)에 위 순서대로
적용해서 확인했습니다 (2026-09-24).

- `flutter analyze`: 경고 없음
- 정보 창 위젯 테스트: ko/en 문자열, 저작권, 오픈소스 라이선스 화면 열기
- `generate_icons.py`: 5개 플랫폼 아이콘 생성
- `bump-version.sh`: patch, minor, major, build, 프리릴리스, 더러운 작업
  트리 거부, `Cargo.toml` 동시 갱신

업데이트(`lib/update/`)는 같은 방식으로 `flutter analyze` 경고 없음, 위젯 테스트 25개 통과(기존 7개 포함), `flutter build macos --debug` 성공을 확인했습니다 (2026-10-10).
실제 Windows · Linux 기기와 실제 서버에서의 내려받기 · 설치는 시범 앱에서 확인합니다.

테마·설정·메뉴 코드(`lib/theme/`, `lib/settings/`, `lib/about/app_menu_bar.dart`,
`lib/main.dart`)는 빈 앱에 적용해 `flutter analyze` 경고 없음, 테스트 7개
통과, `flutter build macos` 성공을 확인했습니다. 공통 패키지(`zoomon_ui`)가
생기면 이 파일들은 패키지로 옮깁니다 ([ui-ux.md](../conventions/ui-ux.md) §2).

모바일 상태 표시줄 아이콘 밝기(`app_theme.dart`의 `systemOverlayStyle`)는 빈 앱(Flutter 3.47.5,
`window_manager` 0.5.2)에 적용해 `flutter analyze` 경고 없음, `test/` 전체 62개 통과를 확인했습니다
(2026-12-08). 이미 쓰는 앱은 `lib/theme/app_theme.dart`의 `AppBarTheme`에 `systemOverlayStyle`을 더하고
`test/status_bar_test.dart`를 복사합니다.

창 패키지 버전 고정은 빈 앱(Flutter 3.47.5)에 위 순서대로 적용해 `window_manager` 0.5.2,
`screen_retriever` 0.2.2가 설치되고 `flutter analyze` 경고 없음, `test/` 전체 62개 통과를 확인했습니다 (2026-12-08).
`app_updater`는 아래 '업데이트' 절의 git 의존성(`updater-v0.2.0`) 그대로 넣었습니다.
