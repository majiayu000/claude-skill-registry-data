---
name: init
description: Use when setting up screen-spec in a project for the first time, or when the user asks to initialize screen planning, create screen-spec.config.yaml, or check that the installed screen-spec plugin can read the project's screen data. Keywords - 화면 기획 초기화, screen-spec 설정, 설정 파일 만들기, 플러그인 버전 확인.
---

# screen-spec 초기화

## 목적

init은 대상 저장소의 기존 파일과 `raw/`를 건드리지 않고, 플러그인이 그 저장소를 읽을 수 있게 만든다. 저장소에는 사용자가 쓴 파일과 고칠 수 없는 원본이 이미 있을 수 있으므로, 없는 것만 만들고 있는 파일의 내용은 바꾸지 않는다(목록 파일에 항목을 더하는 것만 예외다). 그래서 다시 실행해도 안전하다.

이 스킬은 대상 저장소에 화면 기획용 설정 파일과 폴더, 위키 골격을 만든다. 위키 골격은 소유 파일(`wiki/index.md`, `wiki/log.md`, `wiki/overview.md`, `wiki/synthesis/open-questions.md`, `wiki/conventions.local.md`, 폴더 골격), 생성 파일(`wiki/conventions.md`, `wiki/CLAUDE.md`, `wiki/templates/*.md`), 목록 파일(`wiki/.screen-spec-generated.yaml`)이다. 이미 있는 파일은 고치지 않는다(목록 파일에 항목을 더하는 것만 예외다). 사용자가 쓴 내용을 덮어쓰지 않기 위해서다.

## 명령

