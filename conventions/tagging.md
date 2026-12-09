# 태그와 커밋 규칙

## 현재 상태에서 드러난 문제

- MacBroom의 `v1.0.2` 태그는 `main`에 병합되지 않은 브랜치를 가리킵니다.
  그래서 `main`의 버전은 여전히 1.0.1입니다.
- daylight-commander의 수동 실행(`workflow_dispatch`)은
  `manual-20260923…` 같은 이름으로 릴리스를 만듭니다. 이런 릴리스는
  버전 체계 밖에 있습니다.
- annotated 태그와 lightweight 태그가 섞여 있습니다 (dove-zip의 v0.1.0은
  annotated, v0.1.1은 lightweight).
- 버전을 올리는 커밋의 메시지가 `update version`, `version update 1.2.5`,
  `v0.2.4`, `Bump version to 0.1.8`, `chore: 1.2.9로 버전 올림` 등 제각각입니다.

## 규칙

버전 올림·태그·업로드·게시는 **사용자가 Daylight Taskbench에서** 합니다.
에이전트는 사용자가 시키지 않는 한 하지 않습니다
([workflow.md](workflow.md) "누가 릴리스하나").

### 1. 태그 형식

| 종류 | 형식 | GitHub Release |
|---|---|---|
| 정식 | `vMAJOR.MINOR.PATCH` (예: `v1.4.2`) | 일반 릴리스 |
| 프리릴리스 | `vX.Y.Z-rc.N`, `vX.Y.Z-beta.N` | `--prerelease` |

**첫 태그는 프리릴리스**(데스크톱): 새 앱은 기능을 만들기 전에
`v0.1.0-rc.1`을 태그해서 빌드·서명·공증·설치 프로그램·업로드가 끝까지 도는지
확인합니다. 프리릴리스 태그에서는 `package.sh`와 CI가 README를 **구조만** 검사하므로(기능
설명·스크린샷은 아직 없으니까) 이 단계에서 통과합니다. 정식 `v0.1.0`부터는
README가 완성돼야 합니다. 모바일은 README를 검사하지 않고, 스토어 버전
문자열이 숫자만 허용되므로 첫 태그도 `v0.1.0`(내부 테스트 트랙)입니다.

- 태그 문자열에서 `v`를 뺀 값은 `pubspec.yaml`의 `version`에서
  `+build`를 뺀 값과 **정확히 같아야 합니다.** `package.sh`와 CI가 이를 검사하고, 다르면
  빌드를 중단합니다 ([workflow.md](workflow.md)).
- build number는 태그에 넣지 않습니다.

### 2. 태그를 다는 위치와 방법

```bash
git switch main && git pull
git tag -a v1.4.2 -m "Dove Zip 1.4.2"
git push origin v1.4.2
```

- **`main`에 병합된 버전 올림 커밋에만** 태그를 답니다. 작업 브랜치에는
  달지 않습니다.
- 항상 annotated 태그(`-a`)를 쓰고, 메시지는 `<표시 이름> <버전>`입니다.
- 이미 푸시한 태그는 옮기거나 지우지 않습니다. 릴리스가 잘못됐으면 PATCH를
  올려서 새로 릴리스합니다. 예외는 빌드가 실패해서 **릴리스가 한 번도
  게시되지 않은 경우**(없거나 초안)뿐이고, 이때는 초안과 태그를 지우고 고친
  커밋에 다시 달 수 있습니다.
- 태그를 푸시하는 것만으로는 데스크톱 릴리스가 공개되지 않습니다. CI 방식은
  그 태그에서 `publish=true`로 워크플로를 실행해야 하고, 로컬 방식은 패키지를
  올리고 초안을 게시해야 합니다 ([workflow.md](workflow.md)). 모바일은 **태그
  푸시가 곧 스토어 업로드**입니다.

### 3. 버전 체계 밖의 릴리스는 만들지 않음

릴리스는 `vX.Y.Z` 태그에만 만듭니다. `release-ci.yml`은 태그에서
`publish=true`로 실행했을 때만 Release를 만들고 (`if: github.ref_type ==
'tag' && inputs.publish`), 그 밖의 실행은 빌드 검증용으로 아티팩트만 올립니다.

### 4. 커밋 메시지

지금 쓰는 스타일은 세 가지입니다: 영어 명령형(dove, portside,
MacBroom), 한국어 서술형(allwinner, saturn), Conventional Commits +
한국어(daylight). 이를 하나로 정합니다.

- 형식은 Conventional Commits 접두어 + 한국어 본문입니다.
  `<type>: <무엇을 했는지>`
  - type은 `feat`, `fix`, `refactor`, `docs`, `chore`, `ci`, `build`,
    `test` 중 하나입니다.
  - 예: `feat: 압축 해제 진행률 표시`, `fix(windows): 설치 경로 공백 처리`
- 버전 올림 커밋은 `chore(release): v1.4.2`로 통일합니다.
- 접두어를 통일해 두면, 나중에 `--generate-notes` 대신 커밋 기반으로
  CHANGELOG를 자동 생성할 수 있습니다.

### 5. CHANGELOG

지금은 어느 앱도 CHANGELOG를 두지 않고, GitHub `--generate-notes`(PR 제목
목록)에 맡기고 있습니다. 이 방식을 유지하되, 릴리스 노트 앞에 설치 안내를
붙입니다 ([workflow.md](workflow.md)의 릴리스 노트 절).
