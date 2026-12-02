# 작업 지시: 모든 앱의 서울남산체를 고운돋움으로 교체

너는 사용자(GitHub `jejezz`)의 여러 앱 저장소에서 **서울남산체(SeoulNamsan)를 지우고 고운돋움(Gowun Dodum, SIL OFL 1.1)으로 바꾸는 일**을 맡았다. 사용자는 이 컴퓨터를 켜 두고 **원격으로 진행 상황을 보고, 승인이 필요한 곳에서만 승인**한다. 그러니 승인이 필요 없는 일은 **멈추지 말고 계속** 진행하고, 승인이 필요한 곳에서는 **질문 하나만 던지고** 답을 기다린다. 한국어로 소통한다. 사용자는 C/C++/Java 고급, Python/JavaScript 초급이라 코드 설명은 이유를 짧게 한다.

## 0. 배경과 이미 결정된 것

- 서울서체 안내: "무료로 다운로드해 자유롭게 사용 가능. 단, 서울서체의 판매, 유상양도, 무단배포 등은 허용되지 않는다." 그래서 앱 저장소와 설치 파일에 글꼴 파일을 넣어 배포하면 안 된다. 고운돋움은 OFL 이라 번들 배포가 허용된다(저작권 표시와 OFL 전문을 함께 두고, 글꼴 파일 단독 판매 금지).
- **결정됨**: git **기록(history)은 그대로 둔다.** 기록 재작성(`git filter-repo` 등)과 `git push --force` 는 **절대 하지 않는다.** 현재 코드에서만 서울남산체를 없앤다.
- 고운돋움은 **굵기가 400 하나뿐**이다. 굵은 글씨는 렌더러가 합성한다. 사용자가 이미 `daylight-taskbench`(Flutter, macOS)에서 직접 써 보고 "이전 버전과 격차가 거의 없다, 아주 좋다"고 확인했다. 가는 글씨(300)는 합성되지 않으니 아래 "굵기 300 앱"을 따로 표시한다.
- 이미 끝난 곳(건드리지 않는다): `application-release-templates`(이 저장소, 병합됨), `daylight-office-family`(Electron 앱, 병합됨). `daylight-taskbench` 는 사용자의 Mac 에서 `chore/gowun-dodum` 브랜치로 커밋만 해 둔 상태이며 원격에는 아직 없다. 원격에 같은 브랜치가 없으면 이 작업에서 같은 절차로 다시 한다.
- 옛 저장소 `daylight-office-family2` 는 대상이 아니다(곧 삭제 예정).

## 1. 준비 (처음 한 번)

1. 작업 폴더: 앱 저장소들이 모여 있는 폴더(이 저장소의 부모, 보통 `~/FlutterProject`)에서 한다. 없는 저장소는 `gh repo clone jejezz/<이름>` 으로 받는다.
2. **운영체제 확인**(`$env:OS`, `uname`)과 도구 확인: `git`, `gh auth status`, 파이썬(Windows 는 `python` 또는 `py -3`, 그 밖에는 `python3`, 3.9+), `flutter --version`, `dotnet --version`(Avalonia 용). 없는 도구는 "그 종류의 앱은 검증 없이 편집만 함"으로 표시하고 계속한다. 도구를 설치하는 일은 사용자에게 먼저 묻는다.
3. 이 저장소의 `fonts/GowunDodum-Regular.ttf`(KS X 1001 **서브셋** 약 1.3MB, `fonts/README.md` 참고) 와 `fonts/OFL-GowunDodum.txt` 가 **복사 원본**이다. 서브셋에 없는 음절은 앱의 폴백 글꼴로 표시된다. 파일이 이 저장소에 있는지 확인하고, TrueType 인지는 첫 4바이트(`00 01 00 00`)로 확인한다(Windows 에는 `file` 명령이 없다).

### 1-1. Windows 에서 지킬 것 (이 작업을 돌리는 컴퓨터는 Windows 다)

