# 제목 표시줄과 앱 바 (데스크톱)

OS가 그리는 제목 표시줄과 그 아래 앱 바를 **한 색으로 이어** 한 덩어리로 보이게 하는
규칙입니다. Flutter와 Avalonia 앱에 똑같이 적용합니다. daylight-darkroom-avalonia에서
정한 모습(2026-12-26)을 공통 규약으로 옮겼습니다.

```
┌──────────────────────────────────────────────┐
│                                    ─  □  ✕   │ ← OS가 그린다. 색만 앱 바와 같게, 제목·아이콘은 숨김
│ [아이콘 32] 앱 이름  ● 파일 이름      설정 | 정보 │ ← 앱 바 44
├──────────────────────────────────────────────┤ ← 구분선은 앱 바 아래에만
```

## 원칙

1. **제목 표시줄은 OS가 그립니다.** 창 단추, 끌기, 두 번 눌러 최대화, 스냅 배치는 OS
   것을 그대로 씁니다. 창 틀을 없애고 직접 그리지 않습니다.
2. **바꾸는 것은 색과 제목 표시 여부뿐입니다.**
3. **OS가 공개한 방법으로 바꿀 수 없으면 하지 않습니다.** 흉내 내지 않습니다.

## OS별 대응

| | Windows 11 | Windows 10 | macOS | Linux |
|---|---|---|---|---|
| 면의 색 | ✓ `DWMWA_CAPTION_COLOR` | ✗ OS 색 그대로 | ✓ 투명 제목 표시줄 + 창 배경색 | ✗ |
| 글자·창 단추 색 | ✓ `DWMWA_TEXT_COLOR` | ✗ | 밝기(라이트·다크)만 | ✗ |
| 창 테두리 색 | ✓ `DWMWA_BORDER_COLOR` | ✗ | ✗ OS가 그림 | ✗ |
| 제목 숨김 | ✓ `SetWindowThemeAttribute` | ✓ | ✓ `titleVisibility` | ✗ 제목을 둔다 |
| 앱 바에 파일 이름 | ✓ | ✓ | ✓ | ✗ 제목 표시줄에 있다 |
| 검증 | 실제 앱에서 확인 | 미확인 | **미확인** (아래) | 해당 없음 |

Windows의 "확인"은 daylight-darkroom-avalonia 기준입니다. 이 저장소의 템플릿은 그 코드를
일반화한 것으로, 2026-12-27에 빌드(Avalonia 12.1.5, Flutter 3.50.3 Windows)와 색 계산
시험까지만 했습니다. 테두리 색은 video-insight-avalonia의 실제 창에서 쟀습니다(2026-12-30,
활성 창). 비활성 창, 대화상자, "고대비" 색 구성의 테두리는 재지 않았습니다.

### macOS: 적용한다

- `NSWindow`의 `titlebarAppearsTransparent = true`와 `backgroundColor`를 씁니다. 둘 다
  공개 API이고, 신호등 단추와 끌기는 OS 것 그대로입니다. Avalonia의 macOS 네이티브
  코드에도 같은 방법이 들어 있습니다(`WindowImpl::SetTitleBarColor`, 12.1.5).
- `fullSizeContentView`(Flutter의 `TitleBarStyle.hidden`, Avalonia의
  `ExtendClientAreaToDecorationsHint`)는 쓰지 않습니다. 내용이 신호등 단추 밑으로 들어가
  앱 바 배치와 끌기를 직접 처리해야 합니다.
- 글자·단추 색은 정할 수 없고 창의 밝기를 따릅니다. Flutter는
  `windowManager.setBrightness`([theming.md](theming.md) §4)를 함께 부르고, Avalonia는
  `RequestedThemeVariant`가 창에 전해집니다.
- 전체 화면에서는 제목 표시줄이 내용 위로 내려오므로 투명을 끄고 제목을 보입니다.
- **2026-12-27 현재 Mac에서 돌려 보지 않았습니다.** 처음 적용하는 앱에서 아래 "확인"을
  하고 이 표를 고칩니다.

### Linux: 하지 않는다

- 제목 표시줄을 창 관리자(KWin, Mutter 등)가 그리고, 앱이 색을 정하는 공통 방법이 없습니다.
- 예외로 Flutter의 기본 러너는 GNOME에서 `GtkHeaderBar`를 앱 쪽에서 그려 GTK CSS로 색을
  바꿀 수 있습니다. 그러나 GNOME이 아닌 X11 환경에는 통하지 않고 배포판 테마와도 부딪칩니다.
  데스크톱마다 다르게 보이는 것보다 어디서나 OS 기본인 편이 나아 쓰지 않습니다.
