# 라이선스 규칙

## 현재 상태

- LICENSE 파일: allwinner와 saturn에는 없습니다. 나머지는 MIT이지만
  저작권자 이름이 `jyahn` / `Jong-yun Ahn` / `Jongyun Ahn`으로 다릅니다.
- 오픈소스 라이선스 화면(`LicensePage`): 어느 앱에도 없습니다.
- 에셋 저작자 표시: 모든 앱이 Icons8 아이콘(유료 플랜)과 글꼴(옛 서울남산체, 현재는 고운돋움)을
  쓰는데, 글꼴 라이선스를 등록한 앱은 없었습니다.
- portside의 README에 libserialport(LGPL v3) 사용이 적혀 있습니다.

## 규칙

### 1. 앱 자체 라이선스

| 저장소 | 라이선스 | LICENSE 파일 |
|---|---|---|
| 공개 저장소 | **MIT** | 필수 |
| 비공개 저장소 | 비공개(Proprietary) | 필수. 한 줄이면 됩니다: `Copyright © <연도> Jongyun Ahn. All rights reserved.` |

MIT LICENSE는 원문 그대로 쓰고 첫 줄만 바꿉니다.

```
MIT License

Copyright (c) 2026 Jongyun Ahn
...
```

- 저작권자는 [identity.md](identity.md)의 값이고, 연도는 첫 릴리스
  연도입니다.
- README 끝에는 `## 라이선스` 절을 두고 `[MIT](LICENSE)`로 링크합니다.
  서드파티 중 주의가 필요한 라이선스(아래 3번)도 여기에 적습니다.

### 2. 오픈소스 라이선스 화면

- 모든 앱의 정보 창에 `showLicensePage` 버튼을 둡니다
  ([about-dialog.md](about-dialog.md)). Flutter가 pub 패키지 라이선스를
  자동으로 모아 보여줍니다.
- pub 패키지가 아닌 에셋과 네이티브 라이브러리는 `main()`에서 직접
  등록합니다.

```dart
void registerExtraLicenses() {
  LicenseRegistry.addLicense(() async* {
    yield LicenseEntryWithLineBreaks(
      ['GowunDodum'],
      await rootBundle.loadString('assets/licenses/gowun-dodum.txt'),
    );
  });
  // Icons8, libserialport 등도 같은 방식
}
```

라이선스 원문 파일은 `assets/licenses/`에 둡니다.

### 3. 에셋과 네이티브 라이브러리

| 대상 | 조건 | 해야 할 것 |
|---|---|---|
| **Icons8** (유료 플랜 사용 중) | 저작자 표시 의무 없음 | 정보 창에 표시하지 않습니다. README 크레딧은 선택. 구독을 해지하면 새로 받는 에셋에는 무료 플랜 조건(저작자 표시와 링크)이 적용되므로, 그때는 정보 창에 한 줄을 넣습니다 |
| **Phosphor Icons** (MIT) | 저작권 고지와 MIT 원문 유지 | pub 의존성이 아니라 글꼴이나 SVG 파일을 가져오므로 `showLicensePage`에 자동으로 나오지 않습니다. MIT 원문을 `assets/licenses/phosphor.txt`에 두고 등록(위 2번)하고 README에 크레딧을 적습니다. Flutter는 `phosphor_icons.py`가 원문을 복사합니다([icons.md](icons.md)) |
| **GowunDodum 폰트** (고운돋움, SIL OFL 1.1) | 번들 배포 가능. 저작권 표시와 OFL 전문 유지, 글꼴 파일 단독 판매 금지, 수정본을 배포할 때는 Reserved Font Name을 쓰지 않아야 함(이 글꼴의 `OFL.txt` 머리말에는 Reserved Font Name 지정이 없음) | OFL 전문(저장소 `fonts/OFL-GowunDodum.txt`)을 `assets/licenses/gowun-dodum.txt`에 두고 등록(위 2번), README 크레딧 |
| **LGPL 라이브러리** (예: libserialport) | 사용자가 라이브러리를 교체할 수 있어야 함 → **동적 링크** 유지 | 정적 링크 금지. README와 오픈소스 라이선스 화면에 명시 |
| **GPL** | 앱 전체에 GPL 적용 | 사용하지 않습니다 |

새 의존성을 추가할 때 라이선스가 MIT, BSD, Apache-2.0, Zlib, OFL이 아니면
PR 설명에 그 이유를 적습니다.

### 4. 설치 프로그램 EULA

MIT 앱은 설치 프로그램에 라이선스 동의 화면을 넣지 않습니다
(`LicenseFile` 지시어를 쓰지 않음). 사용자에게 동의를 받을 조건이 없으니
단계만 늘어납니다. 비공개 앱이 배포 조건을 명시해야 할 때만 넣습니다.
