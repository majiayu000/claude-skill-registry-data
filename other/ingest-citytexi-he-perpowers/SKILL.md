---
name: ingest
description: Use when the user asks to organize a source document into the wiki, or gives a path under raw/ to process. Keywords - ingest, 위키에 정리, 소스 추가, 배치로, 한꺼번에 정리, raw 문서 정리.
---

# 위키 ingest

## 목적

위키는 `raw/` 원본을 근거로 질문에 답하는 곳이다. 원본은 고칠 수 없는 기록이라 이 스킬은 읽기만 한다. 원본끼리 상충하거나 정해지지 않은 것은 숨기지 않고 `open-questions.md`에 남긴다. 그래야 위키에 묻는 사람이 그 답이 어디에 기대고 무엇이 열려 있는지 알 수 있다.

이 스킬은 `raw/`의 원본을 `wiki/`에 정리한다. 절차의 본문은 `wiki-rules.md` "ingest"다. 이 문서는 그것을 어떻게 쓰는지만 적는다.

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

1. **모드를 정한다.** 대상이 하나면 단일 모드, 여럿이거나 사용자가 "배치로", "한꺼번에"라고 하면 배치 모드다. 배치 모드의 규칙은 `wiki-rules.md` "배치"다. 분석은 모든 원본에 한다. 분석을 건너뛰면 상충과 미결이 위키에 남지 않기 때문이다. 배치에서 생략하는 것은 사용자와의 논의뿐이다.
2. **이미 정리된 원본인지 본다.** 같은 stem의 `wiki/sources/<stem>.md`가 있으면 이미 정리된 원본이다. 새 페이지와 새 미결 항목을 만들지 않고 기존 sources 페이지, 개념 페이지, `open-questions.md` 항목을 갱신한다. 같은 원본의 내용이 위키에 둘로 갈라지지 않게 하기 위해서다. 원본이 그대로면 바꿀 것이 없다고 보고한다.
3. **분석한다.** 파일을 쓰기 전에 `wiki-rules.md` "ingest"의 2단계 항목을 글로 정리한다. 엔티티와 개념 후보는 `wiki-rules.md` "페이지 생성 기준"으로 거르고, 페이지 이름은 `wiki-rules.md` "파일명"으로 정한다. 단일 모드면 정리한 것을 사용자와 논의한 뒤 생성한다.
4. **생성한다.** `wiki-rules.md` "ingest"의 3~8단계를 따른다. 판본 상태는 `wiki-rules.md` "판본 상태 작업"을 따른다. 이미지가 있으면 `wiki-rules.md` "이미지"를 따른다.
5. **끝낸다.** 화면 기획 문서를 처리했으면 `screen-spec map`을 실행한다. 지도 페이지 `wiki/화면-지도.md`는 손으로 고치지 않는다. 그다음 `screen-spec lint`를 실행해 오류가 0이 될 때까지 고친다. WK-01은 예외다(아래 "지키는 것"). 이번 대상이 아닌 원본의 WK-06은 `wiki-rules.md` "ingest" 10단계를 따른다. `wiki/index.md`와 `wiki/log.md`가 갱신됐는지 확인한다.

## 화면 기획 문서

원본의 프론트매터가 `type: screen-spec`이면 `wiki-rules.md` "화면 기획 문서"가 더하는 일을 한다. 기획 문서의 "미확정 사항"은 `wiki-rules.md` "미확정 항목"의 형식과 갱신 규칙으로 `open-questions.md`에 반영한다.

- 분석 단계에서 정책 원본 같은 다른 계열과의 대체 관계를 검토한다. 명시 필드가 근거다. 관계가 없으면 없다고 분석에 적는다.
- 다른 페이지와 상충하는 서술을 찾으면 미확정 항목이 아니라 상충 항목으로 등록하고, 해당 절에 ⚠️ 마커를 단다(`wiki-rules.md` "open-questions", `wiki-rules.md` "페이지 템플릿 공통 규약").
- 화면 모델(`.screen.yaml`)은 sources 페이지를 만들지 않는다.
- `/screen-spec:brainstorm`은 `screen-spec save` 뒤 이 스킬 절차로 새 기획 문서를 정리한다. 이때도 단일 모드다.

## 설정에 따라 적용하는 것

- `wiki.mask_names`가 켜졌으면 원문의 실명을 역할 코드로 바꿔 적고, 매핑은 `wiki/personal-private/`에만 둔다.
- `wiki.private_pages`가 켜졌으면 개인정보가 담긴 페이지를 `wiki/personal-private/`에만 만든다. 쓰기 전에 그 폴더가 git에서 무시되는지 확인한다.
- 둘 다 꺼졌으면 개인정보를 위키에 옮기지 않는다. 가려 줄 장치가 없는 위키에 개인정보가 들어가면 그대로 노출되기 때문이다. 필요하면 사용자에게 처리 방법을 묻는다.

## 끝내는 조건

- 대상 원본마다 `wiki/sources/<stem>.md`가 있다.
- `screen-spec lint` 출력의 둘째 칸에 `오류`가 없다. 남는 오류는 WK-01과 이번 대상이 아닌 원본의 WK-06뿐이며, 둘 다 보고한 상태다. WK-06은 `wiki-rules.md` "ingest" 10단계를, WK-01은 확인까지 받는 `wiki-rules.md` "공통 규칙" 5를 따른다.
- `wiki/index.md`와 `wiki/log.md`에 이번 작업이 반영됐다.
- 화면 기획 문서를 처리했으면 `screen-spec map`을 실행했다(`wiki/화면-지도.md`는 손으로 고치지 않는다).
- 배치 모드면 끝에 한 번에 보고한다: "소스 N개 처리, 페이지 M개 생성·갱신, 모순 K건". 모순 건은 등록한 `open-questions.md` 항목을 함께 든다.

## 지키는 것

- `raw/`는 읽기만 한다. 원본은 고칠 수 없는 기록이므로 이름 정리, 프론트매터 추가, 줄 끝 변환도 하지 않는다. 고치면 그 기록을 근거로 한 위키가 어긋난다.
- 위키 링크는 `[[파일명]]`만 쓴다. 경로나 폴더 접두사를 붙이면 파일을 옮길 때 링크가 깨진다(`wiki-rules.md` "공통 규칙" 2).
- 생성 파일(`wiki/conventions.md`, `wiki/CLAUDE.md`, `wiki/templates/`)은 고치지 않는다. `screen-spec sync`가 만들고 갱신하는 파일이라 손으로 고치면 sync가 거부하고 WK-09가 남는다. 프로젝트 내용은 `wiki/conventions.local.md`, `wiki/templates.local/`에 둔다.
- WK-01(민감 패턴)은 고치지 않는다. 무엇을 지우고 가릴지는 사용자만 정할 수 있고, 커밋하면 되돌리기 어렵기 때문이다. 파일과 줄을 사용자에게 보고하고 처리 방법(삭제, 마스킹, `personal-private` 이동)을 확인받는다. 처리 전에는 커밋하지 않는다.
