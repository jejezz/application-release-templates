# Avalonia 데스크톱 앱

- [`Platform/TitleBarStyle.cs`](Platform/TitleBarStyle.cs), [`tests/`](tests/) — 제목 표시줄을
  앱 바와 같은 색으로 잇는 코드. 적용 순서는 [title-bar.md](../conventions/title-bar.md)
- [`scripts/package.sh`](scripts/package.sh) — 아래의 로컬 패키징

# 릴리스 (로컬 패키징)

Avalonia(.NET NativeAOT) 앱의 설치 파일을 각 OS에서 만들어 GitHub Release에
올리는 스크립트입니다. Flutter용 [`../desktop/scripts/package.sh`](../desktop/scripts/package.sh)와
같은 규칙(초안 릴리스, OS마다 업로드, `SHA256SUMS.txt` 합치기, 태그 검사)을
따릅니다 ([workflow.md](../conventions/workflow.md)).

daylight-commander-avalonia, daylight-compare-avalonia, jacksbean-avalonia의
CI 워크플로(`release.yml`)를 로컬로 옮기면서 만들었습니다 (2026-12-08).

비공개 저장소의 Avalonia 앱에 씁니다. 공개 저장소는 `publish` 입력으로 게시하는
CI 워크플로가 기본입니다
([workflow.md](../conventions/workflow.md)) — 위 세 앱은 공개 저장소라서
2026-12-09에 CI로 되돌렸습니다.

## 쓰는 법

태그를 `main`에 푸시한 뒤, 앱이 지원하는 OS마다 태그와 같은 커밋에서
실행합니다 (Windows는 Git Bash). NativeAOT는 다른 OS용으로 빌드할 수 없습니다.

```bash
scripts/package.sh --check            # 이 컴퓨터에 빠진 준비물
scripts/package.sh                    # dist/에 만들기만 (빌드 확인)
scripts/package.sh --upload v1.6.1    # 만들고 초안 릴리스에 올리기
gh release edit v1.6.1 --draft=false  # 모든 OS를 올린 뒤 게시
```

## 앱에 필요한 것

`package.sh`는 앱에 이미 있는 다음 파일을 씁니다.

| 파일 | 하는 일 |
|---|---|
| `Directory.Build.props` | `AppVersion`, `AppBuild`, `AppId`, `AppDisplayName`, `AppFileName`, `AppCopyrightHolder`, `AppFirstReleaseYear` |
| `scripts/publish-aot.ps1` / `scripts/publish-aot.sh` | NativeAOT 게시 → `publish/aot/` |
| `scripts/package-macos.sh` | `.app`과 DMG (`SIGN_IDENTITY`로 서명) |
| `scripts/package-linux.sh` | tarball (아이콘, `.desktop`, `install.sh`) |
| `installer/windows/app.iss` | Inno Setup (`SourceDir`가 `publish\aot`) |
| `tests/*.Tests` | 단위 시험. Windows에서는 실패하면 멈추고, 다른 OS에서는 경고만 |

앱마다 다른 것은 스크립트 위쪽 "this app" 블록에만 적습니다 (지원 OS,
macOS 아키텍처, 추가 준비물, 빌드 전에 설정할 MSBuild 속성 환경 변수).

## 컴퓨터마다 한 번 필요한 준비

| OS | 준비 |
|---|---|
| 공통 | .NET SDK 10, `gh auth login` |
| macOS | Xcode 명령줄 도구, `brew install create-dmg`, 키체인에 "Developer ID Application" 인증서, `xcrun notarytool store-credentials daylight-notary --apple-id <Apple ID> --team-id <Team ID>` |
| Windows | Git for Windows, Visual Studio(C++를 사용한 데스크톱 개발 — NativeAOT 링크), Inno Setup 6 |
| Linux | `clang zlib1g-dev` |

## 검증 상태

Windows에서 세 앱의 빌드 확인(업로드 없이)만 했습니다. macOS·Linux 빌드와
업로드는 처음 쓰는 앱에서 프리릴리스 태그로 확인하고 여기에 적습니다.