- 그래서 Linux에서는 제목을 숨기지 않고, 파일 이름을 앱 바에 또 보이지 않습니다.

## 규칙

### 1. 색

- 제목 표시줄의 면은 **바로 아래에 닿는 면**과 같은 색입니다. 창마다 다를 수 있습니다.

  | 창 | Avalonia 리소스 | Flutter |
  |---|---|---|
  | 앱 바가 있는 주 창 | `AppSurface` | 앱 바 배경 (공용 테마는 `scaffoldBackgroundColor`) |
  | 설정·라이선스 같은 독립 창 | `AppBg` | — |
  | 대화상자 창 | `AppSurfaceHi` | — |

  표는 기본값입니다. 앱의 실제 면이 다르면 실제 면을 따릅니다.
- 글자색은 활성일 때 본문색(`AppTextHi` / `onSurface`), 비활성일 때 보조색
  (`AppTextMid` / `onSurfaceVariant`)입니다. Windows에서는 창 단추의 그림도 이 색입니다.
- 창 테두리(Windows 11)는 **강한 구분선 색**(`AppStrokeStrong` / `AppColors.strokeStrong`·
  `strokeStrongLight`, 테마에서는 `colorScheme.outline`)을 제목 표시줄 면의 색 위에 **섞은
  불투명한 색**입니다. 다크는 면 `#151D27` 위에 흰색 20% → `#444A52`, 라이트는 면 `#FFFFFF`
  위에 검은색 14% → `#DBDBDB`입니다(2026-12-30 확정).
  - 면과 같은 색으로 두지 않습니다. 어두운 창끼리 겹치면 1px 경계가 사라집니다.
  - 반투명한 색을 그대로 넘기지 않습니다. DWM은 투명도를 버리므로 반투명한 흰색이 순백이
    되어 창 둘레에 밝은 띠로 보입니다.
  - OS 기본값(`DWMWA_COLOR_DEFAULT`)으로도 두지 않습니다. 강조색 테두리가 나올 수 있습니다.
  - 앱의 강한 구분선이 위 값(흰색 20%, 검은색 14%)보다 진하거나 `outline`에 다른 색을 넣은
    앱은 테두리에만 위 값을 씁니다(Avalonia `line:`, Flutter `stroke:`).
  - 앱 안의 "고대비" 색 구성은 예외입니다. 그 구성의 구분선 색(다크는 순백, 라이트는 순흑)을
    테두리에도 그대로 씁니다. 경계가 가장 뚜렷해야 하는 구성입니다.
  - 구분선 색을 찾지 못하면 면의 색으로 둡니다.
- **면의 색은 창이 활성이든 아니든 같습니다.** 활성 여부는 글자색과 OS의 그림자가 알려
  줍니다. 전에 쓰던 포커스 물들임(`FocusTint`)은 없앱니다.
- Windows 고대비 테마가 켜져 있으면 칠하지 않습니다(`DWMWA_COLOR_DEFAULT`로 되돌림).
  사용자가 고른 접근성 색입니다. 앱 안의 "고대비" 색 구성은 여느 색 구성처럼 따릅니다.

### 2. 제목과 아이콘

- 앱 바에 같은 이름이 있는 창만 제목 표시줄의 제목·아이콘을 숨깁니다. **앱 바가 없는 창
  (설정, 라이선스, 대화상자, 작은 작업 창)은 제목을 둡니다.**
- 숨겨도 **창의 제목은 늘 채워 둡니다**. 작업 표시줄, Alt+Tab, Mission Control, 화면
  낭독기가 읽습니다. 형식은 `● 파일 이름 - 앱 이름`이고, 파일이 없으면 앱 이름만입니다.

### 3. 앱 바

- 높이 44, 왼쪽부터 앱 아이콘 32px, 앱 이름, 파일 이름. 오른쪽 끝은 `설정 | 정보`.
  아이콘은 앱 아이콘 PNG를 줄여 쓰고 화면 낭독기에는 숨깁니다.
- 파일 이름은 문서를 여는 앱에서만, 제목을 숨기는 OS에서만 보입니다. 저장하지 않은
  변경이 있으면 앞에 `●`를 붙이고, 길면 `…`로 자르며, 전체 경로는 툴팁으로 보입니다.
