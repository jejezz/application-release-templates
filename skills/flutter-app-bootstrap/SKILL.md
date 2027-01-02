---
name: flutter-app-bootstrap
description: Set up a new Flutter app with every shared convention (identity, versioning, release workflows, installers, About dialog, icons, license, l10n, theme, fonts, README, CLAUDE.md) BEFORE any feature code is written — the "앱 구현 전 단계" of jejezz/application-release-templates. Use this whenever the user starts a new Flutter app or project ("새 앱 만들자", "새 프로젝트 시작", "flutter create 해줘", "앱 뼈대/골격 잡아줘", "new desktop app", "start a mobile app called …"), or has a freshly created Flutter project that has no features yet — even if they only mention the app idea and not the conventions.
---

# Flutter app bootstrap (앱 구현 전 단계)

The user builds many Flutter apps in parallel. Everything that isn't the app's
own feature — names and identifiers, versions, release CI, installers, About
dialog, icons, license, languages, themes, fonts, README — follows one set of
conventions so no app rediscovers them. This skill lays all of that down
first, so feature work starts on a finished foundation and the very first tag
already produces a release.

## 0. Find the conventions

This skill lives in the `application-release-templates` repository
(`skills/flutter-app-bootstrap/`). Resolve the repo root from this skill's base
directory and try to update it (it's a clone kept only for these skills):

```bash
T=$(cd "<this skill's base directory>" && git rev-parse --show-toplevel)
git -C "$T" pull --ff-only --quiet || echo "could not update $T — using the checked-out version"
git -C "$T" rev-parse --abbrev-ref HEAD      # the branch = the conventions in force
```

The docs in `$T/conventions/` are the authority; this skill is the order of
work. Read the doc a step names before doing it. `$T/common/README.md` lists
exactly which shared files go where.

## 1. Gather what only the user knows

Ask in one go (AskUserQuestion) for whatever the conversation hasn't answered:

- **Display name** in Title Case (e.g. "Dove Zip"). Everything derives from it:
  file name `DoveZip`, package `dove_zip`, repo `dove-zip-flutter`,
  identifier `art.zoomon.dovezip` (`identity.md` §2–3).
- **One-line purpose** — README header and About dialog.
- **Platforms** — desktop (macOS/Windows/Linux), mobile (iOS/Android), or both.
- **Glyph** for the icon — a transparent PNG, usually an Icons8 download.
  Without one, draw a simple temporary glyph with Pillow and list it as a
  remaining item.

Default the location to `~/FlutterProject/<repo>`. Confirm the derived names in
one line before creating anything — identifiers can't change after a release.

## 2. Create the project and fix identity (`identity.md`)

```bash
flutter create --org art.zoomon --project-name <package> --platforms=<list> <repo>
cd <repo> && git init && git remote add origin https://github.com/jejezz/<repo>.git
```

Adding the remote is local only; it lets later tools fill the repository URL.

Flutter derives different identifiers per platform (`art.zoomon.doveZip` on
Apple, `art.zoomon.dove_zip` on Android/Linux). Set all of them to
`art.zoomon.<package without underscores>`:
macOS `AppInfo.xcconfig`; iOS `project.pbxproj` (app and RunnerTests); Android
`applicationId` **and** `namespace` — move `MainActivity.kt` into the matching
package directory and fix its `package` line; Linux `APPLICATION_ID`.

Then the names and copyright (`identity.md` §2, §4):

- `AppInfo.xcconfig`: `PRODUCT_NAME = <Display Name>`,
  `PRODUCT_COPYRIGHT = Copyright © <year> Jongyun Ahn`
- `macos/Runner.xcodeproj/project.pbxproj`: RunnerTests `TEST_HOST` (3 build
  configs) → `<Display Name>.app/…/<Display Name>` — it still points at the
  package name and breaks the Xcode test target otherwise.
- `windows/runner/Runner.rc`: `CompanyName "Jongyun Ahn"`,
  `FileDescription`/`ProductName "<Display Name>"`,
  `LegalCopyright "Copyright (C) <year> Jongyun Ahn"`; the window title in
  `windows/runner/main.cpp` and both titles in `linux/runner/my_application.cc`.
- iOS `CFBundleDisplayName`, Android `android:label`: the display name.
- `pubspec.yaml`: a real `description`, and `version: 0.1.0-rc.1+1` for
  desktop (the first tag is the pre-release `v0.1.0-rc.1`) or `0.1.0+1` for
  mobile (`versioning.md` §2).
- `LICENSE`: MIT, `Copyright (c) <year> Jongyun Ahn` (`licensing.md` §1).
- macOS Debug id: in `macos/Runner.xcodeproj/project.pbxproj`, add
  `PRODUCT_BUNDLE_IDENTIFIER = "$(inherited).dev";` to the Runner target's
  **Debug** build settings only (`identity.md` §7), so debug builds never share
  TCC permissions with the installed release. If the app talks to the LAN, add
  `NSLocalNetworkUsageDescription` to `macos/Runner/Info.plist`.

## 3. Shared files and skeleton (`common/README.md`)

Follow `$T/common/README.md` "적용 순서" top to bottom, keeping the version
constraints on `window_manager` and `screen_retriever` (newer releases do not
compile with the template). For a new app copy all
of `common/lib/` **including `main.dart`** — it already wires everything the
conventions ask for: window size (`window_manager`), extra licenses, saved
theme/color scheme/language (`AppSettings`, keys `theme_mode`/`accent_palette`/`app_locale`), light/dark
Saturn theme, `localeResolutionCallback`, the macOS app-menu About,
`windowManager.setBrightness`, and the app bar `settings | About` (the settings dialog's "Appearance" section
holds mode, color scheme and language) over an empty-state home screen. Don't reinvent any of these; adjust only:

- `lib/app_identity.dart`: display name, repository URL, `firstReleaseYear`.
- ARB: replace the `(앱별)` / `(per app)` values with this app's tagline,
  description and empty-state text, then run `flutter gen-l10n`.
- Window size: 1200×720 for work apps, 960×640 for small utilities
  (`ui-ux.md` §5). Leave the empty-state button disabled until a feature exists.
- `test/*_test.dart`: replace `<package>`.
- App bar height comes from `AppBarTheme.toolbarHeight` in the copied
  `app_theme.dart` (44 desktop / 56 mobile); never pass `toolbarHeight` to an
  individual `AppBar`.
- Title bar: `main.dart` calls `applyTitleBarStyle`, which needs the native side.
  Follow `$T/conventions/title-bar.md` "적용: Flutter" steps 1-5 (Windows runner
  files, macOS `MainFlutterWindow.swift`); Linux needs nothing.
- App bar icons: when you add buttons next to `settings | About`, give
  them all the same size (20 by default, `ui-ux.md` §4). Set it once with an
  `IconButtonTheme` `iconSize` rather than per button, so no button is left at
  the default 24. The settings button uses `Icons.settings_rounded`.

Assets:
- **Icon**: app prop glyph at `assets/icon/source_glyph.png`, `assets/icon/cat.json`
  (app id), then `python3 tool/icon/generate_icons.py <cat image>`. The prop is the
  main figure, the cat a small badge (conventions/icons.md).
- **Fonts**: copy `fonts/GowunDodum-Regular.ttf` from this repository
  (`jejezz/application-release-templates`) to `assets/fonts/` and declare it as in
  `fonts.md` §1 (Gowun Dodum has a single 400 weight).
- **Font license**: copy `fonts/OFL-GowunDodum.txt` from this repository to
  `assets/licenses/gowun-dodum.txt` (full OFL 1.1 text; don't compose license
  wording yourself, `licensing.md` §3).

## 4. Release pipeline (`workflow.md`, `packaging.md`)

- Desktop: the release way follows the GitHub repository's visibility
  (`workflow.md`; check with `gh repo view --json visibility`): **public → CI**
  (Actions are free and unlimited there; the workflow runs only by hand, and
  publishes when run on a tag with `publish=true`), **private → local**
  (`scripts/package.sh`; private Actions minutes are limited). Ask only if the
  repository does not exist yet.
  Copy `$T/desktop/.github/release-notes-header.md`, `installer/windows/app.iss`,
  `linux/install.sh`, plus: public → `.github/workflows/release-ci.yml`;
  private → `scripts/package.sh` (add `/dist/` to `.gitignore` and `*.sh text
  eol=lf` to `.gitattributes`), and, when the app ships for Windows,
  `.github/workflows/build-windows.yml` (builds only the Windows installer, only
  by hand). Whatever the way, also add the generated plugin files to
  `.gitattributes` as `text eol=lf` (`macos/Flutter/GeneratedPluginRegistrant.swift`,
  `windows/flutter/generated_plugin_registrant.*`, `windows/flutter/generated_plugins.cmake`;
  see `desktop/README.md` step 2) and add `target_compile_options(${TARGET} PRIVATE /utf-8)`
  to `APPLY_STANDARD_SETTINGS` in `windows/CMakeLists.txt` (step 7). Record the way in `CLAUDE.md`, together with the
  line that releasing is the user's step (`conventions/README.md` step 10). In `app.iss` set `AppId` to a fresh GUID (`uuidgen`),
  `__REPOSITORY__` in `MyAppURL`, and `MyFirstReleaseYear` if not 2026 (the
  other `__APP_*__` values are local-compile fallbacks CI overrides). In
  `.github/release-notes-header.md` replace `__MIN_MACOS__` with
  `MACOSX_DEPLOYMENT_TARGET` from `macos/Runner.xcodeproj/project.pbxproj`.
- Mobile: copy `$T/mobile/` per its README and replace `__APP_IDENTIFIER__`.
- Tell the user what their way needs — local: the per-machine setup (table
  in the desktop README); CI: the desktop GitHub secrets — plus the mobile
  secrets. Both are theirs to do.

## 5. README skeleton and CLAUDE.md (`readme-guide.md` "단계별 기준")

At this stage the README gets its **structure only** — there is no feature
to describe or screenshot yet, and writing features before they exist makes a
README that lies. `python3 tool/readme/init_readme.py` replaces flutter
create's README and fills everything the repository knows (names, repository,
badges, platforms, minimum macOS, install table, development, license). Then
fill only:

