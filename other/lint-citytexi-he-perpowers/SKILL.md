---
name: lint
description: Use when the user asks to check the wiki, run wiki lint, or see the state of the wiki. Keywords - 위키 점검, 위키 lint, 위키 상태 확인, 위키 건강 검진.
---

# 위키 lint

## 목적

기계 검사(`screen-spec lint`)로 잡히지 않는 모순과 공백은 위키 페이지를 읽는 사람의 판단으로만 찾을 수 있다. 이 스킬은 그 판단을 맡아, 바로 고친 것과 사용자 확인이 필요한 것을 나눠 보고한다. 나눠 알려야 사용자가 무엇이 이미 바뀌었고 무엇을 정해 줘야 하는지 한눈에 안다.

이 스킬은 위키를 점검하고 보고서를 남긴다. 절차의 본문은 `wiki-rules.md` "lint"다. 이 문서는 그것을 어떻게 쓰는지만 적는다.

## 시작하기 전에

규칙은 이 문서에 다시 적지 않는다. 규칙 본문이 한 곳에만 있어야 문서가 바뀌어도 스킬과 문서가 서로 다른 규칙을 말하지 않는다. 아래를 먼저 읽는다.

1. `${CLAUDE_PLUGIN_ROOT}/docs/wiki-rules.md`: 위키 운영 규칙. 이 문서가 `wiki-rules.md` 뒤 따옴표 안의 제목으로 가리키는 절을 읽고 따른다.
2. 대상 저장소의 `wiki/conventions.md`: 위키 데이터 계약(생성 파일).
3. 대상 저장소의 `wiki/conventions.local.md`: 이 저장소 전용 계약. 태그 표와 세부 기준이 있다.
4. `screen-spec.config.yaml`의 `wiki.*`: `wiki.mask_names`, `wiki.private_pages`, `wiki.impl_paths`가 규칙의 적용 여부를 정한다.

읽는 순서와 근거 우선순위는 `wiki-rules.md` "근거 우선순위"를 따른다.

템플릿은 `wiki/templates.local/<이름>`이 있으면 그것을, 없으면 `wiki/templates/<이름>`을 쓴다(`wiki-rules.md` "페이지 템플릿 공통 규약").

## 명령

플러그인의 `screen-spec` 명령을 쓴다. 플러그인이 켜져 있으면 PATH에 있다. 없으면 아래 경로로 실행한다.

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/bin/screen-spec" <하위 명령>
```

`lint` 출력은 한 줄에 하나이고 칸은 탭으로 나뉜다: `<규칙 ID>\t<수준>\t<경로>\t<메시지>`. 오류 여부는 둘째 칸으로 본다.

## 위키가 초기화되지 않았을 때

`screen-spec lint` 출력에 WK-00이 있으면 위키가 초기화되지 않은 저장소다. 골격이 없는 저장소에는 규칙을 적용할 수 없으므로 `/screen-spec:init`을 안내하고 멈춘다.

## 순서

1. **기계 검사.** `screen-spec lint --notes`를 실행한다. 이 명령이 기계 검사를 결정적으로 하므로 같은 검사를 하는 즉석 스크립트는 짜지 않는다. 스크립트마다 결과가 달라질 수 있다.
2. **규칙별로 처리한다.** 출력의 규칙 ID마다 `wiki-rules.md` "lint"의 처리 원칙을 따른다. 바로 고치는 것(WK-02, WK-08 등)은 고친 뒤 보고한다. 사용자 확인이 필요한 것(WK-01, WK-09의 사람이 고친 생성 파일, WK-10)은 확인받고 처리한다. WK-01은 고치지 않고 확인만 받는다.
3. **사람 판단 항목을 읽는다.** 명령이 못 하는 다섯 가지를 위키 페이지를 읽어서 판단한다: 모순, 해소분 하류 반영, 링크 없는 언급, 데이터 공백, stale 정보. 정의는 `wiki-rules.md` "lint"다. 모순은 `open-questions.md`에 등록한다(`wiki-rules.md` "open-questions").
4. **보고서를 쓴다.** `wiki/synthesis/lint-YYYY-MM-DD.md`에 템플릿 `synthesis-lint.md`로 쓴다. 같은 날 두 번째 점검이면 그 파일에 `# N차 점검` 절로 덧붙인다. 템플릿의 절은 모두 남기고 해당 없는 절에는 "없음"을 적는다(`wiki-rules.md` "페이지 템플릿 공통 규약"). 보고서는 고아 검사 대상에서 빠지므로 다른 페이지가 링크하지 않아도 된다.
5. **log를 남긴다.** `wiki/log.md`에 `## [YYYY-MM-DD] lint | 점검 완료, N건 발견` 한 줄을 덧붙인다(`wiki-rules.md` "index와 log").
6. **lint를 한 번 더 돈다.** 보고서와 수정이 새 오류를 만들지 않았는지 `screen-spec lint`로 확인한다. 오류가 0이 될 때까지 고친다. WK-01은 예외다(아래 "지키는 것").
7. **보고한다.** 고친 것, 사용자 확인이 필요한 것, 권하는 것을 나눠 알린다.

## 지키는 것

- `raw/`는 읽기만 한다. 원본은 고칠 수 없는 기록이므로, `raw/`와 어긋난 원인이 원본이면 고치지 않고 보고한다.
- 위키 링크는 `[[파일명]]`만 쓴다. 경로나 폴더 접두사를 붙이면 파일을 옮길 때 링크가 깨진다(`wiki-rules.md` "공통 규칙" 2).
- 생성 파일(`wiki/conventions.md`, `wiki/CLAUDE.md`, `wiki/templates/`)은 고치지 않는다. `screen-spec sync`가 만들고 갱신하는 파일이라 손으로 고치면 sync가 거부하고 WK-09가 남는다. 프로젝트 내용은 `wiki/conventions.local.md`, `wiki/templates.local/`에 둔다.
- WK-01(민감 패턴)은 고치지 않는다. 무엇을 지우고 가릴지는 사용자만 정할 수 있고, 커밋하면 되돌리기 어렵기 때문이다. 파일과 줄을 사용자에게 보고하고 처리 방법(삭제, 마스킹, `personal-private` 이동)을 확인받는다. 처리 전에는 커밋하지 않는다.