- 좁아서 파일 이름 자리가 약 120px보다 작아지면 **앱 이름을 접습니다**. 앱은 아이콘이
  알려 줍니다.
- 구분선 1px은 앱 바 **아래**에만 둡니다. 제목 표시줄과 앱 바 사이에는 두지 않습니다.
- 하위 화면(뷰어 등)의 앱 바는 자기 제목을 그대로 씁니다.

### 4. 다시 칠하는 때

창을 만들 때, 창이 열린 뒤, 활성 상태가 바뀔 때, 라이트·다크나 색 구성이 바뀔 때, OS
고대비 설정이 바뀔 때, macOS 전체 화면을 드나들 때입니다. 아래 파일이 모두 처리합니다.

### 5. 적용하지 않는 창

OS 제목 표시줄이 없는 창(도킹 바, 스낵바, 틀 없는 대화상자)은 대상이 아닙니다. 같은 앱의
제목 표시줄 있는 창에는 적용합니다. 도킹과 일반 창을 오가는 Flutter 앱은 일반 창으로
돌아온 뒤 `applyTitleBarStyle`을 다시 부릅니다(`setTitleBarStyle`이 값을 되돌립니다).

## 적용: Avalonia

1. [`../avalonia/Platform/TitleBarStyle.cs`](../avalonia/Platform/TitleBarStyle.cs)를 앱의
   `Platform/`에, [`../avalonia/tests/TitleBarStyleTests.cs`](../avalonia/tests/TitleBarStyleTests.cs)를
   헤드리스 시험 프로젝트에 복사하고 `__APP_NAMESPACE__`를 바꿉니다. 앱 프로젝트에
   `AllowUnsafeBlocks`(`LibraryImport`에 필요)와 시험용 `InternalsVisibleTo`가 있어야 합니다.
2. 모든 `Window`의 생성자에서 한 번 부릅니다. 대화상자는 공통 바탕 클래스에서 부릅니다.
   ```csharp
   TitleBarStyle.Attach(this, "AppSurface", hideTitle: true); // 앱 바가 있는 주 창
   TitleBarStyle.Attach(this, "AppBg");                       // 설정·라이선스 창
   TitleBarStyle.Attach(this, "AppSurfaceHi");                // DialogBase
   ```
   테두리는 `AppStrokeStrong` 리소스로 정해집니다. 이 색이 §1의 값보다 진한 앱은 §1의 값을
   담은 리소스(예: `AppWindowLine`)를 따로 두고 `line: "AppWindowLine"`으로 넘깁니다.
3. 주 창의 앱 바를 §3대로 고칩니다. 파일 이름은 `TitleBarStyle.HidesTitle`일 때만 보입니다.
   ```xml
   <Grid x:Name="TitleArea" ColumnDefinitions="Auto,Auto,*" Margin="0,0,12,0" ClipToBounds="True" Background="Transparent">
       <Image x:Name="AppIcon" Source="/Assets/app_icon.png" Width="32" Height="32" Margin="0,0,10,0" VerticalAlignment="Center"
              RenderOptions.BitmapInterpolationMode="HighQuality" AutomationProperties.AccessibilityView="Raw"/>
       <TextBlock x:Name="AppTitle" Grid.Column="1" VerticalAlignment="Center" Margin="0,0,14,0"
                  FontWeight="ExtraBold" FontSize="{DynamicResource FsTitle}"/>
       <TextBlock x:Name="FileTitle" Grid.Column="2" VerticalAlignment="Center" TextTrimming="CharacterEllipsis" IsVisible="False"
                  Foreground="{DynamicResource AppTextMid}"/>
   </Grid>
   ```
   ```csharp
   // TitleArea.SizeChanged와 파일 이름이 바뀔 때 부른다
   void FitTitle()
   {
       const double fileWidth = 120; // 파일 이름에 남겨 둘 너비
       AppTitle.Measure(Size.Infinity);
       if (AppTitle.IsVisible) _appTitleWidth = AppTitle.DesiredSize.Width; // 숨은 동안에는 0으로 재진다
       AppTitle.IsVisible = !FileTitle.IsVisible
           || TitleArea.Bounds.Width >= AppIcon.Width + AppIcon.Margin.Right + _appTitleWidth + fileWidth;
   }
   ```

## 적용: Flutter

