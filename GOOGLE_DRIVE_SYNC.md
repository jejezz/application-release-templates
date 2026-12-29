# Google Drive를 동기화 저장소로 쓰기

Flutter 앱의 데이터를 사용자 본인의 Google Drive로 동기화할 때 필요한 설정과 운영 방법입니다.
Windows, macOS, Linux, Android, iOS를 모두 다룹니다. 서버는 필요 없습니다.

- 확인일: 2026-12-29. Google 콘솔의 화면 이름은 바뀔 수 있습니다.
- 실제 예시: [notes2hub-flutter](https://github.com/jejezz/notes2hub-flutter). 아래 링크는 이 문서를 쓸 때의 커밋을 가리킵니다.
- `MYAPP`, `MyApp`, `<owner>`는 자리표시입니다. **이 저장소는 공개이므로 실제 ID와 Secret을 적지 않습니다.**

> **아직 확인하지 않은 것**
> 1. PC에서 만든 파일이 폰에서도 보이는지. PC와 폰은 서로 다른 클라이언트를 쓰는데, `drive.file` 권한이
>    클라이언트 단위인지 프로젝트 단위인지 Google 문서에 없습니다. **앱을 배포하기 전에 가장 먼저 시험합니다**
>    ([10절](#10-배포-전-확인)).
> 2. CI의 Android 빌드. 워크플로는 작성했지만 실행한 적이 없습니다.
> 3. CI의 iOS 빌드에 Google 값을 넣는 방법. 템플릿을 바탕으로 쓴 것이고 실행한 적이 없습니다.
> 4. 에셋 변환기([5절](#5-id와-secret의-보관과-자동-주입))의 템플릿을 macOS, Linux, iOS에서 쓰는 것. Windows PC에서 만든 Windows 앱과 Android APK에 값이
>    들어가는 것까지 확인했습니다 (2026-12-29, Flutter 3.50.3).

| 하려는 일 | 볼 곳 |
|---|---|
| 새 앱에 처음 적용 | 1절부터 차례로, 마지막에 [12절](#12-새-앱-적용-체크리스트) |
| ID와 Secret을 모든 빌드에 자동으로 넣기 | [5절](#5-id와-secret의-보관과-자동-주입) |
| 새 PC에서 빌드 | [6절](#6-로컬-pc에서-빌드) |
| GitHub Actions로 빌드 | [7절](#7-github-actions에서-빌드) |
| Secret 교체 | [9절](#9-secret-교체) |
| 오류 해결 | [11절](#11-문제-해결) |

## 1. 구조

Google Cloud **프로젝트 하나**에 OAuth **클라이언트 두 개**를 만듭니다.

| 플랫폼 | 클라이언트 유형 | 로그인 방식 |
|---|---|---|
| Windows, macOS, Linux | **Desktop app** | 기본 브라우저에서 승인하면 `http://127.0.0.1:<임의 포트>`로 돌아옴 (PKCE) |
| Android, iOS | **TVs and Limited Input devices** | 앱에 뜬 코드를 Google 페이지에 입력 |

- Google은 `127.0.0.1`로 돌려받는 방식을 데스크톱 앱에 권장하고, Android와 iOS 클라이언트 유형에서는
  [지원 중단](https://developers.google.com/identity/protocols/oauth2/native-app)으로 표시합니다. 그래서 폰은 방식이 다릅니다.
- 코드 입력 방식은 원래 TV처럼 입력이 불편한 기기용입니다. `drive.file`을
  [지원하고](https://developers.google.com/identity/protocols/oauth2/limited-input-device), Android 서명 키(SHA-1)를 등록할
  필요가 없습니다.
- 갱신 토큰(refresh token)은 **발급받은 클라이언트로만** 쓸 수 있습니다. 한 기기는 늘 같은 클라이언트를 써야 합니다.

## 2. Google Cloud 설정 (앱마다 한 번)

앱 사용자는 이 과정이 필요 없습니다. 개발자가 한 번만 합니다.

### 2-1. 프로젝트와 API

1. [프로젝트를 만듭니다](https://console.cloud.google.com/projectcreate).
2. 그 프로젝트를 고른 상태로 [Google Drive API](https://console.cloud.google.com/apis/library/drive.googleapis.com)를 **사용**으로 바꿉니다.

### 2-2. 동의 화면

[Google Auth Platform](https://console.cloud.google.com/auth/overview)에서 **시작하기**를 누릅니다.

| 메뉴 | 항목 | 값 |
|---|---|---|
| 브랜딩 | 앱 이름, 지원 이메일, 연락처 | 앱의 표시 이름, 본인 주소 |
| 브랜딩 | 로고 | **비워 둡니다** (올리면 Google의 확인 절차가 필요해질 수 있습니다) |
| 브랜딩 | 홈페이지, 개인정보처리방침, 서비스 약관 | 누구나 열 수 있는 공개 페이지 세 개 |
| 브랜딩 | 승인된 도메인 | 위 페이지의 도메인 |
| 대상 | 사용자 유형 | **외부** |
| 데이터 액세스 | 범위 | `https://www.googleapis.com/auth/drive.file` **하나만** |

`drive.file`은 앱이 만들었거나 사용자가 앱으로 연 파일만 다루는
[민감하지 않은 범위](https://developers.google.com/workspace/drive/api/guides/api-specific-auth)입니다. `drive`나
`drive.readonly`를 더하면 Google의 심사 대상이 됩니다.

### 2-3. 프로덕션으로 게시

**대상 → 앱 게시**를 누릅니다. 브랜딩을 먼저 채워야 합니다.

"테스트" 상태로 두면 등록한 테스트 사용자만 로그인할 수 있고, 갱신 토큰이
[7일 뒤 만료](https://developers.google.com/identity/protocols/oauth2)되어 매주 다시 로그인해야 합니다. 테스트 상태에서 로그인한
기기는 게시한 뒤 다시 로그인합니다.

### 2-4. 클라이언트 두 개

[클라이언트](https://console.cloud.google.com/auth/clients) 메뉴에서 두 번 만듭니다.

| 유형 | 이름 예 | 쓰는 곳 |
|---|---|---|
| 데스크톱 앱 (Desktop app) | `MyApp` | Windows, macOS, Linux |
| TVs and Limited Input devices | `MyApp Device` | Android, iOS |

- 두 클라이언트는 **같은 프로젝트**에 만듭니다. 리디렉션 URI는 등록하지 않습니다.
- **Secret은 만들 때 한 번만 전체가 보입니다.** 바로 [4절](#4-id와-secret의-이름)의 파일에 옮깁니다.
- 6개월 동안 쓰지 않은 클라이언트는 [자동으로 삭제](https://support.google.com/cloud/answer/15549257)됩니다. 삭제된 뒤 30일 안에는
  복원할 수 있습니다.

## 3. 앱 구현

예시 코드: [google_auth.dart](https://github.com/jejezz/notes2hub-flutter/blob/1921beb/lib/drive/google_auth.dart) (로그인),
[drive_api.dart](https://github.com/jejezz/notes2hub-flutter/blob/1921beb/lib/drive/drive_api.dart) (Drive 호출),
[drive_sync_engine.dart](https://github.com/jejezz/notes2hub-flutter/blob/1921beb/lib/drive/drive_sync_engine.dart) (동기화).

### 3-1. 로그인

| | 데스크톱 | Android, iOS |
|---|---|---|
| 시작 | `127.0.0.1`의 임의 포트를 열고 브라우저로 승인 페이지를 띄움 | `https://oauth2.googleapis.com/device/code`에 POST, 받은 코드와 주소를 화면에 표시 |
| 꼭 넣을 것 | PKCE(`S256`), `state` 확인, `access_type=offline`, `prompt=consent` | 응답의 `interval`만큼 쉬며 토큰을 확인 |
| 처리할 응답 | `error=access_denied` | `authorization_pending`은 계속, `slow_down`은 간격을 5초 늘림, `access_denied`는 중단, 시간이 지나면 새 코드 |

- 토큰 요청에는 두 방식 모두 `client_secret`을 넣습니다.
- 폰은 브라우저에서 앱으로 돌아왔을 때 기다리지 말고 바로 한 번 확인합니다. 그 사이 네트워크가 끊겨도 로그인을 취소하지 않습니다.
- 갱신 토큰만 OS 보안 저장소에 두고, 액세스 토큰은 메모리에만 둡니다. 둘 다 로그에 남기지 않습니다.
- 로그아웃은 기기에서 토큰만 지웁니다. **Google의 토큰 폐기(revoke)를 부르지 않습니다.** 프로젝트 전체의 승인이 지워져 다른
  기기까지 로그아웃됩니다.
- 갱신할 때 `invalid_grant`가 오면 다시 로그인하도록 안내합니다. 6개월 동안 쓰지 않았거나, 한 계정이 같은 클라이언트에서 받은
  갱신 토큰이 100개를 넘어 오래된 것이 무효가 된 경우에도 생깁니다.
- 값이 비어 있는 빌드에서는 Drive 기능을 끕니다.

### 3-2. 플랫폼별 설정

| 플랫폼 | 할 일 |
|---|---|
| Windows | 추가 설정 없음 |
| macOS | `DebugProfile.entitlements`와 `Release.entitlements` **둘 다**에 `com.apple.security.network.client`와 `com.apple.security.network.server`를 `true`로 넣음. `server`가 없으면 로그인 결과를 받지 못함 |
| macOS | `flutter_secure_storage`의 `accountName`을 앱 고유 값(bundle id)으로 지정. 기본값은 모든 Flutter 앱이 같아 다른 앱의 토큰을 지울 수 있음. 키체인 공유 권한이 없으면 `usesDataProtectionKeychain: false` |
| Linux | `libsecret`과 gnome-keyring 같은 비밀 저장소가 필요 |
| Android | `main/AndroidManifest.xml`에 `INTERNET` 권한, `android:allowBackup="false"` |
| iOS | 로그인을 위한 추가 설정 없음 (URL scheme도 필요 없음) |

macOS 보안 저장소 예시: [token_store.dart](https://github.com/jejezz/notes2hub-flutter/blob/1921beb/lib/auth/token_store.dart).

### 3-3. 데이터를 잃지 않는 동기화 규칙

1. **원격에 파일이 없다는 이유로 로컬 파일을 지우지 않습니다.** 파일을 직접 조회해 휴지통에 있는지 확인한 뒤에만 지웁니다.
   앱 폴더가 새로 만들어졌으면 이전 기준 상태를 버리고 처음부터 비교합니다.
2. 파일마다 "마지막으로 맞춘 상태, 로컬, 원격" 셋을 비교합니다. 양쪽이 모두 바뀌었으면 하나를 **충돌 사본**으로 남깁니다.
3. 원격 데이터에 **형식 번호**와 마지막으로 쓴 **앱 버전**을 기록합니다. 형식 번호가 앱이 아는 것보다 크면 읽지도 쓰지도 않고
   업데이트를 요구합니다. 번호는 예전 앱이 데이터를 망가뜨릴 수 있는 변경에만 올립니다.
4. 모르는 항목을 만나면 버리지 않고 그대로 다시 씁니다.

## 4. ID와 Secret의 이름

값은 네 개이고 JSON 파일 하나에 모읍니다. `MYAPP`만 앱 이름으로 바꿉니다.

| 이름 | 값 | 쓰는 빌드 |
|---|---|---|
| `MYAPP_GOOGLE_CLIENT_ID` | Desktop app의 ID | Windows, macOS, Linux |
| `MYAPP_GOOGLE_CLIENT_SECRET` | Desktop app의 Secret | Windows, macOS, Linux |
| `MYAPP_GOOGLE_DEVICE_CLIENT_ID` | TVs and Limited Input devices의 ID | Android, iOS |
| `MYAPP_GOOGLE_DEVICE_CLIENT_SECRET` | TVs and Limited Input devices의 Secret | Android, iOS |

앱 저장소 최상위의 `dart_defines.local.json`에 넣습니다.

```json
{
  "MYAPP_GOOGLE_CLIENT_ID": "",
  "MYAPP_GOOGLE_CLIENT_SECRET": "",
  "MYAPP_GOOGLE_DEVICE_CLIENT_ID": "",
  "MYAPP_GOOGLE_DEVICE_CLIENT_SECRET": ""
}
```

`.gitignore`에 `/dart_defines.local.json`을 **먼저** 넣습니다. 이름만 적은 `dart_defines.local.example.json`은 커밋합니다.

배포한 앱에서는 이 Secret을 꺼낼 수 있어 완전한 비밀은 아닙니다. 그래도 저장소에는 커밋하지 않습니다.

## 5. ID와 Secret의 보관과 자동 주입

**목표: 어떤 PC, 플랫폼, 빌드 방법으로 만들어도 앱에 ID와 Secret이 들어갑니다.** 이를 위해 두 가지를 정합니다.

- **원본은 한 곳에 둡니다.** 비공개 저장소 [`jejezz/app-build-secrets`](https://github.com/jejezz/app-build-secrets)에 모든 앱의
  값을 모읍니다. 권한이 없는 사람에게는 이 링크가 404로 보입니다.
- **빌드 옵션에 기대지 않습니다.** `--dart-define-from-file`은 빠뜨려도 오류 없이 빌드되어 로그인이 없는 앱이 나옵니다. 대신
  Flutter의 [에셋 변환기](https://docs.flutter.dev/ui/assets/asset-transformation)가 값을 넣습니다. 터미널, IDE, Xcode, Gradle,
  Visual Studio, Daylight Taskbench, `package.sh`가 모두 에셋을 만들 때 변환기를 부릅니다.

변환기는 다음 순서로 값을 찾습니다.

| 순서 | 찾는 곳 | 쓰는 때 |
|---|---|---|
| 1 | 프로젝트의 `dart_defines.local.json` | 한 번이라도 값을 받은 PC |
| 2 | 환경 변수 `DART_DEFINES_LOCAL_JSON` (파일의 내용 전체) | GitHub Actions |
| 3 | 비공개 저장소. git으로 받아 1번 파일로 남김 | 새 PC의 첫 빌드 |

값을 구하지 못하면 **release와 profile 빌드는 멈춥니다.** debug 빌드와 `flutter test`는 값 없이 계속합니다. 값 없이 release를
만들려면 환경 변수 `GOOGLE_CLIENT_OPTIONAL=1`을 줍니다.

### 5-1. 비공개 저장소

폴더 이름은 앱의 GitHub 저장소 이름과 같아야 합니다.

```
jejezz/app-build-secrets        (Private)
├── daylight-tube-flutter/dart_defines.local.json
├── notes2hub-flutter/dart_defines.local.json
└── <새 앱 저장소 이름>/dart_defines.local.json
```

값은 [build_secrets.sh](https://github.com/jejezz/notes2hub-flutter/blob/1921beb/tool/build_secrets.sh)로 주고받습니다. 앱의 `tool/`에
그대로 복사하고, 값을 채운 PC에서 올립니다. [GitHub CLI](https://cli.github.com) 로그인(`gh auth login`)이 필요합니다.

```bash
bash tool/build_secrets.sh push
```

| 명령 | 하는 일 |
|---|---|
| `push` | 이 PC의 값을 올림. 대상이 비공개 저장소가 아니면 거부 |
| `pull` | 값을 받음. 이 PC의 값이 다르면 멈춤 |
| `pull --force` | 이 PC의 값을 저장소 값으로 덮어씀 |
| `pull --missing` | 파일이 없을 때만 받음 |
| `status` | 이 PC와 저장소의 값이 같은지 비교 |

다른 계정에서 쓸 때는 비공개 저장소를 앱 저장소와 **같은 소유자** 아래에 `app-build-secrets`라는 이름으로 만들고,
`build_secrets.sh`의 `STORE` 기본값을 고칩니다.

> 비공개 저장소의 값을 바꿔도 이미 파일이 있는 PC와 Actions 시크릿은 **저절로 바뀌지 않습니다** ([9절](#9-secret-교체)).

### 5-2. 앱에 변환기 넣기

1. [`common/google_client_asset/`](common/google_client_asset/) 폴더를 앱의 `tool/google_client_asset/`로 복사합니다. 고칠 곳은 없습니다.
2. 내용이 `{}`뿐인 `assets/config/google_clients.json`을 만들어 커밋합니다. **여기에 값을 적지 않습니다.** 변환기는 빌드
   결과물에만 값을 넣고 이 파일은 고치지 않습니다.
3. `pubspec.yaml`에 연결합니다.

   ```yaml
   dev_dependencies:
     google_client_asset:
       path: tool/google_client_asset

   flutter:
     assets:
       - path: assets/config/google_clients.json
         transformers:
           - package: google_client_asset
             args: ["--prefix=MYAPP_GOOGLE_"]
   ```

4. 앱을 켤 때, 로그인이나 동기화를 시작하기 전에 값을 읽습니다. 앱에서는 접두사가 빠진 이름을 씁니다.

   ```dart
   import 'dart:convert';

   import 'package:flutter/services.dart';

   class GoogleClient {
     const GoogleClient(this.id, this.secret);

     final String id;
     final String secret;

     static GoogleClient desktop = const GoogleClient('', '');
     static GoogleClient device = const GoogleClient('', '');

     /// main()에서 WidgetsFlutterBinding.ensureInitialized() 다음에 한 번 부른다.
     static Future<void> load() async {
       final json = jsonDecode(await rootBundle.loadString('assets/config/google_clients.json')) as Map<String, dynamic>;
       GoogleClient read(String prefix) => GoogleClient(
             json['${prefix}CLIENT_ID'] as String? ?? '',
             json['${prefix}CLIENT_SECRET'] as String? ?? '',
           );
       desktop = read('');
       device = read('DEVICE_');
     }

     bool get configured => id.isNotEmpty;
   }
   ```

이미 `String.fromEnvironment`와 `--dart-define-from-file`로 값을 넣던 앱은 위처럼 바꾸고, 빌드 스크립트와 CI에서 Google용
dart-define을 지웁니다. 다른 용도의 dart-define은 그대로 둡니다. daylight-tube-flutter가 이 방식을 먼저 쓰고 있습니다. 데스크톱 값의
이름이 `…_DESKTOP_CLIENT_ID`여서 변환기 사본이 이 템플릿과 조금 다릅니다.

### 5-3. 서명 키

Android 서명 키와 비밀번호도 커밋하지 않습니다. 위 스크립트와 변환기는 서명 키를 다루지 않으므로 따로 백업합니다.

## 6. 로컬 PC에서 빌드

### 6-1. 새 PC 준비 (PC마다 한 번)

앱 저장소를 clone하고 바로 빌드하면 됩니다. 첫 빌드가 `origin`과 같은 소유자, 같은 인증으로 비공개 저장소에서 값을 받습니다.
단, 그 계정이 비공개 저장소를 읽을 수 있고 git에 인증이 저장되어 있어야 합니다. 빌드 중에는 로그인을 묻지 않습니다. 값을 받지
못하면 [GitHub CLI](https://cli.github.com)로 로그인한 뒤 git에 연결합니다.

```bash
gh auth login
```

```bash
gh auth setup-git
```

앱 저장소가 공개이면 로그인하지 않고도 clone되므로 이 단계를 빠뜨리기 쉽습니다.

### 6-2. 빌드

평소 쓰던 방법으로 빌드합니다. Google 값을 위한 옵션은 없습니다.

| 플랫폼 | 빌드하는 PC | 명령 |
|---|---|---|
| Windows | Windows | `flutter build windows --release` |
| macOS | Mac | `flutter build macos --release` |
| Linux | Linux | `flutter build linux --release` |
| Android | **같은 서명 키가 있는 PC** | `flutter build apk --release` |
| iOS | Mac | `flutter build ipa --release` |

[package.sh](desktop/scripts/package.sh)로 릴리스하는 앱도 스크립트를 고치지 않습니다. 값을 구하지 못하면 빌드 단계에서 멈춥니다.

### 6-3. Android: 서명 키

Android는 설치된 앱과 **서명이 같은 APK만** 덮어 설치합니다. 다르면 앱을 지워야 하고, **동기화하지 않은 데이터가 사라집니다.**

- `android/key.properties`가 없으면 디버그 키로 서명되도록 설정한 앱이 많습니다. 디버그 키는 PC마다 다릅니다.
- 배포용 키 하나를 정해 모든 PC와 CI가 같이 쓰고, 안전한 곳에 백업합니다. 형식은
  [key.properties.example](mobile/android/key.properties.example)에 있습니다.
- 설치하기 전에 지금 깔린 앱을 만든 APK와 새 APK의 지문을 비교합니다. `apksigner`는 Android SDK의 `build-tools/<버전>/`에 있습니다.

  ```bash
  apksigner verify --print-certs app-release.apk
  ```

### 6-4. iOS: TestFlight

Xcode에서 팀과 서명을 설정한 뒤 `build ipa`로 만든 `build/ios/ipa/*.ipa`를 Transporter 앱으로 올립니다. 올릴 때마다
`pubspec.yaml`의 빌드 번호(`+N`)를 키웁니다. Apple Developer Program 가입이 필요합니다.

## 7. GitHub Actions에서 빌드

앱 저장소의 기본 토큰으로는 다른 비공개 저장소를 열 수 없습니다. 그래서 값 파일의 내용을 **시크릿 하나**에 넣고, 변환기가
환경 변수로 읽게 합니다. 모든 플랫폼이 같은 시크릿을 씁니다.

### 7-1. 시크릿 등록 (앱마다 한 번)

값 파일이 있는 PC의 앱 저장소 폴더에서 Git Bash나 터미널로 실행합니다. 값은 화면과 명령 기록에 남지 않습니다.

```bash
gh secret set DART_DEFINES_LOCAL_JSON < dart_defines.local.json
```

등록된 이름은 `gh secret list`로 확인합니다. 값은 다시 볼 수 없습니다.

| 플랫폼 | Google 값 외에 필요한 시크릿 |
|---|---|
| macOS | Developer ID 서명과 공증용 ([desktop/README.md](desktop/README.md)) |
| Android | `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD` |
| iOS | match와 App Store Connect용 ([mobile/README.md](mobile/README.md)) |

### 7-2. 데스크톱

[release-ci.yml](desktop/.github/workflows/release-ci.yml)의 `flutter build macos`, `windows`, `linux` 단계에 `env`를 붙입니다.
명령은 그대로 둡니다. 시크릿이 없으면 변환기가 빌드를 멈추므로 확인 단계를 따로 두지 않습니다.

```yaml
      - run: flutter build windows --release --dart-define=APP_VERSION=${{ env.VERSION }}
        env:
          DART_DEFINES_LOCAL_JSON: ${{ secrets.DART_DEFINES_LOCAL_JSON }}
```

배포하지 않는 확인용 빌드나, 시크릿을 받지 못하는 포크의 PR 빌드에는 `GOOGLE_CLIENT_OPTIONAL: "1"`을 더합니다. **릴리스 빌드에는
넣지 않습니다.**

### 7-3. Android

GitHub Release에서 APK를 바로 받아 설치하는 방식입니다. notes2hub의
[release.yml](https://github.com/jejezz/notes2hub-flutter/blob/1921beb/.github/workflows/release.yml)에 있는 `build-android` 잡을
옮기고, `release` 잡의 `needs`에 `build-android`를 더합니다. 예시는 Google 값을 `--dart-define`으로 넣으므로, 그 값을 확인하고 넘기는 부분을 지우고
APK 빌드 단계에 7-2의 `env`를 붙입니다. 이 잡은 다음을 합니다.

1. 서명 키가 없으면 멈춥니다. Google 값은 변환기가 확인합니다.
2. 시크릿의 키로 `android/key.properties`를 만듭니다. 앱의 `build.gradle.kts`가 이 파일을 읽어야 합니다
   ([예시](https://github.com/jejezz/notes2hub-flutter/blob/1921beb/android/app/build.gradle.kts)).
3. APK를 만듭니다. 예시는 `--target-platform android-arm64`로 64비트 ARM만 만듭니다.
4. 디버그 키로 서명됐으면 실패시키고, 인증서 지문을 실행 요약에 적습니다.
5. 키 파일을 지웁니다.

키 저장소를 시크릿으로 넣을 때는 base64로 바꿉니다. macOS에서는 `base64 -i release.jks`를 씁니다.

```bash
base64 -w0 release.jks | gh secret set ANDROID_KEYSTORE_BASE64
```

첫 APK를 폰에 설치하기 전에 [6-3](#6-3-android-서명-키)처럼 지문을 비교합니다. Google Play에 올리는 앱은
[release-android.yml](mobile/.github/workflows/release-android.yml)의 빌드 단계에 같은 `env`를 붙입니다.

### 7-4. iOS

[release-ios.yml](mobile/.github/workflows/release-ios.yml)은 `flutter build ios --no-codesign`으로 먼저 빌드하고 fastlane이 서명해
TestFlight에 올립니다. fastlane의 Xcode 빌드도 에셋을 다시 만들 수 있으므로 "Build Flutter iOS artifacts" 단계와 fastlane을 실행하는
단계 **둘 다**에 7-2의 `env`를 붙입니다. **아직 실행해 보지 않은 방법입니다.** 첫 TestFlight 빌드에서 Google 로그인이 보이는지
확인합니다.

### 7-5. 게시 없이 시험하기

[release-ci.yml](desktop/.github/workflows/release-ci.yml)을 쓰는 앱은 수동 실행에서 `publish`를 끄면 빌드만 합니다. 모바일
템플릿의 워크플로는 수동으로 실행해도 **스토어에 올라가므로** 주의합니다.

## 8. 값이 들어가는 길

```mermaid
flowchart LR
  G[Google Cloud<br/>클라이언트 두 개] --> P[처음 값을 넣은 PC<br/>dart_defines.local.json]
  P -- build_secrets.sh push --> S[(jejezz/app-build-secrets<br/>비공개)]
  P -- gh secret set --> A[앱 저장소<br/>Actions 시크릿]
  P --> T[에셋 변환기]
  S -- 첫 빌드 때 git으로 받음 --> T
  A -- 환경 변수 --> T
  T --> B[모든 플랫폼의 앱]
```

## 9. Secret 교체

클라이언트 하나에 Secret을 [두 개까지](https://support.google.com/cloud/answer/15549257) 둘 수 있어 끊김 없이 바꿀 수 있습니다.

1. 클라이언트 화면에서 **Add Secret**으로 새 Secret을 만들고 바로 복사합니다.
2. 한 PC의 `dart_defines.local.json`을 고치고 `bash tool/build_secrets.sh push`를 실행합니다.
3. 같은 PC에서 Actions 시크릿도 다시 등록합니다 (7-1).
4. 이미 값 파일이 있는 다른 PC에서 `bash tool/build_secrets.sh pull --force`를 실행합니다.
5. 새 빌드를 배포하고 **모든 기기를 업데이트합니다.**
6. 예전 Secret을 **Disable** 하고, 문제가 없으면 삭제합니다.

> 예전 Secret을 끄면 업데이트하지 않은 앱은 토큰을 갱신하지 못해 동기화가 멈춥니다. Disable은 되돌릴 수 있지만 삭제는 되돌릴 수 없습니다.

클라이언트 자체를 새로 만들면 ID가 바뀌므로 모든 기기에서 다시 로그인해야 합니다.

## 10. 배포 전 확인

1. PC에서 로그인하고 데이터를 동기화합니다. Drive에 앱 폴더가 생겼는지 봅니다.
2. **폰에서 같은 계정으로 로그인해 PC에서 만든 데이터가 보이는지 확인합니다.**
3. 폰에서 만든 데이터가 PC에 보이는지도 확인합니다. Drive에 앱 폴더가 두 개 생기지 않았는지 봅니다.
4. 앱을 껐다 켜고, 한 시간 넘게 지난 뒤에도 동기화되는지 확인합니다 (액세스 토큰 갱신).

2번이나 3번이 되지 않으면 **모든 플랫폼이 기기용(TVs and Limited Input devices) 클라이언트 하나를 쓰도록** 바꿉니다. 데스크톱도
코드 입력으로 로그인하게 됩니다. 이미 로그인한 데스크톱은 다시 로그인해야 하고, 데스크톱용 클라이언트로 만든 파일은 새 로그인에서
보이지 않을 수 있으므로 **배포하기 전에** 결정합니다. 이때 변환기의 `_required`에는 `DEVICE_` 두 개만 남깁니다.

## 11. 문제 해결

| 증상 | 원인과 해결 |
|---|---|
| 앱에 Google Drive가 보이지 않음 | 값 없이 만든 debug 빌드이거나 `GOOGLE_CLIENT_OPTIONAL=1`로 빌드함. 5절 |
| 빌드가 `Google sign-in values are missing`으로 멈춤 | 이어서 나오는 이유를 봄. 로컬은 6-1, CI는 7-1 |
| Secret을 바꿨는데 예전 값으로 빌드됨 | 그 PC에 예전 파일이 남음. `pull --force` (9절) |
| `client_secret is missing` | Secret을 넣지 않음 |
| 폰에서 `invalid_client` | 클라이언트 유형이 TVs and Limited Input devices가 아니거나 Secret이 틀림 |
| `redirect_uri_mismatch` | 데스크톱 클라이언트의 유형이 Desktop app이 아님 |
| `access_denied` 또는 테스트 중이라는 안내 | 앱을 게시하지 않았거나 사용자가 거부함 (2-3) |
| 7일마다 로그인이 풀림 | 게시하지 않음. 게시한 뒤 다시 로그인 (2-3) |
| `invalid_grant` | 갱신 토큰이 만료되었거나 폐기됨. 다시 로그인 |
| `accessNotConfigured` | Drive API를 켜지 않음 (2-1) |
| macOS에서 승인했는데 앱이 이어지지 않음 | `network.server` 권한 없음 (3-2) |
| `build_secrets.sh`가 저장소를 열 수 없다고 함 | `gh auth login`을 하지 않았거나 그 저장소의 권한이 없음 |
| `pull`이 값이 다르다며 멈춤 | 이 PC의 값이 맞으면 `push`, 저장소 값이 맞으면 `pull --force` |
| APK가 덮어 설치되지 않음 | 서명이 다름. **앱을 지우기 전에 동기화** (6-3) |

## 12. 새 앱 적용 체크리스트

- [ ] 프로젝트를 만들고 Drive API를 켬
- [ ] 브랜딩을 채우고, 범위는 `drive.file` 하나만 넣고, 프로덕션으로 게시
- [ ] 같은 프로젝트에 Desktop app과 TVs and Limited Input devices 클라이언트를 만듦
- [ ] `.gitignore`에 `/dart_defines.local.json`을 넣고 견본 파일을 커밋
- [ ] `tool/build_secrets.sh`를 복사하고 `jejezz/app-build-secrets`에 `push`
- [ ] 에셋 변환기를 넣고 `pubspec.yaml`에 연결 (5-2)
- [ ] `dart_defines.local.json`을 다른 곳으로 옮기고 release로 빌드해, 값을 스스로 받는지 확인
- [ ] 플랫폼별 설정 (3-2)
- [ ] 동기화 규칙 (3-3)
- [ ] Actions 시크릿 `DART_DEFINES_LOCAL_JSON`을 등록하고 빌드 단계에 연결 (7절)
- [ ] Android 배포용 서명 키를 정하고 백업
- [ ] PC와 폰 사이에서 데이터가 서로 보이는지 확인 (10절)

## 참고한 Google 문서

- [OAuth 2.0 개요와 토큰 만료](https://developers.google.com/identity/protocols/oauth2)
- [데스크톱 앱 로그인](https://developers.google.com/identity/protocols/oauth2/native-app)
- [코드 입력 로그인](https://developers.google.com/identity/protocols/oauth2/limited-input-device)
- [Drive API 범위](https://developers.google.com/workspace/drive/api/guides/api-specific-auth)
- [대상과 게시 상태](https://support.google.com/cloud/answer/15549945)
- [클라이언트와 Secret 관리](https://support.google.com/cloud/answer/15549257)
