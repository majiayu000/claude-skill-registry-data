---
name: git-flow
description: Use when starting any work in this repo that will be committed (feature, bug fix, docs, typo), preparing a release, fixing a production bug on main, opening a PR, tagging a version, or when asked to commit or push directly to main or develop. Keywords - git flow, 브랜치, 작업 브랜치, 릴리스, 핫픽스, 배포, PR, 태그.
---

# Git Flow

## 개요

이 저장소는 git flow를 따른다. `main`은 배포된 코드, `develop`은 다음 배포를 모으는 통합 브랜치다(GitHub 기본 브랜치).
모든 변경은 작업 브랜치에서 PR로 들어간다. 그래야 변경마다 리뷰와 CI를 거치고, `main`에는 릴리스 단위로만 코드가 들어간다.

저장소 설정 **"Automatically delete head branches"가 켜져 있다.** PR이 머지되면 그 PR의 head 브랜치(원격)가 바로 삭제된다. 아래 규칙 중 일부는 이 설정 때문에 있다.

## 브랜치 표

| 종류 | 이름 | 분기 기준 | PR 대상 | 머지 방식 | 태그 |
|---|---|---|---|---|---|
| 기능 | `feature/<짧은-설명>` | `develop` | `develop` | Squash | 없음 |
| 버그·문서·오타 | `bugfix/<짧은-설명>` | `develop` | `develop` | Squash | 없음 |
| 릴리스 | `release/<X.Y.Z>` | `develop` | `main` | Merge commit | `vX.Y.Z` |
| 핫픽스 | `hotfix/<X.Y.Z>` | `main` | `main` | Merge commit | `vX.Y.Z` |
| 백머지 | `chore/back-merge-<X.Y.Z>` | `main` | `develop` | Merge commit | 없음 |

- 이름은 소문자와 하이픈만 쓴다. 예: `feature/login`, `bugfix/readme-typo`.
- feature·bugfix는 squash로 머지한다. `develop` 이력이 PR 하나당 커밋 하나로 남아 읽기 쉽다.
- release·hotfix·백머지는 merge commit으로 머지한다. squash나 rebase를 쓰면 `main`과 `develop`이 같은 변경을 다른 커밋으로 갖게 되어, 다음 백머지에서 충돌이 나고 태그가 `develop` 이력에 없게 된다.
- 버전 `X.Y.Z`를 사용자가 주지 않았으면 묻는다. 핫픽스만 기본값이 있다: 패치 번호 +1.

## 푸시, PR, 머지

푸시, PR 생성, 머지, 태그 푸시는 다른 사람에게 보이고 되돌리기 어렵다. 그래서 사용자가 요청한 범위까지만 한다.

- 커밋까지만 요청받았으면 로컬 커밋에서 멈추고, 푸시와 PR을 할지 묻는다.
- "PR 올려줘"는 푸시와 PR 생성까지다. 머지는 하지 않는다.
- 머지는 사용자가 요청할 때만 한다. "머지해줘", "배포해줘", "릴리스 끝까지 해줘"가 요청이다.
- release·hotfix의 머지 요청은 `main` 머지, 태그 푸시, 백머지 PR 생성과 머지까지 포함한다.
- 머지는 `merge-pr` 스킬(`.claude/skills/merge-pr/SKILL.md`)을 따른다. 머지 전 CI 확인, 머지 명령, 로컬 정리, 이슈 현행화가 거기 있다. 머지 방식은 위 브랜치 표를 따른다.

## 작업 시작 (feature, bugfix)

```bash
git fetch origin
git switch develop && git pull --ff-only origin develop
git switch -c feature/login
# 구현, 커밋
# 아래는 사용자가 푸시나 PR을 요청했을 때
git push -u origin feature/login
gh pr create --base develop --title "feat: 로그인 추가" --body "..."
```

지금 `main`이나 다른 브랜치에 있어도 항상 최신 `develop`에서 분기한다. "빨리", "작은 수정"이어도 같은 절차다.

## 릴리스

1. 최신 `develop`에서 `release/X.Y.Z`를 만든다.
2. 이 브랜치에는 버전 번호 올리기, 변경 기록, 릴리스용 버그 수정만 커밋한다. 새 기능은 넣지 않는다. 버전이 적힌 파일이 저장소에 없으면 커밋 없이 진행하고, 버전은 태그로만 표시한다.
3. `main`으로 PR **하나만** 연다. 같은 브랜치로 `develop` PR을 동시에 열지 않는다. 첫 PR이 머지되면 브랜치가 자동 삭제되어 두 번째 PR이 깨진다.
4. PR을 `merge-pr` 스킬로 머지한 뒤 `main`에 태그를 단다.
5. 백머지를 한다(아래).