1. 복사합니다.

   | 원본 | 앱 안 위치 |
   |---|---|
   | [`../common/lib/window/title_bar_style.dart`](../common/lib/window/title_bar_style.dart) | `lib/window/` |
   | [`../common/test/title_bar_style_test.dart`](../common/test/title_bar_style_test.dart) | `test/` (`<package>`를 바꿈) |
   | [`../common/windows/runner/title_bar.h`](../common/windows/runner/title_bar.h), [`title_bar.cpp`](../common/windows/runner/title_bar.cpp) | `windows/runner/` |
   | [`../common/macos/Runner/TitleBarStyle.swift`](../common/macos/Runner/TitleBarStyle.swift) | `macos/Runner/MainFlutterWindow.swift` **맨 아래에 붙여 넣음** |

2. `windows/runner/CMakeLists.txt`: `add_executable` 목록에 `"title_bar.cpp"`를 더하고,
   `target_link_libraries(${BINARY_NAME} PRIVATE "dwmapi.lib" "uxtheme.lib")`로 둡니다.
3. `windows/runner/flutter_window.h`: `#include "title_bar.h"`와 `private:`에
   `std::unique_ptr<TitleBar> title_bar_;`.
4. `windows/runner/flutter_window.cpp`: 세 곳을 고칩니다.
   ```cpp
   // OnCreate: RegisterPlugins(...) 다음
   title_bar_ = std::make_unique<TitleBar>(
       flutter_controller_->engine()->messenger(), GetHandle());

   // OnDestroy: flutter_controller_ 를 없애기 전
   title_bar_ = nullptr;

   // MessageHandler: 맨 처음 (플러그인이 메시지를 먼저 가져가기 전)
   if (title_bar_) {
     title_bar_->HandleMessage(message, wparam);
   }
   ```
5. `macos/Runner/MainFlutterWindow.swift`: `private var titleBarStyle: TitleBarStyle?`를 두고
   `RegisterGeneratedPlugins` 다음에
   `titleBarStyle = TitleBarStyle(window: self, controller: flutterViewController)`.
6. `lib/main.dart`: `windowManager.setBrightness`를 부르는 곳에서 `applyTitleBarStyle(theme)`도
   부릅니다. 설정이 바뀔 때와 `didChangePlatformBrightness`에서 함께 불려야 합니다
   ([`../common/lib/main.dart`](../common/lib/main.dart)의 `_syncTitleBar`). 앱 바에 배경색을
   따로 준 앱은 `background:`로 넘기고, 앱 바가 없는 창은 `hideTitle: false`입니다.
   테두리는 `colorScheme.outline`으로 정해집니다. 테마의 `outline`이 `strokeStrong`이
   아니면 `stroke:`로 넘깁니다.
7. 모든 `AppBar`에서 `flexibleSpace: const FocusTint()`를 빼고 `lib/window/focus_tint.dart`를
   지웁니다. 첫 화면의 앱 바에 32px 아이콘과 앱 이름을 두고, 문서를 여는 앱은
   `titleBarHidesTitle`일 때 파일 이름도 보입니다.

**이미 적용한 앱을 새 템플릿으로 올릴 때**는 `title_bar_style.dart`, `title_bar.cpp`,
`title_bar.h`, `TitleBarStyle.swift`를 **함께** 바꿉니다. `setStyle`의 인자가
`[caption, activeText, inactiveText, border, hideTitle]` 다섯 개로 늘어서(2026-12-30),
한쪽만 바꾸면 러너가 `bad-args`로 거절하고 제목 표시줄이 칠해지지 않습니다.

`showDialog`의 어두운 막은 제목 표시줄을 덮지 못합니다. 그대로 둡니다.

## 확인

자동 시험은 색 계산까지만 봅니다. 제목 표시줄은 실제 창에서 봅니다.

- [ ] 라이트·다크와 색 구성을 바꾸면 제목 표시줄이 앱 바와 함께 바뀌고 이음매가 없다
- [ ] 다른 창을 눌러도 면의 색은 그대로이고 창 단추만 옅어진다
- [ ] 다크에서 창 둘레에 순백의 밝은 띠가 없다 (앱 안의 "고대비" 색 구성은 순백이 맞다)
- [ ] 어두운 창끼리 겹쳐도 경계가 보인다. 최대화하면 테두리 선이 없다
- [ ] 작업 표시줄과 Alt+Tab에 창 이름이 나온다. 앱 바가 없는 창은 제목이 보인다
- [ ] 창을 좁히면 앱 이름이 접히고 파일 이름이 남는다
- [ ] Windows 고대비 테마를 켜면 OS 색으로 돌아가고, 끄면 다시 칠해진다
- [ ] macOS: 전체 화면에 들어갔다 나온 뒤에도 색이 맞고, 신호등 단추와 끌기가 된다