플러그인의 `screen-spec` 명령을 쓴다. 플러그인이 켜져 있으면 PATH에 있다. 없으면 아래 경로로 실행한다.

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/bin/screen-spec" <하위 명령>
```

출력은 한 줄에 하나이고 칸은 탭으로 나뉜다.

- `init`, `sync`, `check`: 첫 칸이 종류다(`오류`, `경고`, `생성`, `갱신`, `등록`, `삭제`, `유지`, `추가`, `감지`, `지정`, `알림`). `갱신`은 init이 목록 파일에 항목을 더할 때도 나온다. `등록`, `삭제`는 `screen-spec sync`만 낸다.
- `lint`: `<규칙 ID>\t<수준>\t<경로>\t<메시지>`다. 수준은 `오류`, `경고`, `참고`(`--notes`일 때만)다. 오류 여부는 둘째 칸으로 본다.

## 순서

1. 저장소 루트에서 `screen-spec check`를 실행하고 출력으로 분기한다.
   - `통과`: 이미 초기화된 저장소다. 4번으로 간다.
   - `오류	screen-spec.config.yaml	설정 파일이 없다`로 시작하는 줄: 2번으로 간다.
   - 그 밖의 `오류` 줄: 설정 파일이 깨졌거나 플러그인 버전이 맞지 않는 경우다. init이 고칠 수 있는 문제가 아니므로 출력을 그대로 보여 주고 멈춘다.
2. 사용자에게 묻는다. 한 번에 하나씩 묻는다.
   - 앱 이름: 소문자 영문으로 시작, 소문자 영문·숫자·하이픈. 예: `sample`
   - 화면 ID 접두사: 대문자 영문 1~3자, 쉼표로 여러 개. 예: `A,H`
   - 와이어프레임 결과(`build/screens/`)를 커밋할지. 기본은 커밋하지 않는다.
   - 개인정보 페이지를 `wiki/personal-private/`에만 둘지(`--private-pages`). 기본은 아니다.
   - 원문의 실명을 역할 코드로 바꿔 적을지(`--mask-names`). 기본은 아니다.
   - 위키가 링크하면 안 되는 구현 문서 경로가 있는지(`--impl-path '<폴더>'`, 여러 개 가능). 기본은 없다.
3. `--dry-run`으로 만들 파일을 보여 준다. 값은 작은따옴표로 감싼다.

   ```bash
   screen-spec init --app '<앱>' --prefixes '<접두사>' [--commit-build] [--private-pages] [--mask-names] [--impl-path '<폴더>']... --dry-run
   ```

   - 출력의 `감지	lint.base_ref	<값>	<출처>` 줄을 보여 주고, 이 값이 저장소의 기준 브랜치(git flow면 보통 `origin/develop`)가 맞는지 사용자에게 확인받는다. 다르면 `--base-ref '<값>'`을 더한다.
   - 사용자가 확인하면 `--dry-run`을 빼고 실행한다.
4. `screen-spec check`로 다시 확인하고, `screen-spec lint`도 실행한다. init 출력의 `생성`, `갱신`, `유지`, `추가`, `알림` 줄과 check·lint 결과를 사용자에게 그대로 알린다.
   - 빈 저장소면 init 직후 lint 출력의 둘째 칸에 `오류`가 없어야 한다. 있으면 출력을 보여 주고 멈춘다. `raw/`에 문서가 이미 있던 저장소는 문서마다 WK-06 오류가 나온다. 이것은 init 실패가 아니라 ingest할 문서가 남았다는 뜻이라고 알린다.
   - init 출력에 생성 파일에 대한 `알림`(이미 있지만 목록 파일에 없다)이 있으면 손으로 쓴 위키 파일이 있는 저장소다. `${CLAUDE_PLUGIN_ROOT}/docs/install.md`의 "직접 운영하던 위키에서 옮기기"를 안내한다.

## 지키는 것

- 설정 파일(`screen-spec.config.yaml`)이나 등록부(`screen-ids.yaml`)가 이미 있으면 init은 건드리지 않는다. 사용자가 정한 값이기 때문이다. 값을 바꾸려면 사용자가 파일을 직접 고치게 안내한다.
- `check`가 "플러그인을 업데이트한다"고 하면 `claude plugin update screen-spec@he-perpowers`를 안내한다. 버전은 플러그인을 올려서 맞추고, 대상 저장소 파일을 고쳐서 맞추지 않는다. `raw/`는 고칠 수 없는 기록이기 때문이다.
- init이 `오류`로 끝나면 출력을 보여 주고 멈춘다. 설정 파일은 마지막에 쓰므로, 원인을 고친 뒤 다시 실행하면 빠진 것만 만든다.
- 플러그인을 업데이트한 뒤나 설정 `wiki.*`를 바꾼 뒤에는 `screen-spec sync`를 실행한다. 위키 생성 파일은 sync를 실행할 때만 바뀐다.
- 생성 파일(`wiki/conventions.md`, `wiki/CLAUDE.md`, `wiki/templates/*.md`)은 고치지 않는다. `screen-spec sync`가 만들고 갱신하는 파일이라 손으로 고치면 sync가 거부하고 WK-09가 남는다. 프로젝트 내용은 `wiki/conventions.local.md`, `wiki/templates.local/`에 둔다.
- sync가 사람이 고친 생성 파일이라고 거부하면 `--force`를 바로 쓰지 않는다. 덮어쓰면 사람이 고친 내용이 사라지기 때문이다. 고친 내용을 사용자에게 보여 주고, 남길 것을 `wiki/conventions.local.md`나 `wiki/templates.local/`로 옮길지 확인받는다. 그다음 사용자에게 고른 방법을 확인받는다.
  - 고친 것을 커밋하지 않았으면 `git checkout -- <파일>`로 되돌린 뒤 `screen-spec sync`를 실행한다.
  - 고친 것을 커밋했으면 `screen-spec sync --force`를 실행한다. `--force`는 파일이 HEAD에 커밋된 내용과 같을 때만 덮어쓴다. 커밋하지 않은 변경이 있으면 `--force`도 거부되므로, 먼저 사용자에게 커밋하거나 되돌려 달라고 한다.
- sync가 목록에 없는 파일(사용자 파일)이라고 거부하면 사용자 파일을 덮어쓰지 않도록 `--force`로도 쓰지 않는다. install.md의 "직접 운영하던 위키에서 옮기기"를 따른다.
- 저장 규칙: `${CLAUDE_PLUGIN_ROOT}/docs/storage-rules.md`
- 설치·버전 호환·sync: `${CLAUDE_PLUGIN_ROOT}/docs/install.md`
- 위키 운영 규칙: `${CLAUDE_PLUGIN_ROOT}/docs/wiki-rules.md`
