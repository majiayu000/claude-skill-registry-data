---
name: query
description: Use when the user asks a question answered from the wiki, or asks for a comparison, analysis, or presentation material based on wiki contents. Keywords - 위키 기반 질문, 위키에서 찾아줘, 비교, 분석, 발표 자료, 슬라이드.
---

# 위키 query

## 목적

답이 어디에 기대고 무엇이 아직 정해지지 않았는지 드러나야 사용자가 그 답을 믿을 수 있다. 그래서 이 스킬은 근거 페이지를 달고, 미결에 걸린 결론은 조건부라고 밝히고, 위키에 없는 내용은 없다고 말한다.

이 스킬은 위키를 근거로 질문에 답한다. 절차의 본문은 `wiki-rules.md` "query"다. 이 문서는 그것을 어떻게 쓰는지만 적는다.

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

1. `wiki-rules.md` "query"의 1~4단계를 따른다. 근거는 `wiki-rules.md` "근거 우선순위" 순서로 읽는다. `wiki/index.md`로 관련 페이지를 찾고, 개념과 엔티티를 읽은 뒤 필요할 때만 sources를 본다. `wiki/synthesis/open-questions.md`도 읽는다. 답이 기대는 사실에 걸린 미결이 여기에 모여 있다.
2. **미결을 판정한다.** 부정 매칭으로 판정한다. 상태 값이 다양해도 닫힌 것만 가려내면 열린 것을 빠뜨리지 않기 때문이다. `[[open-questions]]` 항목의 `- **상태**:` 값이 `해소됨`으로 시작하지 않는 항목은 모두 미결이다. `미해결`이라는 문자열로만 찾으면 다른 표기의 미결을 놓친다. 상태 칸에 괄호로 남은 내용이 있어도 `해소됨`으로 시작하지 않으면 미결이다. 현행 판본과 미결 판정의 정의는 `wiki/conventions.md`를 따른다.
3. **조건부로 답한다.** 답이 기대는 사실에 미결이 걸려 있으면 결론을 조건부라고 밝히고, 어느 미결 항목이 걸렸는지 적는다. 그 미결이 상충 항목이면 표기는 `wiki-rules.md` "query" 4단계를 따른다. 대체된 판본(`🔁`)과 ⚠️가 붙은 조항은 이미 바뀌었거나 상충하므로 현행 근거가 아니다.
4. **근거를 단다.** 답에 근거 페이지를 `[[파일명]]` 링크로 단다. 위키에 없는 내용은 없다고 말한다. 추측으로 채우면 사용자가 그것을 위키의 근거로 믿는다.
5. **저장할지 판단한다.** 다시 쓸 가치가 있는 분석과 비교만 `wiki/synthesis/<주제>.md`에 템플릿 `synthesis-analysis.md`로 저장한다. 한 번 답하고 끝나는 질문은 저장하지 않는다. 쓸모없는 페이지가 쌓이면 찾기 어려워진다. `wiki/overview.md`를 고칠지도 판단한다.
6. **기록한다.** `wiki-rules.md` "query"의 log 한 줄을 덧붙인다. 저장하지 않아도 log는 남긴다. `wiki/index.md`는 페이지를 저장했을 때만 고친다.
7. **lint를 돈다.** 파일을 하나라도 바꿨으면(`wiki/log.md` 포함) `screen-spec lint`로 오류 0까지 고친다(`wiki-rules.md` "공통 규칙" 5). 6단계에서 log를 늘 남기므로 query는 매번 lint를 돈다. WK-01은 예외다(아래 "지키는 것").

## 지키는 것

- `raw/`는 읽기만 한다. 원본은 고칠 수 없는 기록이기 때문이다.
- 위키 링크는 `[[파일명]]`만 쓴다. 경로나 폴더 접두사를 붙이면 파일을 옮길 때 링크가 깨진다(`wiki-rules.md` "공통 규칙" 2).
- 생성 파일(`wiki/conventions.md`, `wiki/CLAUDE.md`, `wiki/templates/`)은 고치지 않는다. `screen-spec sync`가 만들고 갱신하는 파일이라 손으로 고치면 sync가 거부하고 WK-09가 남는다. 프로젝트 내용은 `wiki/conventions.local.md`, `wiki/templates.local/`에 둔다.
- WK-01(민감 패턴)은 고치지 않는다. 무엇을 지우고 가릴지는 사용자만 정할 수 있고, 커밋하면 되돌리기 어렵기 때문이다. 파일과 줄을 사용자에게 보고하고 처리 방법(삭제, 마스킹, `personal-private` 이동)을 확인받는다. 처리 전에는 커밋하지 않는다.