```bash
git switch develop && git pull --ff-only origin develop
git switch -c release/1.3.0
# 버전 올리기, 변경 기록, 커밋
git push -u origin release/1.3.0
gh pr create --base main --title "release: 1.3.0" --body "..."
# PR이 merge commit으로 머지된 뒤
git switch main && git pull --ff-only origin main
git tag -a v1.3.0 -m "v1.3.0"
git push origin v1.3.0
```

## 핫픽스

배포된 `main`의 급한 버그. 기준은 `develop`이 아니라 `main`이다. 버전은 패치 번호를 올린다(`v1.2.0` → `1.2.1`).

```bash
git switch main && git pull --ff-only origin main
git switch -c hotfix/1.2.1
# 수정, 회귀 테스트, 버전 올리기, 커밋
git push -u origin hotfix/1.2.1
gh pr create --base main --title "hotfix: 1.2.1 <무엇을 고쳤는지>" --body "..."
```

머지 뒤 태그 `v1.2.1`을 단다. 명령은 릴리스와 같다. 그 다음 백머지를 한다.

"급해"도 테스트와 PR은 생략하지 않는다.

## 백머지 (release, hotfix 뒤에 항상)

`main`에 들어간 내용을 `develop`에 되돌려 넣는다. `main`을 head로 PR을 열지 않는다. 자동 삭제 설정이 head 브랜치를 지우려 하기 때문이다. 대신 `main`에서 전용 브랜치를 만든다.

```bash
git switch main && git pull --ff-only origin main
git switch -c chore/back-merge-1.3.0
git push -u origin chore/back-merge-1.3.0
gh pr create --base develop --title "chore: back-merge 1.3.0 into develop" --body "..."
```

- merge commit으로 머지한다.
- 충돌이 나면 이 백머지 브랜치에서 해결한다: `git merge origin/develop`, 충돌 해결, 커밋, 푸시.
- `gh pr create`가 커밋 차이가 없다고 하면 `develop`이 이미 최신이다. 백머지 브랜치를 지우고 끝낸다.
- 핫픽스 때 `release/*` 브랜치가 열려 있으면 `develop` 대신 그 release 브랜치로 백머지한다. `develop`에는 그 릴리스의 백머지로 들어간다.

## 요청별 처리

| 요청이나 상황 | 하는 일 | 이유 |
|---|---|---|
| "develop에 바로 커밋해서 푸시해" | 정책상 `bugfix/` 브랜치와 PR로 간다고 한 줄로 알리고 그렇게 진행한다. 이 알림을 본 사용자가 다시 직접 푸시를 지시하면 따른다. 그 푸시가 브랜치 보호로 거부되면 아래 줄을 따른다. | 작은 수정도 CI를 거쳐야 `develop`이 깨지지 않는다. 정책을 바꿀 권한은 사용자에게 있다. |
| "develop을 main에 PR 올려줘" | 최신 `develop`에서 `release/X.Y.Z`를 만들어 `main`에 PR을 연다. 버전을 모르면 묻는다. | `develop`을 head로 쓰면 머지 후 자동 삭제가 `develop`을 지울 수 있다. |
| release·hotfix를 `develop`에도 넣어야 함 | `main` PR이 머지된 뒤 백머지 브랜치로 `develop`에 PR을 연다. | 같은 브랜치로 PR 두 개를 열면 첫 머지에서 브랜치가 지워져 두 번째 PR이 깨진다. |
| 브랜치 보호로 푸시가 거부됨 | PR 경로로 간다. 사용자가 보호 규칙을 바꾸기 전에는 `--force`나 관리자 권한을 쓰지 않는다. | 보호 규칙은 팀이 정한 안전장치다. |
| 태그가 필요함 | release·hotfix가 `main`에 머지된 뒤 `main`에 `vX.Y.Z`를 단다. | 태그는 배포된 버전을 가리켜야 한다. |

## 커밋 메시지

Conventional Commits 형식: `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`.

PR 제목: feature·bugfix는 커밋과 같은 형식. release는 `release: X.Y.Z`, hotfix는 `hotfix: X.Y.Z <내용>`, 백머지는 `chore: back-merge X.Y.Z into <대상>`.
