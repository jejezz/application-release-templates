# 서울남산체 → 고운돋움 일괄 교체 (다른 컴퓨터에서 이어서 실행)

여러 앱 저장소의 글꼴을 서울남산체에서 고운돋움(SIL OFL)으로 바꾸는 작업을 **이 저장소를 받은 다른 컴퓨터에서 Claude Code 로 쉬지 않고 진행**하기 위한 자료입니다.

- `PROMPT.md` — Claude Code 에 그대로 붙여 넣는 작업 지시문(규칙, 앱별 절차, 멈추는 조건)
- `APPS.md` — 대상 앱 목록과 진행 상태 표(작업 중에 Claude 가 갱신)

## 시작 방법

**Windows (PowerShell)** — 경로가 길면 Flutter/Windows 빌드가 실패하므로 짧은 폴더(예: `C:\work`)를 권장합니다.

```powershell
mkdir C:\work -Force; cd C:\work               # 앱 저장소들을 모아 둘 폴더(이미 있으면 그곳으로)
gh repo clone jejezz/application-release-templates   # 이미 있으면: cd 로 들어가 git pull
cd application-release-templates
claude
```

**macOS / Linux**

```bash
cd ~/FlutterProject
gh repo clone jejezz/application-release-templates   # 이미 있으면: cd 로 들어가 git pull
cd application-release-templates
claude
```

Claude Code 가 뜨면 아래 한 줄을 입력합니다. (지시문을 명령줄 인자로 넘기는 방식은 PowerShell 에서 따옴표와 줄바꿈이 깨질 수 있어 쓰지 않습니다.)

```text
migration/gowun-dodum/PROMPT.md 를 끝까지 읽고 그대로 따라 작업해 줘. 진행 상황은 migration/gowun-dodum/APPS.md 에 기록해 줘.
```

원격으로 보려면 그 세션에서 Remote Control(원격 제어)을 켜 두면 됩니다. 푸시·병합처럼 승인이 필요한 곳에서 세션이 멈추고 질문하므로, 원격 화면에서 승인하거나 답하면 계속 진행합니다.

## 왜 하는가

서울서체는 "무료로 다운로드해 자유롭게 사용"은 되지만 "판매, 유상양도, 무단배포"는 허용되지 않습니다. 글꼴 파일을 저장소나 설치 파일에 넣어 배포하는 것은 서울시의 허락 없이는 할 수 없으므로, 번들이 허용되는 고운돋움(SIL OFL 1.1)으로 바꿉니다. 이미 배포된 설치 파일과 git 기록에 남은 옛 파일은 이 작업의 범위가 아닙니다(기록은 그대로 두기로 결정함).