## 현재 상태 (2026-12-30)

| 앱 | 상태 |
|---|---|
| video-insight-avalonia | 적용 (테두리 색의 기준. Windows만, `VideoInsight.Desktop/TitleBar.cs`) |
| daylight-darkroom-avalonia | 적용 (모습의 기준. Windows만, `Platform/WindowsTitleBar.cs`). 구분선이 규약보다 진해 테두리만 `AppWindowLine`을 씁니다 |
| daylight-commander-avalonia, daylight-compare-avalonia, jacksbean-avalonia | 템플릿 적용 |
| daylight-broom-flutter, daylight-s-rack-flutter, daylight-taskbench, daylight-terminal-flutter, daylight-tube-flutter, notes2hub-flutter | 템플릿 적용 |
| allwinner-flashing-tool-macos, android-analyzer-flutter, bank-service-killer, code-profiler-flutter, daylight-hwp-flutter, daylight-notebook-flutter, daylight-pdf-flutter, dove-zip-flutter, lab-daemon-flutter, rs485-pc-emulator-flutter, snapdock-flutter, startstory-flutter | 템플릿 적용 |
| daylight-sound-lab-flutter, kamailio-sip-client-flutter | 템플릿 적용. 앱 바에 앱 이름이 없어 제목은 숨기지 않습니다 |
| pocket-orrery-flutter | 대상 아님 (틀 없는 시계 창) |

각 앱의 `staging` 기준입니다. 2026-12-30에 고친 것은 정적 분석·시험·Windows 빌드까지 했고,
테두리 색을 실제 창에서 잰 것은 video-insight-avalonia뿐입니다. 앱마다 다르게 한 점은 그 앱의
CLAUDE.md에 있습니다.

## 다른 앱에 적용할 때 전달할 문구

앱 저장소에서 연 Claude Code 세션에 그대로 붙여 넣습니다. Flutter와 Avalonia에 같은 문구를 씁니다.

```text
공통 규약 "제목 표시줄과 앱 바"를 이 앱에 적용해줘.

규약: https://github.com/jejezz/application-release-templates/blob/main/conventions/title-bar.md
main에 아직 없으면 staging 브랜치에서 읽어. 이 PC에는 클론이
D:\01.Work\01.Projects\13.FlutterProject\application-release-templates 에 있으니
거기서 `git fetch origin`을 한 뒤 `git show origin/staging:conventions/title-bar.md`처럼
읽기만 하고 그 저장소의 파일과 브랜치는 고치지 마. 로컬 staging은 오래됐을 수 있어.

1. 규약 전체와 이 앱의 CLAUDE.md를 먼저 읽고, 이 앱의 창을 모두 찾아 창마다
   (제목 표시줄 유무, 바로 아래 면의 색, 제목을 숨길지)를 표로 보여줘.
   OS 제목 표시줄이 없는 창(도킹 바, 스낵바 등)은 대상이 아니야.
2. 프레임워크에 맞는 "적용" 절을 순서대로 따라. 템플릿 파일은 규약 저장소에서 복사하고
   첫 줄의 출처 주석은 남겨. 이미 비슷한 코드가 있으면 두 벌로 두지 말고 템플릿으로 바꿔.
3. 포커스 물들임(FocusTint)이 있으면 모두 빼.
4. 이 앱이 지원하는 OS만 손대. Linux는 바꾸지 않고, macOS 코드는 넣되
   Mac에서 확인하지 못했으면 "미확인"이라고 알려줘.
5. 바꾼 부분과 관련된 시험과 정적 분석을 돌리고, 가능하면 릴리스 빌드까지 확인해.
   앱 창은 띄우지 마. 화면 확인은 내가 할 테니 규약의 "확인" 목록에서 내가 볼 항목을 알려줘.
6. CLAUDE.md(있으면 UI_UX.md도)에 제목 표시줄 규약을 적용했다고 한 줄 적고, 규약과 다르게
   한 점이 있으면 이유와 함께 적어.
7. 이 저장소의 브랜치 규칙대로 작업 브랜치에서 커밋하고 staging에 합쳐줘.
   푸시, PR, main 병합, 릴리스는 하지 마.

규약대로 하기 어렵거나 이 앱의 기존 결정과 부딪치면 바꾸기 전에 먼저 물어봐.
```
