# 앱 간 연동 (Daylight 앱끼리)

앱들은 따로 설치되고 따로 릴리스된다. 그래도 한 앱이 다른 앱의 일을 빌려 쓰고 싶을 때
(예: Commander가 Dove Zip으로 압축, Daylight Terminal로 터미널 열기)가 있다. 통합이
아니라 **가장 가벼운 연동**만 규약으로 정한다: 공용 등록 파일 + 명령줄.

적용은 **선택**이다 — 연동이 필요한 앱만 둔다. 둘 중 하나라도 빠지면 연동은 조용히 꺼져야 한다.

## 1. 등록 파일

앱은 **실행할 때마다** 자기 이름·실행 파일 경로·할 수 있는 일을 등록 파일에 적는다.
다른 앱은 이 파일을 읽어 필요한 앱을 찾는다. 서버·포트·공유 코드는 쓰지 않는다.

| OS | 위치 |
|---|---|
| Windows | `%APPDATA%\Daylight\apps.json` |
| macOS | `~/Library/Application Support/Daylight/apps.json` |
| Linux | `$XDG_CONFIG_HOME/daylight/apps.json` (없으면 `~/.config/daylight/apps.json`) |

```json
{
  "version": 1,
  "apps": {
    "dove-zip": {
      "name": "Dove Zip",
      "exe": "C:\\...\\dove_zip.exe",
      "capabilities": ["compress", "extract"],
      "updatedAt": "2026-12-15T09:00:00.000"
    }
  }
}
```

- 키(`id`)는 저장소 이름에서 `-flutter`를 뺀 것이다: `dove-zip`, `daylight-terminal`.
- `exe`는 `Platform.resolvedExecutable`. 앱을 옮기거나 다시 설치해도 다음 실행 때 고쳐진다.
- 구현은 [`common/lib/interop/app_registry.dart`](../common/lib/interop/app_registry.dart)
  하나다. **앱마다 똑같이 복사하고 앱 안에서 고치지 않는다.** (C#/Avalonia 앱은 같은 파일 형식을 읽고 쓰는
  daylight-commander-avalonia의 `Services/Interop/AppRegistry.cs`를 참고 구현으로 쓴다.) 테스트는
  [`common/test/app_registry_test.dart`](../common/test/app_registry_test.dart).
- 쓰기는 새 파일을 만든 뒤 바꿔치기해서 읽는 앱이 깨진 파일을 보지 않게 한다. 쓰기 실패는
  앱 실행을 막지 않는다. 다른 앱의 항목은 건드리지 않는다.
- 읽는 쪽은 `exe`가 실제로 있는지 확인한다 — 지워진 앱이 남긴 항목은 없는 것으로 본다.

## 2. 호출하는 쪽의 규칙

1. **없으면 숨기고 내장 기능으로 돌아간다.** 대상 앱이 등록돼 있지 않거나 실행에 실패하면
   메뉴를 숨기거나 기존 동작(내장 기능)을 쓴다. 연동이 있다고 내장 기능을 지우지 않는다.
2. **능력(`capabilities`)을 확인한다.** `find(id, capability: ...)`로 물어서 하지 못하는 앱은 부르지 않는다.
3. **명령줄로만 부른다.** `Process.start`/`run`으로 실행 파일을 부르고 인자로 일을 넘긴다.
   결과가 필요 없으면 `ProcessStartMode.detached`, 끝난 뒤 화면을 새로 고쳐야 하면 끝나길 기다린다.
4. **프로세스 호출은 주입할 수 있게 둔다.** 테스트가 실제 앱을 띄우지 않고 인자만 확인하도록.

## 3. 받는 쪽의 규칙

- 등록한 능력은 **그 플랫폼에서 실제로 처리하는 것만** 적는다 (Dove Zip은 명령줄 처리가
  Windows 전용이라 Windows에서만 등록한다).
- 명령줄 인자는 다른 앱이 쓰는 **공개 계약**이다. 바꾸면 아래 표와 부르는 앱을 같이 고친다.
- 부르는 앱의 `CLAUDE.md`와 받는 앱의 `CLAUDE.md`에 서로를 한 줄씩 적는다.

## 4. 등록된 앱과 계약

| id | 능력 | 명령줄 | 플랫폼 | 부르는 곳 |
|---|---|---|---|---|
| `dove-zip` | `compress`, `extract` | `--compress-here <경로…>`, `--extract-here <경로…>` (탐색기 우클릭 메뉴와 같은 것) | Windows | daylight-commander-avalonia `Services/Interop/DoveZipBridge.cs` |
| `daylight-terminal` | `terminal` | `--cwd <폴더>` (또는 `--cwd=<폴더>`): 그 폴더에서 시작하는 로컬 셸 탭을 연다 | 데스크톱 전부 | daylight-commander-avalonia `Services/TerminalLauncher.cs` |

새 연동을 더하면 이 표에 한 줄을 추가한다.

## 5. 아직 하지 않은 것

- **싱글 인스턴스 전달** — 이미 떠 있는 창에 탭만 더하기. 지금은 호출마다 창이 하나 더 뜬다.
- **결과 돌려받기** — 지금은 종료 코드만 있다. 필요하면 `--result <파일>`에 JSON을 쓰는 방식을 먼저 검토한다
  (Flutter Windows 실행 파일은 GUI 서브시스템이라 stdout에 기대지 않는다).
- **`daylight://` 딥링크** — 사용자가 링크로 앱을 여는 용도.