- the one-line tagline under the title — from the purpose the user gave;
- the demo `alt` text if you already know the main flow.

Leave `## Features`, `## How it works`, the screenshots and the demo GIF as
`{{TODO}}` / "coming soon" placeholders. They're filled when the features are
built, and the release check requires them before the first real (non-rc)
release.

Create `CLAUDE.md`: the conventions line from `conventions/README.md` step 10
(`conventions-v1`), the app's purpose, and anything app-specific the user said.

## 6. Verify

```bash
flutter gen-l10n && flutter analyze && flutter test --reporter=failures-only
python3 "$T/tools/audit_app.py" . --stage bootstrap
```

`--stage bootstrap` checks what this stage owns: everything except README
content (structure only), hardcoded strings and release readiness.

On macOS also `flutter build macos --debug` once — it catches `TEST_HOST`,
entitlement and plugin problems analyze can't see.

Fix every ❌ the audit reports — the goal of this stage is zero. Expected
leftovers are only warnings or notes: a temporary glyph, the font license
notice, and the README content TODOs. List them.

## 7. Hand-off

Commit on `main` with a Korean Conventional Commit, e.g.
`chore: conventions-v1로 <Display Name> 초기 구성`. Creating the GitHub
repository, pushing, and pushing the first tag are outward-facing: ask before
each. Recommend the first tag soon — proving the whole pipeline before feature
work is the point of this stage (`conventions/README.md` step 11):

- desktop: `v0.1.0-rc.1`, released by the user from Daylight Taskbench (CI: the
  run with `publish=true`; local: `scripts/package.sh --upload v0.1.0-rc.1` on
  each OS, then publish the pre-release). Tag or release it yourself only when
  told to. Only the README structure is checked for pre-release tags, so the
  unfinished README is fine.
- mobile: `v0.1.0` to the internal test track (stores need numeric versions).

Finish with a short Korean summary: what was created, the audit result,
secrets to register, remaining items (glyph, font license, first tag), and
what the README still needs before the first real release (features, how it
works, screenshots, demo — filled as features land).