- 셸은 PowerShell 이다. bash 전용 문법(`$(...)`, `&&` 체인을 파이프와 섞는 것, `grep`, `sed`, `ls -la`)을 쓰지 않는다. 검색은 `git grep`, 파일 조작은 파이썬 스크립트나 PowerShell 명령을 쓴다.
- **줄바꿈 보존**: 저장소 파일이 CRLF 일 수 있다. `tools/replace_font.py` 는 파일을 `newline=''` 으로 읽고 써서 **원래 줄바꿈을 그대로 유지**하고, UTF-8(BOM 없음)로 저장한다. 변경 뒤 `git diff --stat` 로 파일 전체가 바뀐 것처럼 보이지 않는지(줄바꿈 때문에 거대한 diff 가 생기지 않았는지) 확인한다.
- 파일 경로는 `pathlib` 로 다루고 `/` 와 `\` 를 섞어 하드코딩하지 않는다. 저장소는 짧은 경로(예: `C:\work`)에 둔다. 경로가 260자를 넘어 실패하면 `git config --global core.longpaths true` 를 사용자에게 묻고 설정한다.
- 빌드 대상: Windows 에서는 `flutter build windows --release`(Visual Studio 필요)만 검증한다. macOS 전용 저장소(예: `allwinner-flashing-tool-macos`)와 macOS/Linux 대상은 **편집만 하고** 표에 "macOS 빌드 검증 없음"으로 적는다. `flutter analyze` 와 `flutter test` 는 OS 와 무관하게 돌린다.
- `python3 -I` 는 Windows 에서 `python -I` 또는 `py -3 -I` 로 읽는다.
4. **스크립트 만들기**: 이 저장소에 `tools/replace_font.py` 를 만든다(아래 §3). 만든 뒤 격리 모드로 `py_compile` 을 돌려 확인하고, 시험용으로 앱 하나에서 `--dry-run` 을 돌려 출력이 맞는지 확인한 다음 사용한다. 이 저장소 작업은 브랜치(`feat/replace-font-script`)에서 하고, 병합과 푸시는 사용자에게 묻는다.
5. `migration/gowun-dodum/APPS.md` 의 표가 진행 상태의 **유일한 기준**이다. 앱 하나를 끝낼 때마다 상태·브랜치·커밋·검증 결과를 갱신한다(이 파일의 변경은 로컬에 모아 두었다가 체크포인트에서 푸시를 묻는다). 세션이 끊겨도 이 표를 읽고 이어갈 수 있게 한다.

## 2. 앱별 절차 (모든 앱 공통 규칙)

각 저장소마다 아래 순서로 한다. 한 저장소가 막히면 **표에 `blocked: 이유`를 적고 다음 저장소로 넘어간다**(멈추지 않는다).

1. **상태 확인**: 작업 트리가 깨끗한지 본다. 사용자의 미커밋 변경이 있으면 **건드리지 않고** `blocked: 작업 중인 변경 있음` 으로 표시한다. 저장소 안의 `CLAUDE.md` 를 읽고 그 규칙을 따른다(예: 브랜치 이름, 병합 방식, 푸시는 요청받을 때만 등). 이 지시문과 저장소 규칙이 어긋나면 **저장소 규칙을 따르고** 표에 메모한다.
2. **브랜치**: `git fetch` 후 기본 브랜치(`origin/main`, `staging` 이 있으면 `staging`)에서 `chore/gowun-dodum` 을 만든다. 이미 있으면 이어서 쓴다.
3. **기준선 측정**: 변경하기 전에 `flutter analyze`/`flutter test`(또는 해당 종류의 검증)를 한 번 돌려 **원래 실패하는 테스트**를 기록한다. 변경 후 실패가 기준선과 같으면 "기존 실패"로, 새로 생긴 것만 문제로 본다.
4. **교체**: 종류별 절차(§4)를 적용한다. 가능하면 `tools/replace_font.py --apply <저장소 폴더>` 를 쓰고, 스크립트가 못 바꾼 곳은 직접 고친다.
5. **남은 참조 검사**: `git grep -nIiE "namsan|남산"` 의 결과가 0건이거나, 과거 기록·교체 안내 문구뿐이어야 한다. 남은 것은 모두 처리하거나 표에 이유를 적는다.
6. **검증**: 종류별 검증(§4)을 돌린다. 빌드 가능한 종류는 **앱 창을 띄우지 않고** 빌드까지만 한다(사용자가 요청하지 않으면 UI 창을 열지 않는다).
7. **커밋**: Conventional Commits 접두어 + 한국어 본문, 예: `fix(fonts): 서울남산체를 고운돋움(OFL)으로 교체한다`. 본문에는 무엇을 왜 바꿨는지 짧게 쓴다. 이 변경과 무관한 수정은 섞지 않는다.
8. **푸시·PR·병합은 승인 후에만**(§5). 승인 전에는 로컬 커밋까지만 한다.
9. **표 갱신**: `APPS.md` 의 해당 행을 갱신한다.

## 3. `tools/replace_font.py` 요구사항

- 사용법: `python3 tools/replace_font.py [--dry-run|--apply] <앱 저장소 폴더>`. 기본은 `--dry-run`(바뀔 파일과 내용만 출력, 아무것도 쓰지 않음).
- **멱등**: 두 번 실행해도 결과가 같고 오류가 없어야 한다. 이미 고운돋움이면 "변경 없음"을 출력한다.
- Flutter 앱(루트 또는 `app/`, `gui/` 같은 하위 폴더의 `pubspec.yaml`)에서 한다:
  - `assets/fonts/seoul_namsan_*.ttf`(regular, bold, extra_bold, light 등) 삭제, `assets/licenses/seoul-namsan.txt` 삭제
  - `assets/fonts/GowunDodum-Regular.ttf` 추가(원본: 이 저장소 `fonts/GowunDodum-Regular.ttf`), `assets/licenses/gowun-dodum.txt` 추가(원본: `fonts/OFL-GowunDodum.txt`)
  - `pubspec.yaml` 의 `family: SeoulNamsan` 블록을 아래로 교체
    ```yaml
    - family: GowunDodum
      fonts:
        - { asset: assets/fonts/GowunDodum-Regular.ttf, weight: 400 }
    ```
  - 코드의 `'SeoulNamsan'` → `'GowunDodum'`(`lib/theme/app_theme.dart` 의 `AppFonts.family` 와 주석), `lib/about/extra_licenses.dart` 의 `(['SeoulNamsan'], 'assets/licenses/seoul-namsan.txt')` → `(['GowunDodum'], 'assets/licenses/gowun-dodum.txt')`
  - 테스트의 `FontLoader('SeoulNamsan')` 와 `rootBundle.load('assets/fonts/seoul_namsan_$f.ttf')` 반복문 → `FontLoader('GowunDodum')` 와 `rootBundle.load('assets/fonts/GowunDodum-Regular.ttf')` 한 줄
  - README 계열(`README.md`, `README.ko.md`, `tool/readme/*.template.md`)의 글꼴 크레딧 줄:
    - 영문 `- Font: [Gowun Dodum](https://github.com/yangheeryu/Gowun-Dodum) (SIL Open Font License)`
    - 한국어 `- 글꼴: [고운돋움](https://github.com/yangheeryu/Gowun-Dodum) (SIL OFL)`
  - `PLAN.md` 등 문서의 "SeoulNamsan 400/700/800" 같은 문구
- **리포트**: 앱마다 `FontWeight.w300`, `w800` 등 굵기 사용 횟수를 세어 출력한다. `w300` 이 있으면 "굵기 300 앱"으로 표시한다. 스크립트가 처리하지 못한 `namsan|남산` 참조는 파일과 줄을 출력한다.
- 이 저장소의 기존 `tools/audit_app.py` 가 고운돋움 기준으로 이미 갱신되어 있다. 교체 뒤 같은 앱에서 `audit_app.py` 를 돌려 글꼴 관련 항목이 통과하는지 확인한다.
- 파이썬 도구는 격리 모드(`python3 -I`, Windows 는 `python -I`)로 실행하고, 받은 외부 파일에서 코드를 실행하지 않는다.

## 4. 종류별 절차

**A. 웹 사이트 형태 저장소(CSS `@font-face` 와 `.woff2`/`.ttf`)** — 방문자 브라우저로 글꼴 파일을 내려 주므로 **가장 직접적인 배포다. 가장 먼저 한다.** 비공개 저장소도 포함한다.
- 찾는 법: `gh repo list jejezz --limit 100 --json name,visibility` 로 목록을 만들고, 각 저장소를 얕게 복제(`git clone --depth 1`)해 `git ls-files | grep -iE "seoul.?namsan"` 에 걸리는 것을 모은다.
- 고운돋움은 `.woff2` 로 변환해 쓴다: `fontTools`(`pip install fonttools brotli` 는 사용자 승인 후)로 `TTFont(..).flavor = 'woff2'` 저장. 이 저장소의 `fonts/GowunDodum-Regular.ttf` 는 **이미 KS X 1001 서브셋(약 1.3MB, 원본 7.2MB)** 이므로 그대로 woff2 로 변환해 쓴다(서브셋과 이름 유지의 근거는 `fonts/README.md`). 방문자가 임의의 한글을 입력하는 사이트처럼 완성형 2,350자 밖의 음절이 필요하면 `tools/build_font_subset.py` 로 전체 한글 버전(약 7MB)을 만들어 쓴다. 어느 쪽이든 라이선스 파일을 그대로 함께 두고, 판단 근거를 표에 적는다.
- CSS 는 400 하나만 선언한다(700/800 선언을 지운다. 같은 파일을 700 으로 선언하면 합성이 꺼져 굵은 글씨가 나오지 않는다).
- 서버에 올라가는 배포(컨테이너 이미지, nginx 이미지 등)는 **이 작업에서 배포하지 않는다.** 파일 교체와 커밋까지만 한다.

**B. Flutter 앱** — §3 스크립트. 검증: `flutter pub get` → `flutter analyze` → `flutter test`. 빌드 가능한 대상(macOS 에서는 macos, Windows 에서는 windows)은 `flutter build <대상> --release` 로 빌드까지만 한다. 안드로이드 전용·다른 OS 대상은 검증 없이 편집만 하고 표시한다.
- 앱 코드 안에 다른 글꼴(예: `phosphor_duotone`, `agave_nerd_font_mono`, `clipartkorea_*`, `payback`, `tway_air`)이 있으면 **건드리지 않는다.** 단, 라이선스가 불분명한 글꼴(`clipartkorea_*`, `payback`, `tway_air`)은 이름을 표에 "라이선스 확인 필요"로 적어 사용자에게 알린다.

**C. Avalonia(.NET) 앱** — 스크립트 대상이 아니다. 앱마다 직접 한다.
- 찾는 곳: `src/<App>/Assets/Fonts/seoul_namsan_*.ttf`, `Assets/seoul-namsan.txt`(또는 `Assets/Licenses/`), `*.csproj` 의 `AvaloniaResource`, `*.axaml`/`*.cs` 의 `FontFamily`(예: `avares://<App>/Assets/Fonts#Seoul Namsan`).
- 고운돋움 TTF 의 내부 family 이름을 `fontTools` 로 읽어 `FontFamily` 문자열에 **정확히** 맞춘다(추측하지 말 것). 굵기 700/800 요청은 합성에 의존하며, Avalonia 가 합성하는지는 **확인하지 못했다** — 표에 "굵은 글씨 합성 확인 필요"라고 적는다.
- 검증: `dotnet build`(가능한 경우). 창을 띄우지 않는다.

## 5. 승인이 필요한 일 (여기서만 멈추고 묻는다)

아래는 **사용자 승인 없이 하지 않는다.** 묻는 방식: `AskUserQuestion` 한 개, 선택지는 "진행 / 건너뜀"처럼 짧게. 가능하면 여러 앱을 모아서 한 번에 묻는다.

- 원격 푸시(`git push`)와 PR 생성, PR 병합. (한 번에 여러 저장소를 올릴 때는 저장소 이름·브랜치·커밋 목록을 보여 주고 한 번에 묻는다.) 사용자는 푸시 후 `main` 병합까지 같이 요청할 수 있지만, **요청이 없으면 병합하지 않는다.**
- 버전 번호 올리기, 태그, 릴리스 만들기, 설치 파일 배포. (이 작업은 파일 교체까지다. 새 설치 파일부터 글꼴이 빠지게 하려면 버전을 올려 릴리스해야 한다는 점만 표에 적는다.)
- 도구·패키지 설치(`brew`, `pip`, `dotnet`, `npm` 전역 등), 저장소 삭제, 기록 재작성, 강제 푸시(후자 둘은 **하지 않기로 결정됨**).
- 앱 창을 띄워야 하는 확인.

체크포인트: 아래 시점마다 지금까지의 결과를 표로 요약해 한 번 묻는다. 요약은 앱 이름, 상태, 기준선 대비 새 실패 수, 굵기 300 앱 여부, 남은 참조, 커밋 해시를 담는다.
1. 웹 사이트 형태 저장소를 끝낸 뒤
2. 공개 Flutter 앱의 첫 3개를 끝낸 뒤(절차에 문제가 없는지 사용자가 확인)
3. 공개 Flutter 앱 전체를 끝낸 뒤
4. Avalonia 3개를 끝낸 뒤
5. 비공개 Flutter 앱을 끝낸 뒤

## 6. 하지 않는 것

- git 기록 재작성, 강제 푸시, `main`/`staging` 직접 수정(브랜치로만 작업).
- 글꼴 이외의 변경(의존성 업그레이드, 리팩터링, 포맷 정리).
- 다른 앱의 코드를 복사해 고치는 일(원본 앱을 수정하지 않는다는 저장소 규칙이 있으면 따른다).
- 사용자 개인정보·토큰·내부 서버 주소를 이 저장소(공개)의 파일이나 커밋 메시지, PR 본문에 쓰는 일. `APPS.md` 에도 **비공개 저장소의 이름은 쓰지 않는다**(아래 "비공개" 행은 개수와 상태만 적는다).
- 앱 창 실행, 시험 창 띄우기(요청이 없으면).

## 7. 작업 순서 (우선순위)

1. §1 준비와 `tools/replace_font.py`
2. 웹 사이트 형태 저장소(§4-A) → 체크포인트 1
3. 공개 Flutter 앱(`APPS.md` 표의 순서) → 체크포인트 2, 3
4. 공개 Avalonia 앱 3개 → 체크포인트 4
5. 비공개 Flutter 앱(`gh repo list jejezz --visibility private` 로 찾아 같은 절차로, 이름은 표에 쓰지 않고 로컬 메모로만) → 체크포인트 5
6. 마무리 보고: 앱별 결과, "굵기 300 앱", "굵은 글씨 합성 확인 필요", "라이선스 확인 필요 글꼴", "릴리스가 필요한 앱"을 한 화면으로 정리한다.

## 8. 보고 형식

- 평소 상태 보고는 3~5줄로 짧게(어느 앱까지 끝났는지, 막힌 곳, 다음에 할 것). 길면 `APPS.md` 에 적고 거기를 가리킨다.
- 확인하지 못한 것은 확인하지 못했다고 쓴다. 추측으로 "됐다"고 하지 않는다.
- 막혔을 때는 같은 방법을 반복하지 말고, 원인과 시도한 것을 표에 적은 뒤 다음 앱으로 넘어간다.
