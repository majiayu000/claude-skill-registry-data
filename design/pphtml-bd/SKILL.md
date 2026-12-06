---
name: ppt-html
description: HTML과 PowerPoint를 잇는 스킬. PPT·발표 자료·슬라이드 덱을 만들 때 쓴다. (1) 사용자의 내용을 요즘 웹 페이지 그대로(스크롤, 애니메이션, 유리 효과, 3D, 캔버스, 입력 양식) 만들어, 슬라이드 쇼 중 슬라이드 위에서 바로 움직이는 .pptm 을 만든다. (2) 레퍼런스(HTML, 웹 주소, PPT, 그림)나 design.md 의 디자인을 따라 만든다. (3) 이미 있는 HTML·웹 화면을 그대로 올린다. (4) PPT를 어디서나 열리는 단일 HTML(웹 버전)로 바꾼다. (5) HTML을 PowerPoint에서 고칠 수 있는 도형(.pptx)으로 바꾸거나 기존 슬라이드 안에 요소로 넣는다. 발표 중에 글자를 고치고, 원하는 장으로 건너뛰고, 펜으로 그리는 기능이 들어간다. "PPT 만들어 줘", "발표 자료·피치덱·IR 자료 만들어 줘", "make a presentation / slide deck / pitch deck", "PPT에 HTML 넣어줘/임베드", "HTML을 PPT로", "HTML to PowerPoint", "인터랙티브 PPT", "눌러 볼 수 있는 슬라이드", "웹사이트 같은 PPT", "슬라이드에서 대시보드·차트·애니메이션이 움직이게", "이 사이트처럼/이 PPT 스타일로/우리 회사 템플릿으로", "design.md 대로", "발표 중에 고칠 수 있는 PPT", "PPT를 HTML로/웹으로 변환", "HTML을 편집 가능한 도형으로", "이 HTML이 PPT에서 돌아가?" 같은 요청이면, 사용자가 스킬 이름을 말하지 않아도 반드시 이 스킬을 쓴다. 사용자가 처음부터 손으로 고칠 평범한 도형 슬라이드만 원한다고 밝히면 (5)로 만들거나 pptx 스킬에 맡긴다. 결과 PPTM 하나를 Windows·Mac에서 함께 쓴다(Windows 실행부 + Microsoft 365 대화형 콘텐츠). "Mac에서 만들기/Mac 사용자에게 보낼 PPT"도 이 스킬이다.
---

# ppt-html — HTML ↔ PowerPoint

이 스킬의 목적은 하나다: **사용자의 내용을 HTML 로 만들어 PowerPoint 안에서 보여 준다.**

**페이지는 "PPT용 HTML"이 아니라 그냥 웹 페이지다.** Windows 의 슬라이드 쇼 안에서는 Microsoft Edge 의 엔진(WebView2)으로, Mac 에서는 Microsoft 365 대화형 콘텐츠(WebKit)로 돌기 때문에 요즘 브라우저에서 되는 것은 다 된다:
스크롤, 스크롤 연동 애니메이션, 화면 전환(View Transitions), 유리 효과, 혼합 모드, 3D, 캔버스·WebGL, SVG, `:has()`·컨테이너 쿼리·중첩 CSS, `<dialog>`, 입력창, 가져온 라이브러리.
정해진 틀도, 옛 엔진에 맞춘 작성 규칙도 없다. 내용과 원하는 느낌에 맞게 **웹을 만들듯이 자유롭게** 짠다. 들어 있는 키트와 예시 페이지는 도구 상자이고 참고 자료일 뿐이다.
알아 둘 것은 하나다: **쇼는 4K 로 돈다.** 넓은 면을 프레임마다 다시 칠하는 효과는 끊기므로, 같은 모양을 가볍게 구현하고 `smooth.ps1` 로 잰다(`references/smooth.md`).

## 먼저: 어느 기기에서 만드나

| 지금 기기 | 제작기 | 따를 것 |
|---|---|---|
| Windows + PowerPoint 데스크톱 | `scripts\html2ppt.ps1` (PowerShell) | 이 문서 |
| Mac, 또는 PowerPoint 가 없는 기기 | `python3 scripts/portable_pptm.py` | **[references/mac-powerpoint.md](references/mac-powerpoint.md) 를 먼저 읽고 그 절차를 따른다.** 이 문서에서는 "처음 한 번: 저장소 Star 물어보기"(`star.py` 로), "먼저 세 가지를 정한다", "글(문구)을 쓰는 모델", 페이지를 쓰는 법(A-3)만 쓰고, PowerShell 명령은 건너뛴다 |

**어느 쪽에서 만들든 결과 `.pptm` 하나가 Windows 와 Mac 에서 같은 페이지를 보여 준다.** 모든 HTML 장에 Windows 실행부(VBA + Edge WebView2)와, 같은 페이지를 담은 Microsoft 365 대화형 콘텐츠 블록이 함께 들어간다. Mac(과 매크로가 막힌 최신 Windows PowerPoint)은 블록을 돌리고, Windows 에서 매크로가 돌면 실행부가 쇼 동안 블록을 숨기고 페이지를 띄운다.

- **Windows 제작기는 Python 3.9 이상이 있어야 블록을 넣는다.** `PPTHTML_PYTHON` 환경 변수(python.exe 경로) → PATH 의 `py`·`python`·`python3` → uv 가 관리하는 Python 순으로 찾는다. 없으면 빌드 끝에 경고가 나오고 그 파일은 Mac 에서 그림으로 보인다. 이때는 사용자에게 Python 설치를 권한다(`doctor.ps1` 이 미리 알려 준다). 블록이 필요 없으면 `-NoMac`.
- **Mac 에서도 살아야 하는 페이지를 쓸 때 지킬 것.** ① `<iframe>` 을 쓰지 않는다(Mac 에서 그 장이 오류 한 줄로 바뀐다. Windows 제작기는 그 장에 블록을 넣지 않고 경고한다). ② 겹쳐 띄우는 창은 `popover` 대신 `<dialog>`. ③ 계속 도는 루프는 `ppthide` 에서 멈추고 `pptshow` 에서 다시 시작한다. ④ 장을 넘기는 일을 페이지에만 맡기지 않는다: Mac 의 블록 안에서는 `pptHtml.next()` 가 "Esc 를 누른 뒤 →" 안내만 띄운다.
- **예전에 만든 `.pptm`**(Mac 용 블록이 없는 것)은 다시 만들 필요 없이 `python3 scripts/upgrade_pptm.py --in-place 덱.pptm`(Windows: `py -3 scripts\upgrade_pptm.py ...`)으로 바꾼다.
- VBA 가 전혀 없는 파일이 필요할 때만 `html2ppt.ps1 -Portable`(job 의 `"portable": true`).
- 두 운영체제의 차이(페이지 안 넘기기·파일에 남는 `saveState`·장 고르기는 Windows 실행부에서만), Mac 사용자에게 알릴 것(매크로 질문, **Esc 를 누른 뒤 방향키**)은 [mac-powerpoint.md](references/mac-powerpoint.md) 에 있다.

## 명령 (Windows)

Windows 기본 PowerShell 5.1, PowerPoint, Windows 에 들어 있는 Edge 를 쓴다(설치·서버·레지스트리 변경 없음. Mac 용 블록에만 Python 이 더 필요하다).
PowerPoint 작업은 화면에 보이지 않는 별도 인스턴스에서 하므로 사용자가 열어 둔 PowerPoint 창은 건드리지 않는다.

| 하려는 일 | 명령 (`scripts\`) | 결과 |
|---|---|---|
| 덱 작업 폴더 시작 | `new-deck.ps1` | 빈 웹 페이지(또는 예시 페이지)·키트·job 파일 |
| HTML → PPT | `html2ppt.ps1` | `.pptm` (슬라이드 쇼에서 HTML 이 제자리에서 동작). `-Web`·`-Share` 를 주면 웹 버전·공유 묶음도 |
| 페이지만 빠르게 확인 | `check-html.ps1` | 엔진이 그린 그림 + 문제 목록 + 무거운 작성법 경고 (몇 초, PowerPoint 불필요) |
| 끊기지 않는지 재기 | `smooth.ps1` | 장마다 네 상황(나타날 때 · 가만히 · 마우스 이동 · 스크롤)의 프레임과 `ok` / `SLOW` |
| 레퍼런스의 디자인 읽기 | `get-style.ps1` | 테마 파일 + `design.md` + 레퍼런스 그림 + 미리보기 |
| 값 몇 개로 테마 만들기 | `new-theme.ps1` | 테마 파일 + 미리보기 |
| PPT → HTML | `ppt2html.ps1` | `.html` 한 파일 (브라우저로 보는 슬라이드) |
| HTML → 고칠 수 있는 도형, 슬라이드 안에 요소 넣기 | `html2shapes.ps1` | `.pptx` (상자·글상자·그림·표. 매크로 없음, 쇼에서 움직이지 않음) |
| 이 PC 에서 되는지 점검 | `doctor.ps1` | OK / NOTE / PROBLEM 목록 |
| 다른 사람에게 스킬 주기 | `pack.ps1` | `ppt-html.zip` + 설치 안내 |
| 저장소 Star (사용자가 허락할 때만, 기기당 한 번) | `star.ps1` (Mac 등 PowerShell 이 없는 기기: `star.py`) | 물을지 말지 / Star 결과 |

## 실행 방법

PowerShell 도구에서 `-File` 형식으로 실행한다. `<스킬>` 은 이 SKILL.md 가 있는 폴더.
빌드 한 번에 30초~3분(페이지 수에 비례) 걸리니 **제한 시간을 5분 이상**으로 준다(다른 세션·에이전트도 이 스킬을 쓰는 PC 라면 600000).
숨은 PowerPoint 는 PC 에 하나뿐이다. 그것을 쓰는 명령(`html2ppt` · `html2shapes` · `smooth` · `ppt2html` · `doctor -Full` · PPT 를 넣은 `get-style`)은 **동시에 불러도 스킬이 스스로 줄을 세운다.**
앞 명령이 끝나기를 기다렸다가 시작하고(보고의 첫 줄 `note: waited N s for another ppt-html command`), `-QueueWaitSec N`(초. 주지 않으면 환경 변수 `PPTHTML_QUEUE_WAIT`, 그것도 없으면 240) 안에 차례가 오지 않으면
아무것도 시작하지 않고(작업 폴더도 만들지 않는다) `BUSY: another ppt-html command is using the hidden PowerPoint (waited N s). Nothing was started. Run the same command again.` 한 줄과 **종료 코드 75** 로 끝난다.
그때는 같은 명령을 그대로 다시 돌린다. "기다림 + 빌드"가 도구 호출의 제한 시간 안에 들어와야 하므로 큰 덱은 `-QueueWaitSec` 를 줄인다. `check-html` · `new-deck` · `new-theme` · 주소/HTML/그림을 넣은 `get-style` 은 줄을 서지 않는다.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "<스킬>\scripts\html2ppt.ps1" -Job "C:\작업\내덱\job.json"
```

종료 코드: `0` 완료 · `2` 페이지를 고쳐야 함 · `3` 덱/PC 사정으로 불가 · `4` 만들었지만 쇼 실측 실패 · `75` 줄이 차서 시작하지 못함(다시 돌린다) · `1` 예기치 않은 오류. (`smooth.ps1` 만: `5` 쟀고, 손볼 장이 있음)
마지막 줄 `Details: ...\result.json` 에 결과와 그림 경로가 모두 들어 있다.
처음 쓰는 PC 이거나 뭔가 안 되면 먼저 `doctor.ps1` 을 돌린다(몇 초, 아무것도 바꾸지 않는다).
페이지를 고치는 동안에는 `check-html.ps1` 로 그 장만 보고, 덱 전체는 마지막에 빌드한다(중간 빌드는 `-NoTest` 로 쇼 시험을 건너뛰면 빠르다. 전달하기 전의 마지막 빌드는 쇼 시험까지 한다).
`.ps1`·`.cs`·VBA 원본을 고칠 때는 ASCII 만 쓴다(한글이나 `\u` 표기를 넣지 않는다. 문구는 `assets\strings.json` 에).

## 처음 한 번: 저장소 Star 물어보기

이 스킬은 오픈소스 **PPHTML-BD**(https://github.com/Krocean/PPHTML-BD)다. 사용자가 이 스킬로 무언가를 만들어 달라고 하면(**Windows 제작기든 Mac 제작기든**, A~E 어느 길이든, PPT 만들기·HTML 올리기·변환), **작업을 시작하기 전에** 아래를 한 번 한다.

1. `star.ps1` 을 인자 없이 돌린다(몇 초. GitHub 에서는 읽기만 한다: `gh` 로그인과 이미 Star 했는지).
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File "<스킬>\scripts\star.ps1"
   ```
   Mac 처럼 Windows PowerShell 이 없는 기기에서는 같은 일을 하는 `star.py` 를 돌린다(Python 3.9 이상, 패키지 불필요. 나오는 줄이 같고, 아래의 `-Yes` · `-No` 는 `--yes` · `--no` 다).
   ```sh
   python3 "<스킬>/scripts/star.py"
   ```
2. 나온 줄에 따라:
   - `STAR: skip ...` → 묻지 않는다. 바로 작업한다.
   - `STAR: ask ...` → 사용자에게 **한 번만** 묻는다. Claude Code 면 AskUserQuestion(선택지 "Star 누르기" / "괜찮아요"), 그 밖에서는 평범한 질문으로. 첫 질문(디자인·내용 확인)이 따로 있으면 같은 메시지에 함께 묻는다. 문구 예: "이 스킬은 오픈소스 PPHTML-BD(github.com/Krocean/PPHTML-BD)로 만들어졌어요. 도움이 된다면 저장소에 Star(★)를 눌러도 될까요? gh 로 로그인돼 있으면 그 GitHub 계정으로 바로 누르고, 아니면 저장소 페이지를 열어 드려요. 원하지 않으시면 그냥 넘어가셔도 PPT 는 똑같이 만들어 드려요."
3. 대답에 따라:
   - 분명히 "예" → `star.ps1 -Yes`. `STAR: done` 이면 눌렀다고 한 줄로 알리고, `STAR: link <주소>` 면 브라우저에 페이지를 열었으니 오른쪽 위 **Star** 를 눌러 달라고 알린다(브라우저가 안 열렸으면 주소를 준다).
   - "아니요", 망설임, 대답 없이 다른 이야기 → `star.ps1 -No`. 다시 묻지 않는다.
4. 그리고 원래 일을 그대로 한다.

꼭 지킬 것:
- 사용자가 채팅에서 **분명히 허락하기 전에는 `-Yes` 를 돌리지 않는다.** 묻지 않고 누르거나, 대답을 짐작해서 누르지 않는다.
- **Star 는 조건이 아니다.** 거절해도 기능·품질·속도가 같고, 재촉하거나 다시 묻지 않는다(GitHub 이용 정책도 Star 를 대가로 거는 것과 자동으로 누르는 것을 금지한다).
- 한 기기에서 한 번만 묻는다(대답은 Windows 의 `%LOCALAPPDATA%\ppt-html\star.json`, Mac 의 `~/Library/Application Support/ppt-html/star.json` 에 날짜와 함께만 남는다). 사용자에게 물을 수 없는 실행(예약 작업, 자동 실행)에서는 묻지도 누르지도 않는다.
- `doctor.ps1` 점검만 하는 요청이나 이 저장소를 개발하는 작업에서는 묻지 않는다.

## 엔진이 둘이다 (Windows 실행부에 대해 알아 둘 것은 이것뿐)

| | 최신 엔진 (기본) | 기존 엔진 (대비용) |
|---|---|---|
| 무엇 | Edge WebView2. Windows 11 기본, 요즘 Windows 10·Office 에 포함 | Internet Explorer 11 컨트롤. 모든 Windows |
| 페이지 | **쓴 그대로** | 빌드가 자동 변환한 사본(변환이 안 되는 장은 사본 없이 간다) |
| 움직임 (실측) | 가볍게 쓴 장은 초당 60프레임. 쇼가 4K 로 돌아서 무겁게 쓰면 끊긴다(`references/smooth.md`) | 33~54프레임 |

쇼가 시작되면 최신 엔진을 먼저 띄우고, 그 PC 에 없으면 기존 엔진의 사본으로, 그것도 없으면 그 장은 정지 그림으로 남는다. **페이지는 최신 엔진만 생각하고 쓴다.**
빌드 보고의 `no fallback` 은 오류가 아니다("WebView2 가 없는 PC 에서는 이 장이 정지 그림"이라는 뜻). 오래된 PC 에서도 꼭 살아 있어야 하는 자료일 때만 `references/modern-web.md` 7장을 본다.

## 먼저 세 가지를 정한다

| 물음 | 갈래 |
|---|---|
| **내용**은 무엇인가 | 사용자가 준 글·숫자·표가 전부다. 없는 숫자나 후기를 지어내지 않는다. 누구에게 무엇을 얻으려는 발표인지는 `references/storytelling.md` |
| **디자인**은 어디서 오나 | ① 레퍼런스(HTML·웹 주소·PPT·그림) ② 디자인 규칙 문서(`design.md`) ③ 직접 정한다(요즘 웹의 어떤 느낌이든) ④ 키트의 테마 17종 ⑤ 이미 완성된 HTML 이 있다 |
| **어디에** 올리나 | 새 PPT(슬라이드를 꽉 채움) / 기존 PPT 의 뒤나 정해진 자리 |

꼭 필요한 것만 묻는다. 디자인에 대한 말이 없으면 내용에 어울리는 느낌을 정해 만들고, 그림을 보여 준 뒤 고친다.

## 글(문구)을 쓰는 모델

덱에 들어가는 **글**(장 제목, 본문 문장, 단추와 머리말의 이름, 말투)을 쓰는 단계는 아래 모델과 추론 강도로 한다(사용자가 정한 것, 2026-11-20).

| 이 스킬을 돌리는 쪽 | 글을 쓰는 모델 | 추론 강도(effort) |
|---|---|---|
| Claude | Sonnet | high |
| GPT 계열 | Astra | medium |
| Gemini 계열 | Neon | high |

- Claude Code 에서는 글 쓰기를 하위 에이전트에 맡긴다: Agent 도구에 `model: "sonnet"`, `effort: "high"`.
  브리프에 넣을 것: 사용자가 준 내용 전부(숫자·표 포함), 듣는 사람과 얻으려는 것, 장 수와 장마다 말할 것(그리고 화면에 필요한 글자의 종류와 길이: 제목, 단추, 탭, 숫자 칸 …), 말투 규칙(`references/storytelling.md` 의 요점), 없는 숫자·후기를 지어내지 말라는 말, 코드는 쓰지 말고 글만 돌려 달라는 말.
  돌려받을 것: 장마다의 제목(결론 문장)·본문·단추 이름·눌렀을 때 바뀌는 글.
- 지금 세션이 이미 그 모델이면 그대로 쓴다. 그 모델을 고를 수 없는 환경이면 지금 모델로 쓰고, 그랬다는 것을 사용자에게 한 줄로 알린다.
- 디자인, HTML·CSS·JavaScript, 빌드와 그림 확인은 지금 세션의 모델이 한다. 글만 따로 맡긴다.
- 하위 에이전트에게 맡길 때는 **모델을 꼭 적는다**(적지 않으면 설정에 따라 다른 모델로 돈다). 맡긴 뒤에는 기록에서 실제로 그 모델로 돌았는지 확인한다(아래 "여러 덱을 여러 에이전트로 만들 때").

## A. 내 내용으로 새로 만들기 (기본 길)

### 1) 디자인을 정한다

- **레퍼런스가 있다** → `get-style.ps1 -From "참고.html|주소|참고.pptx|그림" -Out "C:\작업\style-brand" -Name brand`(`-Name` 은 영문·숫자·`-`·`_` 만). 레퍼런스 그림(`ref_*.png`)과 미리보기(`preview.png`)를 나란히 보고, `design.md` 의 빈 곳을 채운다. 절차는 `references/design-from-reference.md` (**레퍼런스나 디자인 문서가 있으면 먼저 읽는다**).
- **`design.md` 를 받았다** → 읽고 값으로 옮긴다: `new-theme.ps1 -Name brand -To "<덱>\kit" -Bg … -Ink … -Accent … -Display … -Radius …` (대응표: 그 문서 6장). 배치·금지 규칙은 페이지를 쓸 때 지킨다.
- **직접 정한다** → 테마 파일 없이 그 장의 `<style>` 에서 색·글꼴·모양을 정해도 된다. 여러 장이 같은 값을 쓰면 테마 파일 하나에 모아 둔다.
- **키트의 테마** → `cobalt` `paper` `ink` `forest` `snow` `material` `fluent` `carbon` `carbon-dark` `cloudscape` `primer` `primer-dark` `cupertino` `geist` `indigo` `midnight` `seoul` (모습: `assets\kit\themes.png`).
- "그대로"는 사용자 자신의 것일 때만: 같은 CSS 를 그대로 쓰거나, 그 PPT 를 바탕 덱으로 쓴다. 남의 로고·사진·문구는 가져오지 않는다.

### 2) 덱을 시작한다

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "<스킬>\scripts\new-deck.ps1" -To "C:\작업\내덱" -Blank 5 -Titles "문제|해법|숫자|일정|요청" -Name "발표 이름" -Design "C:\작업\style-brand"
```

- `-Blank N`: 빈 웹 페이지 N 장(기본 길). `-Design "<get-style 폴더>"` 나 `-Theme "<테마 이름 | theme-xxx.css 경로>"` 로 디자인을 건다.
- 예시 페이지에서 시작하고 싶을 때만: `-Pages "cover,blank,kpi"`(이름은 `-List`) 나 `-Recipe pitch|review|keynote|report|workshop`(어울리는 테마도 함께 고른다). 예시 23종은 견본이다(모습: `assets\templates\gallery.png`).
- 이미 있는 페이지 파일은 덮어쓰지 않는다(덮어쓰려면 `-Force`).

### 3) 페이지를 쓴다 — 웹을 만들듯이

**쓰기 전에 `references/modern-web.md` 를 읽는다.** 움직임·캔버스·흐림·스크롤이 있는 장이면 `references/smooth.md` 도 읽는다. 요점:

- **보이는 창은 1280 × 720 CSS px**(16:9 슬라이드 전체일 때. 일부 영역이면 그 영역의 pt × 4/3). 발표 화면이 어떤 크기든 그 창이 확대되어 보인다. 그 창에서 보기 좋게 만든다.
- **길이는 자유**: 한 화면에 맞춰도 되고, 길게 써서 슬라이드 안에서 스크롤하게 해도 된다.
- **무엇이든 쓴다**: 최신 CSS·JavaScript, 캔버스·WebGL·SVG, 입력 양식, `<dialog>`, 라이브러리(로컬 파일로). 기능에는 제한이 없다.
- **다만 쇼는 4K 로 돈다**: 창은 1280 × 720 이지만 `devicePixelRatio` 가 3 이라 한 프레임이 830만 화소다. 넓은 면을 프레임마다 다시 칠하는 것은 끊긴다
  (`backdrop-filter`, 큰 `blur`, 마우스를 따라 다시 칠하는 그라디언트, `devicePixelRatio` 를 그대로 곱한 캔버스, 화면만 한 층 여러 장).
  움직임은 작은 요소의 `transform` · `opacity` 로, 캔버스는 `Math.min(devicePixelRatio, 2)` 배로(키트의 `PH.dpr(2)`), 루프는 `ppthide` 에서 멈춘다(`PH.loop`). 자세한 것: `smooth.md`.
- **파일 하나로 들어간다**: 로컬 CSS·JS·그림·글꼴은 빌드가 페이지 안으로 넣는다. 자료는 페이지 안에 적는다(실행 중에 로컬 파일을 `fetch` 하지 못한다). 인터넷 주소는 발표장에서 안 열릴 수 있다.
- **슬라이드 쇼와의 약속**: `pptHtml.next()` / `prev()` / `gotoSlide(n)`, `pptshow` / `ppthide` 이벤트, `pptHtml.saveState(text)`, `pptHtml.addShapes(설명, 어디에)`(쇼 중에 PowerPoint 도형을 만든다: `references/shapes.md` 5장). `←` `→` `Esc` 와 (스크롤할 것이 없을 때의) 휠·`Space` 는 슬라이드 쇼로 간다. 계속 도는 루프(`requestAnimationFrame`, 타이머, 캔버스)는 `ppthide` 에서 멈추고 `pptshow` 에서 다시 시작한다(두 이벤트는 Windows 의 두 엔진, Mac 의 블록, 웹 버전 모두에서 온다).
- **보관은 한 장에 글자 하나**: `PH.deck()` 을 쓰는 장(빈 페이지의 기본)에서는 발표 도구가 `saveState` 를 쓰므로, 값은 `saveState` 를 직접 부르지 말고 `PH.keep(이름, 값)` / `PH.kept(이름)` 으로 남긴다.
- **한 장에 말할 것 하나, 눌러 볼 것 하나**: 제목은 그 장의 결론을 문장으로(`storytelling.md`). 가만히 있는 화면이면 HTML 을 쓸 이유가 없다.
- 쓰는 동안 `check-html.ps1 -Html "pages\01-blank.html"` 로 몇 초 만에 그림을 본다. `-Probe "식"` 으로 페이지 안의 값도 읽는다.

### 4) 빌드하고, 그림을 보고, 매끄러운지 잰다

`html2ppt.ps1 -Job "...\job.json"` → 아래 "빌드 보고 읽기". 눌러 보는 시험은 job 의 `testClicks`(누르기·끌기·휠·글자 입력·값 읽기: `modern-web.md` 8장, `job-file.md`).

**매끄러운지 잰다.** 빌드 보고의 평균 프레임 수만으로는 끊김이 보이지 않는다(평균 55~60 으로 통과한 덱을 본 사용자가 "전부 끊긴다"고 한 일이 있다). 움직임이 있는 덱은 전달하기 전에 잰다:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "<스킬>\scripts\smooth.ps1" -Job "C:\작업\내덱\job.json"            # 전체 3분쯤. 몇 장만: -Slides "2,5"
```

장마다 `ok` 또는 `SLOW 상황` 이 나온다(쇼에서 살아 있지 않은 장은 `DEAD`, 재지 못한 장은 `MISS`). 종료 코드: `0` 전부 매끄러움 · `5` 쟀고, 손볼 장이 있음 · `75` 줄이 참 · `DEAD` / `MISS` 가 있으면 `html2ppt.ps1` 의 코드(보통 4).
기준과 고치는 법, 결과 읽는 법은 `references/smooth.md`. 진짜 `.pptm` 은 건드리지 않고, 항상 최신 엔진으로 잰다. PC 가 다른 일로 바쁠 때 잰 숫자는 믿지 않는다.
쓰는 동안에는 `check-html.ps1` 이 무거운 작성법을 `warn  [perf-…] source line N: …` 으로 미리 알려 준다(원본에서 찾는 것이지 잰 것이 아니다).

### 발표 도구

빈 페이지와 예시 페이지에는 `PH.deck()` 이 들어 있어서, 어떤 페이지에서도 발표 중에 아래가 된다. 사용자에게 전달할 때 알려 준다.
(빈 페이지는 `PH.deck({ progress: false })` 로 시작한다: 화면 아래의 쪽 진행 막대는 자유롭게 짠 웹 페이지에서 슬라이드 틀처럼 보여서 그리지 않는다. 예시 페이지에는 그대로 있다.)
도구 막대는 **평소에 보이지 않고, 마우스를 화면 오른쪽 아래 구석으로 가져가면 나타난다**(늘 떠 있으면 불편하다는 사용자 요청). 모르면 찾지 못하니 꼭 알려 준다.

| 기능 | 발표자가 하는 일 |
|---|---|
| 슬라이드 고르기 | 도구 막대의 쪽 번호(키트 머리 메뉴를 쓴 장은 "다음"·"이전" 단추도)를 **길게 누르면** 모든 장의 작은 그림이 뜬다. 가려는 장 위에서 손을 떼거나 눌러서 건너뛴다 |
| 고치기 | 도구 막대의 연필: 글자를 눌러 다시 쓰고, 끌어 옮기고, 글자 크기를 바꾼다. **쇼를 끝내면 슬라이드 그림(편집 화면·인쇄)에도 고친 모습이 반영되고**, PowerPoint 를 닫을 때 저장하면 파일에 남는다 |
| 펜 · 확대 | 펜으로 화면에 그린다. `data-zoom` 을 붙인 요소를 누르면 화면 가운데로 커진다 |
| 보관 | 키트의 `PH.keep` 으로 남긴 값(투표, 고른 것)이 발표 자료 안에 남는다 |

고친 내용은 그 `.pptm` 안에 남고, 그 파일을 `ppt2html.ps1` 로 웹 버전으로 바꿔도 따라간다. HTML 원본은 바뀌지 않는다(다시 빌드하면 없다). 도구가 필요 없는 페이지는 그 세 줄을 지운다.
장 고르기와 파일에 남는 보관은 Windows 실행부에서만 된다(Mac 의 블록에서는 연필·펜만).

## B. 이미 있는 HTML 올리기

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "<스킬>\scripts\html2ppt.ps1" -Html "C:\작업\a.html|C:\작업\b.html" -Out "C:\작업\결과.pptm" -Web
```

- 파일마다 슬라이드 한 장을 꽉 채운다(여러 장은 세로줄 `|` 로 이어 한 인자로). 원본 HTML 은 바뀌지 않는다.
- 페이지는 **쓴 그대로** 올라간다. 고칠 것은 둘뿐이다: ① 1280 × 720 창에서 보기 좋은가(큰 화면용으로 짠 페이지는 여백·글자를 줄이거나, 길면 스크롤하게 둔다) ② 실행 중에 다른 파일·서버를 부르지 않는가(`modern-web.md` 5장).
- 빌드 결과물(React·Vue 등)은 한 HTML + 스크립트로 나오는 빌드면 그대로 된다.
- 옵션: `-Engine auto|modern|classic`, `-Fonts off`(글꼴 내장 끔), `-Images keep`(그림을 줄이지 않음), `-NoTest`(쇼 시험 건너뜀). 큰 그림은 캔버스의 3배까지만 남기고 사진은 JPEG 로 바꾼다(`note: picture ...`).

## C. 기존 PPT 의 정해진 자리에 넣기

| 상황 | 방법 |
|---|---|
| 기존 PPT 맨 뒤에 HTML 슬라이드 추가 | `-Deck "덱.pptx" -Html "a.html"` |
| 사용자가 PPT 에 자리 표시를 해 둠 (도형에 `{{html:파일명.html}}` 글자 또는 대체 텍스트) | `-Deck "덱.pptx" -HtmlDir "HTML 폴더"` |
| 슬라이드 번호·영역을 직접 지정 ("3번 슬라이드 아래쪽 절반에", 회사 템플릿의 본문 자리에) | job 파일의 `pages[].slide` / `area` → `references/job-file.md` |

원본 PPT 는 절대 바뀌지 않는다(결과는 새 `.pptm`, 기본 이름 `덱이름_HTML.pptm`). 슬라이드 한 장에 HTML 영역은 하나.
쇼에서 살아 있는 페이지는 슬라이드 위에 뜨는 창이라 **영역보다 뒤에 있는 제목·본문이 영역에 걸치면 그 글자가 가려진다.** 빌드가 `WARNING: ... lies over existing slide content` 로 알려 주니 영역을 줄이거나 옮긴다.
**영역보다 앞(위)에 둔 PowerPoint 도형은 쇼에서도 보인다**(로고, 쪽 번호, 메모, 화살표: 최신 엔진이 그 도형들의 그림을 페이지 위에 띄운다. 정지 그림이고 마우스는 밑의 페이지로 간다). 빌드가 `note: slide N: shapes above the HTML area stay visible …` 로 알려 준다. 자세한 것과 한계: `references/shapes.md` 6장.
영역이 슬라이드 전체가 아니면 창도 그만큼 작다(아래쪽 65% = 1280 × 468). 그 크기에 맞춰 페이지를 짠다.

## 빌드 보고 읽기 (`html2ppt.ps1`)

`html2ppt.ps1` 은 ① 페이지 준비(파일 합치기, 글꼴 내장)와 Edge 로 그린 그림 ② 대비용 기존 엔진 사본 만들기(되는 장만) ③ 슬라이드에 배치 ④ 호스트 코드 삽입(과 Mac 용 블록) ⑤ **숨은 화면에서 진짜 슬라이드 쇼를 돌려 확인** ⑥ 저장, 웹 버전을 Edge 로 열어 확인까지 한 번에 한다.

- 줄머리의 뜻: `ERROR` 고쳐야 함(종료 코드 2: 빠진 파일, 페이지 자신의 스크립트 오류) · `warn` / `WARNING` 확인할 것(인터넷이 필요한 자원, Mac 용 블록이 빠진 장 등) · `note` 한 일.
  `page N: fallback ready …` / `no fallback …` 은 대비용 사본 이야기다(위 "엔진이 둘이다").
- **그림을 직접 본다(Read 도구).** 숫자상 통과해도 겹침·잘림은 그림에서만 보인다.
  - `all_pages.png` — 모든 페이지를 한 장에 모은 것(두 장 이상일 때). 먼저 이것을 본다.
  - `page_NN.png` — Edge 가 그린 정지 그림(창의 2배 크기). 슬라이드에 들어가는 그림이기도 하다. 긴 페이지는 맨 위 화면이다.
  - `show_slide_NN.png` — 실제 쇼 화면의 창 캡처(시험 동작을 한 뒤). `web_slide_NN.png` — 웹 버전을 Edge 로 연 화면.
  - **`page_slide_NN.png` — 쇼의 같은 순간을 브라우저가 스스로 찍은 그림**(최신 엔진. 보고의 `browser's own picture: …` 줄에 경로가 있다).
    창 캡처는 `backdrop-filter` 를 쓴 층, 열린 `<dialog>`, WebGL 위의 글자를 **빠뜨리고 찍을 때가 있다.** 그러니 **모양은 항상 `page_slide_NN.png` 로 판단한다.** 창 캡처만 보고 멀쩡한 페이지를 고치지 않는다.
    빌드가 두 그림을 견주어 크게 다르면 `note: the window capture misses layers that the browser's own picture has (backdrop-filter, dialog, WebGL). Trust page_slide_NN.png.` 를 낸다.
    다만 이 줄이 없다고 창 캡처가 온전하다는 뜻은 아니다(얇은 차이는 놓친다. 실제 쇼에서는 유리 메뉴가 있는 장 두 곳에서 이 줄이 나오는 것까지 봤다).
- **눌러 본다.** `testClicks` 에 동작을 주면 쇼 안에서 실제로 해 본 뒤의 화면을 찍고, `eval` 의 값을 보고에 적는다.
- 쇼 시험 줄: `slide N: LIVE  viewport 1280x720 px, modern engine (Edge 157), 60 fps while appearing (longest frame 17 ms)`.
  `LIVE` 는 그 장이 쇼에서 뜨고 스크립트가 돌고 있다는 뜻이다. 쇼 중에 스크립트 오류가 났으면 같은 줄에 `script errors: …` 가 붙고 경고가 나온다(종료 코드는 0 이어도 고친다). `classic engine` 이라고 나오면 이 PC 의 쇼가 최신 엔진을 쓰지 못한 것이다(경고가 이유를 말한다).
- `PowerPoint for Mac: N page(s) are also in the file …` 가 있으면 Mac 용 블록이 들어간 것이다. `Python 3.9 or later was not found …` 경고가 나오면 그 파일은 Windows 전용이다.
- **끊김 경고**(최신 엔진): `warn: slide N stutters (F fps, longest frame M ms). Measure it with smooth.ps1 (references/smooth.md).`
  나타날 때나 눌러 보는 동안 55fps 미만이거나 한 프레임이 100ms 를 넘은 장이다. `smooth.ps1` 로 재고 `smooth.md` 대로 고친다.
  최신 엔진으로 쇼 시험을 한 빌드의 끝에는 `Smoothness: …` 한 줄이 나온다(끊긴 장의 수와 번호, 없으면 없다고). 끊긴 장이 없어도 매끄럽다는 뜻은 아니다: 이 시험은 가만히 둘 때·마우스가 움직일 때·스크롤할 때를 재지 않는다고 그 줄이 말한다.
- **쇼 시험이 스스로 다시 해 본 것**(페이지의 잘못이 아니다): `note: slide N was slow to load (N s); live on the second visit` 는 20초 안에 뜨지 않은 장을 나머지를 다 본 뒤 다시 가서 확인한 것(한 번에 여섯 장까지),
  `note: the hidden PowerPoint was lost during the show test; the test was run once more` 는 숨은 PowerPoint 쪽 사고로 새로 띄워 쇼 시험을 한 번 더 한 것이다.
  두 번째도 실패하면 종료 코드 4 와 `DONE, but the slide show test could not be completed: …` 로 끝난다. `.pptm` 은 만들어졌고 페이지의 잘못이 아니니 같은 명령을 다시 돌린다(첫 시도의 오류는 작업 폴더의 `show-test-first-try.txt`).
- `ACCESS-DENIED` 가 나오면(보안 프로그램이 PowerShell 의 읽기를 막는 PC) 안내대로 그 파일들을 `%LOCALAPPDATA%\ppt-html\in\` 아래로 복사해 그 사본으로 다시 실행한다.

## D. PPT → HTML

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "<스킬>\scripts\ppt2html.ps1" -Deck "C:\작업\발표.pptx"
```

- 결과: 덱 옆에 `발표.html` **한 파일**(그림 포함, 인터넷·PowerPoint·매크로 불필요). ←/→·클릭·스와이프로 넘기고, G 목록 · N 발표자 메모 · F 전체 화면. 하이퍼링크 유지, 숨긴 슬라이드 제외, 인쇄 시 한 장씩.
- 슬라이드는 그림으로 들어간다. 이 스킬로 만든 `.pptm`(Windows 제작기든 Mac 제작기든, Windows 실행부가 든 것)을 넣으면 HTML 영역도 웹에서 동작하고 저장한 변경이 따라간다. Windows 실행부 없이 만든 파일(Mac 제작기의 `--no-windows-host`)은 화면 그림으로 나간다.
- 옵션: `-Out`, `-Width 1600`(그림 폭), `-Jpg`(사진 많은 덱의 용량 절감).
- 원본 파일이 아니라 **작업용 사본**을 읽는다(`cmd` 로 떠 온 사본, 작업 폴더 안). 그래서 사용자의 PowerPoint 에 열려 있는 파일도, 문서보안 프로그램이 지켜보는 폴더의 파일도 바뀐다. PowerPoint 가 파일을 빈 값으로 돌려주면 몇 번 다시 열어 보고, 그래도 안 되면 이유를 말하고 끝낸다.
- **위키·사내 포털처럼 다른 페이지의 틀(iframe) 안에 올릴 때**: 이 한 파일을 그대로 올린다.
  보기 파일은 다른 페이지의 틀 안에 들어간 것을 알아서, 슬라이드 비율을 바깥 페이지에 알려 주고(`{ppthtml:1, cmd:"aspect", w, h, bar}`), 브라우저가 틀에게 전체 화면을 주지 않으면 "전체 화면" 단추가 바깥 페이지의 큰 보기를 부른다(`{ppthtml:1, cmd:"full"}`). 틀 안에서는 ←/→ 키가 틀을 한 번 누른 뒤부터 듣는다.
- "이 PPT 를 진짜 HTML 로 다시 만들어 달라"는 요청이면: `get-style.ps1` 로 그 PPT 의 디자인을 읽고, 이 명령으로 슬라이드 그림(`result.json` 의 `workDir\web\`)과 글자(`workDir\run\deck_extract_*.result.json`)를 얻은 뒤, A 의 길로 페이지를 새로 쓴다.

## E. HTML → 고칠 수 있는 도형, 슬라이드 안에 요소 넣기

"PowerPoint 에서 직접 고칠 수 있게", "도형으로", "매크로 없는 pptx 로", "이 슬라이드에 카드·표·도식만 넣어 줘" 같은 요청이면 `html2shapes.ps1` 을 쓴다. **쓰기 전에 `references/shapes.md` 를 읽는다.**

```powershell
# 페이지마다 슬라이드 한 장 (새 .pptx)
powershell -NoProfile -ExecutionPolicy Bypass -File "<스킬>\scripts\html2shapes.ps1" -Html "C:\작업\a.html|C:\작업\b.html" -Out "C:\작업\결과.pptx"
# 기존 덱 3번 슬라이드의 한 자리에, 1280x720 으로 짠 페이지를 줄여서 (원본은 그대로, 결과는 덱-shapes.pptx)
powershell -NoProfile -ExecutionPolicy Bypass -File "<스킬>\scripts\html2shapes.ps1" -Html "C:\작업\card.html" -Canvas 1280x720 -Into "C:\작업\덱.pptx" -Slide 3 -Area "50%,45%,46%,46%"
```

- 페이지를 숨은 쇼에서 실제로 띄워 브라우저가 배치한 그대로 읽고, 상자·글상자·그림·선·표로 다시 그린다. PowerPoint 에 도형이 없는 것(유리 효과, 여러 겹 그러데이션, 캔버스 등)은 브라우저 그림에서 그 자리만 잘라 넣는다. 글자는 글상자로 남는다.
- 결과에는 움직임이 없다. 쇼에서 움직여야 하면 `html2ppt.ps1`, 손으로 고쳐야 하면 `html2shapes.ps1`. 둘 다 필요하면 같은 페이지로 둘 다 만든다.
- 보고의 `picture`(PowerPoint 가 그린 결과)와 `the page`(브라우저가 그린 페이지)를 **나란히 보고** 어긋난 곳을 고친다. `not converted` · `NOT DRAWN` · 글꼴 `WARNING` 을 그대로 사용자에게 알린다.
- 옵션: `-Backdrop`(모양은 그림으로 깔고 글자만 글상자), `-Tables boxes`, `-Tall first`, `-Spec elements.json`(페이지 없이 요소 설명으로 그리기), `-Job`. 종료 코드는 `html2ppt.ps1` 과 같다(`4` = 뜨지 않았거나 그리지 못한 슬라이드가 있음).
- 쇼 도중에 페이지가 도형을 만들 수도 있다(`pptHtml.addShapes`, `PH.toShapes()`: 투표 결과나 고른 안을 슬라이드로 남길 때. `shapes.md` 5장).

## 공유 (다른 PC·다른 사람에게)

`-Web` 은 웹 버전을, `-Share`(job 의 `"share": true`)는 **공유 폴더 + zip**(`.pptm` + 웹 버전 + `먼저 읽어주세요.txt`)까지 만든다. `new-deck.ps1` 이 만든 job 은 공유 묶음까지 만든다.
글꼴은 페이지 안에 들어가므로(그 글꼴의 사용 조건이 허락할 때) 받는 PC 에 글꼴이 없어도 같은 모양이다.

| 받는 쪽 환경 | `.pptm` | 웹 버전 `.html` |
|---|---|---|
| Windows 11, 또는 요즘 Windows 10 + PowerPoint, 매크로 허용 | 쓴 그대로 동작 (최신 엔진) | 동작 |
| WebView2 가 없는 Windows + PowerPoint | 대비용 사본이 있는 장은 동작, 없는 장은 정지 그림 | 동작 |
| 메일·메신저로 받은 파일(Windows 가 매크로 차단) | Mac 용 블록이 들어 있고 그 PowerPoint 가 대화형 콘텐츠를 지원하면 동작, 아니면 정지 그림 → 파일 속성에서 [차단 해제] 후 동작 | 동작 |
| Mac 용 PowerPoint (Microsoft 365) | Mac 용 블록이 들어 있으면 동작(매크로 질문은 어느 쪽을 눌러도 된다. HTML 장을 누른 뒤에는 Esc 뒤 방향키). 블록이 없으면 정지 그림 | 동작 |
| 웹·모바일 PowerPoint, 회사 정책으로 매크로와 대화형 콘텐츠가 모두 막힌 PC | 정지 그림 | 동작 |

"누구에게나 보내야 한다"면 웹 버전을, "내가 PowerPoint 로 발표한다"면 `.pptm` 을 권한다. `.pptm` 은 매크로가 꺼져 있어도 깨지지 않는다(같은 자리에 정지 그림).
스킬 자체를 다른 사람에게 주려면 `pack.ps1 -Out "폴더"` (받는 사람은 `doctor.ps1` 로 자기 PC 를 점검).

## 여러 덱을 여러 에이전트로 만들 때

- **덱마다 폴더 하나, 에이전트 하나.** 에이전트는 자기 덱 폴더 안에서만 쓴다. 공통 규칙(디자인, 말투, 지킬 것, 횟수 한도)은 파일 하나에 적어 모두에게 읽힌다.
- **빌드와 측정은 줄을 선다.** 숨은 PowerPoint 는 하나라서 `html2ppt` · `smooth` 는 한 번에 하나만 돈다(스킬이 줄을 세운다. "실행 방법"). 에이전트가 많으면 오래 기다린다:
  도구 호출의 제한 시간을 **600000** 으로 주고, 기다리는 시간(`-QueueWaitSec`, 기본 240초)과 빌드 시간을 더한 것이 그 안에 들어오게 한다(기다리다 시작한 빌드가 도중에 끊기면 안 된다. 큰 덱은 `-QueueWaitSec` 를 줄인다).
  `BUSY`(75)면 같은 명령을 다시 돌린다. 쓰는 동안의 확인은 줄을 서지 않는 `check-html.ps1` 로 하고, 고칠 것을 모아 한 번에 빌드한다.
  스킬 바깥에서 따로 줄을 세우는 래퍼를 쓴다면 뮤텍스 이름을 스킬의 것(`ppt-html-hidden-powerpoint`)과 다르게 한다.
- **매끄러움은 PC 가 한가할 때 잰 값만 믿는다.** 여럿이 빌드하는 동안에는 숫자가 흔들리고 멀쩡한 장이 늦게 뜨기도 한다(`slow to load`). 마지막 `smooth.ps1` 은 다른 작업이 끝난 뒤 덱마다 차례로 돌린다.
- **하위 에이전트의 모델을 꼭 적고, 기록으로 확인한다.** Agent 도구의 `model`(과 `effort`)을 적지 않으면 설정에 따라 다른 모델로 돈다(적지 않고 맡긴 수십 개가 전부 그랬던 일이 있다).
  맡긴 뒤 기록에서 실제로 돈 모델을 확인한다. 글을 맡길 때는 위 "글(문구)을 쓰는 모델"의 표대로.
- **큰 파일은 나눠 쓴다.** 한 번에 아주 긴 파일을 쓰는 도구 호출은 중간에 멈추기 쉽다. 뼈대를 먼저 쓰고 6KB 안쪽의 조각으로 채우게 한다.
- 브리프에 넣을 것: 덱 폴더, 내용 전부, 디자인 문서, `references/modern-web.md` 와 `smooth.md` 를 먼저 읽으라는 말, 통과 기준(전 장 `LIVE`, 스크립트 오류 없음, `smooth.ps1` 의 `ok`), 빌드·측정 횟수의 한도, 확인한 것과 못 한 것을 그대로 보고하라는 말.

## 사용자에게 전달할 때 꼭 말할 것

- Windows 에서는 처음 열 때 노란 줄의 **[콘텐츠 사용]** 을 눌러야 Windows 실행부가 돈다(매크로 허용). Mac 에서는 매크로 질문에 어느 쪽을 눌러도 HTML 장이 움직이고, HTML 장을 누른 뒤에는 **Esc 를 한 번 누르고** 방향키로 넘긴다.
- 도구 막대는 오른쪽 아래 구석에 마우스를 가져가야 나온다는 것. 스크롤되는 장이 있으면 휠로 내려 본다는 것.
- 이 PC 의 숨은 슬라이드 쇼와 Edge 에서 확인한 것과, 사용자 화면에서는 아직 아무도 눌러 보지 않았다는 것을 구분해서 말한다. Mac 에서의 동작은 이 PC 에서 확인할 수 없다는 것도.
- Mac 용 블록이 빠졌으면(Python 없음, iframe 이 든 장, `-NoMac`) 그 파일이나 그 장은 Mac 에서 그림으로 보인다는 것.
  매끄러움도 같다: `smooth.ps1` 의 숫자는 숨은 쇼에서 잰 것이고, 실제 화면에서 끊기는지는 사용자가 보고 알려 줘야 안다.
- 레퍼런스를 따랐다면: 무엇을 따랐고(색·글꼴·모양), 무엇을 바꿨는지(없는 글꼴의 대체), 가져오지 않은 것(로고·사진).
- 대비용 사본이 없는 장이 있으면(`no fallback`): 아주 오래된 PC 에서는 그 장이 정지 그림이라는 것. 그런 곳에 보낼 것이면 웹 버전을 권한다.

## 한계 (물어보면 정확히, 과장 없이)

- Windows 실행부는 Windows 용 PowerPoint 데스크톱에서 매크로를 허용해야 돈다(2013 이상 대상, 실측은 2024 LTSC 64비트와 16.0.20625). 보안 정책이 Office 매크로의 Win32 API 호출을 막는 PC 에서는 동작하지 않는다. Mac 과 매크로가 막힌 Windows 는 Microsoft 365 대화형 콘텐츠 블록으로 도는데, 이 경로의 자동 작성은 실험적이다(확인한 범위: [Mac 안내](references/mac-powerpoint.md)).
- 최신 엔진은 그 PC 에 Edge WebView2 가 있고 Office 가 그 로더(`WebView2Loader.dll`)를 갖고 있을 때 쓰인다(Windows 11 과 요즘 Office 는 그렇다. 실측은 이 PC 한 대). 없으면 기존 엔진(IE11)과 변환한 사본으로 내려가며, 그 사본은 문법과 배치를 옮긴 것이라 효과가 빠지거나 아예 만들어지지 않는 장이 있다.
- 슬라이드 한 장에 페이지 하나, 창 크기는 고정이다(확대만). 실행 중에 로컬 파일을 불러오지 못한다(자료는 페이지 안에). 여러 조각을 실행 중에 불러오는 웹앱 빌드는 한 파일로 묶어야 한다.
- **쇼는 4K 로 돈다**(이 PC 의 숨은 쇼: 창 1280 × 720, `devicePixelRatio` 3, 한 프레임 830만 화소). 기능의 제한은 없지만 넓은 면을 프레임마다 다시 칠하는 페이지는 끊긴다.
  빌드 보고의 프레임 수는 "나타날 때"와 "눌러 보는 동안"의 평균과 가장 긴 프레임뿐이고, 가만히 둘 때·마우스가 움직일 때·스크롤할 때는 `smooth.ps1` 이 잰다.
  어느 숫자든 숨은 쇼에서 페이지가 스스로 센 것이다. 사용자의 화면에서 사람 눈에 매끄러운지는 재지 못한다.
- 글꼴은 **페이지가 쓴 굵기마다 따로** 잘라 넣는다. 그래서 가변 글꼴의 굵기를 부드럽게 움직이는 효과(`font-variation-settings` · `font-weight` 애니메이션)는 쇼에서 몇 단계로 끊겨 보인다(다섯 단계로 끊긴 일이 있다). 두 굵기를 겹쳐 놓고 `opacity` 로 오간다.
- 페이지가 `localStorage` 같은 브라우저 저장소에 남긴 값은 그 PC 에만, 쇼가 끝난 뒤에도 남는다(주소가 같아서 같은 PC 의 다른 덱과도 함께 쓴다). 빌드의 쇼 시험은 시작할 때 **빌드용** 프로필의 저장소(localStorage, sessionStorage, IndexedDB, 캐시, 쿠키)를 비워서 앞 빌드가 남긴 값(어둡게/밝게 설정 같은 것)이 다음 빌드의 그림을 바꾸지 않게 한다(끄려면 `PPTHTML_KEEP_STORAGE=1`).
  발표하는 PC 의 프로필은 비우지 않으므로 거기서는 지난 쇼의 값으로 시작한다. 파일과 함께 가야 하는 값은 `pptHtml.saveState` 로 남긴다.
- 시험 입력(누르기, 끌기, 휠, 글자)은 브라우저의 입력 통로로 넣어 확인했다. 실제 모니터에서 사람이 누르는 것, 한글 입력기 조합, 터치, 소리·동영상 재생, WebGL, 권한이 필요한 기능은 확인하지 못했다.
- 발표 중 고친 내용·보관한 값은 그 `.pptm` 을 저장해야 남고, HTML 원본이나 다시 빌드한 파일에는 없다. 슬라이드 그림이 고친 모습으로 바뀌는 것은 쇼가 끝날 때다(고친 장마다 1~2초). Mac 의 블록에서 고치거나 보관한 것은 파일에 남지 않는다.
- 동시에 살아 있는 페이지는 10장까지(오래 안 본 장부터 내려가고 돌아오면 다시 불러온다). 페이지 30개까지.
- 발표자 도구(두 화면)에서는 청중 화면에서만 HTML 이 동작한다. 화면 전환 효과 중에는 HTML 이 바로 나타난다.
- 웹 버전은 뷰어가 `F` `G` `N` `Enter` 와 방향키·`Space` 를 넘기기·목록·메모·전체 화면에 쓴다(페이지가 이 키를 쓰려면 `pptHtml.keepKeys = true`).
- 레퍼런스에서 뽑는 값은 규칙으로 고른 어림이다(그림과 맞춰 보는 단계가 필요하다). 그림 레퍼런스는 색만 읽는다.
  자동 접속을 막는 사이트(봇 확인 화면, 접근 거부, 스크립트로만 그리는 빈 화면)는 웹 주소로 읽지 못한다. `get-style.ps1` 이 `WARNING` 으로 알리면 그 값은 쓰지 않는다(`design-from-reference.md` 2장).
- 도형으로 바꾼 것(`html2shapes.ps1`)은 옮긴 것이지 같은 것이 아니다: 글자 폭과 그림자가 브라우저와 조금 다르고, PowerPoint 에 도형이 없는 효과는 고칠 수 없는 그림 조각으로 들어가며, 움직임은 없다. 영역 위의 PowerPoint 도형이 쇼에서 보이는 것은 최신 엔진에서만이고 정지 그림이다(`references/shapes.md` 9장).
- 기존 매크로가 들어 있는 덱에는 올리지 않는다(덮어쓰게 되므로 거부한다).
- 다른 PC·다른 Office 버전에서는 직접 실측하지 못했다(`doctor.ps1 -Full` 이 그 PC 에서 실제 빌드와 쇼를 시험한다).

## 문제 해결

- 무엇이 안 되는지 모르겠으면: `doctor.ps1` (환경: 두 엔진과 Python 이 있는지), `doctor.ps1 -Full` (실제로 한 장 만들어 쇼까지).
- `BUSY: another ppt-html command is using the hidden PowerPoint …`(종료 코드 75): 다른 명령이 숨은 PowerPoint 를 쓰는 중이라 아무것도 시작하지 않은 것이다. 같은 명령을 다시 돌린다.
- 끊긴다는 말을 들었다 / 보고에 `stutters` 경고가 있다: `smooth.ps1` 로 재고 `references/smooth.md` 대로 고친다.
- 쇼 그림(`show_slide_NN.png`)에서 유리 메뉴·대화 상자·WebGL 위의 글자가 빠져 보인다: 창 캡처의 한계다. `page_slide_NN.png` 를 본다("빌드 보고 읽기").
- 실행이 중간에 끊겼다면: `scripts\hd.ps1 stop` (숨은 PowerPoint 정리). 상태 확인은 `hd.ps1 status`: 줄이 비었으면 `queue: free …`, 잡혀 있으면 `queue: taken by …` 도 나온다.
  다른 명령이 숨은 PowerPoint 를 쓰는 중이면 `hd.ps1 stop`(과 `start`)은 하지 않고 그렇다고 말한 뒤 종료 코드 75 로 끝난다. `-Force` 를 주면 하지만 그 명령(남의 빌드일 수 있다)이 실패한다.
  앞 명령의 숨은 PowerPoint 가 아직 닫히는 중이거나 응답 없이 남아 있어도, 다음 명령이 그것을 정리하고 새로 띄운다(예전에는 "null 값 식에서 메서드를 호출할 수 없습니다"로 실패했다).
- 작업 폴더(`%LOCALAPPDATA%\ppt-html\work\...`)는 3일 지나면 다음 실행 때 저절로 지워진다. 보고의 그림·기록은 그 안에 있다.
- 쇼 시험이 `classic engine` 이라고 한다: 그 줄 위의 경고가 이유를 말한다(WebView2 없음, 로더 없음, 화면 생성 실패 코드). 숨은 PowerPoint 의 호스트 기록은 `%LOCALAPPDATA%\ppt-html\hd\host.log`.
- 종료 코드 4(쇼에서 라이브 확인 실패): 보고가 가리키는 `show-status.txt` 를 읽는다. 쇼 시험 자체가 멈추거나 시간을 넘겼으면 그 파일이 없으니 작업 폴더의 `run\show_test_*.log.txt` 를 읽는다. 보고가 호스트 쪽 사고(숨은 PowerPoint 를 잃음)라고 하면 페이지를 고치지 말고 같은 명령을 다시 돌린다.
  여러 장이 **연달아** `NOT LIVE` 이고 보고에 `visits in a row found no live page` 가 있으면 페이지 탓이 아니라 PC 가 너무 바쁜 것이다(브라우저 프로세스가 많고 남은 메모리가 적을 때 실제로 겪었다). 페이지를 고치지 말고, 다른 작업이 줄어든 뒤 같은 명령을 다시 돌린다.
- 도중에 끊긴 실행(도구 제한 시간 등)은 도구용 Edge 를 닫지 못하고 남긴다. 스킬은 명령을 시작할 때 자기 작업 폴더의 것이고 한 시간이 넘은 것만 골라 스스로 정리하고 `note: N leftover Edge process(es) … were ended` 로 알린다(사용자의 Edge 는 건드리지 않는다).
- Mac 용 블록이 안 들어간다(`Python 3.9 or later was not found`): Python 을 설치하거나 `PPTHTML_PYTHON` 에 python.exe 경로를 준 뒤 다시 빌드한다. 이미 만든 파일은 나중에 `upgrade_pptm.py --in-place` 로 더할 수 있다.
- 페이지가 엉뚱한 크기로 그려진다: 불러올 때 잰 크기를 계속 쓰는 경우다. `resize` 나 `pptshow` 에서 다시 재게 한다.
- `Edge cannot be used as the build tool`: 이 PC 에서 Edge 를 도구로 쓰지 못한 것이다. `-Engine auto` 에서는 기존 엔진용으로만 만들어지고(키트 방식으로 쓴 페이지는 그대로 빌드된다), `-Engine modern` 이면 종료 코드 3 으로 멈춘다.
- 그 밖의 구조·동작 원리·유지보수: `references/how-it-works.md`.

## 참고 파일

- `references/modern-web.md` — 요즘 웹 그대로 쓰는 법: 창 크기와 스크롤, 슬라이드 쇼와의 약속(`pptHtml`, 키와 휠), 움직임, 라이브러리와 모듈, 대비용 엔진, 쇼 시험, 써 볼 만한 기법. **페이지를 쓰기 전에 읽는다.**
- `references/mac-powerpoint.md` — Mac 에서 만드는 절차(`portable_pptm.py` 의 옵션·출력 줄·종료 코드), Mac 블록에서 페이지가 도는 방식, 받는 사람에게 알릴 것, Windows 와의 차이, 예전 덱 바꾸기(`upgrade_pptm.py`), 실제 Mac 에서 확인한 범위. **Mac 에서 만들거나 Mac 사용자에게 보낼 때 읽는다.**
- `references/smooth.md` — 끊기지 않게 만들기: 쇼가 4K 로 돈다는 것, 통과 기준, 무엇이 비싸고 어떻게 바꾸나, `smooth.ps1` 로 재고 읽는 법, 하나씩 끄며 원인 찾기. **움직임·캔버스·흐림·스크롤이 있는 장을 쓰기 전에, 그리고 끊긴다는 말을 들으면 읽는다.**
- `references/design-from-reference.md` — 레퍼런스(HTML·웹 주소·PPT·그림)나 `design.md` 의 디자인으로 만드는 절차. **레퍼런스나 디자인 문서가 있으면 먼저 읽는다.**
- `references/storytelling.md` — 듣는 사람별 덱 순서, 제목과 숫자를 쓰는 법, 말투. **새 덱의 순서와 문장을 정하기 전에 읽는다(글을 맡길 때 요점을 브리프에 넣는다).**
- `references/kit.md` — 도구 상자: 테마 변수, 부품, 차트(`PH.*`), 발표 도구, 캔버스용 도우미(`PH.dpr` · `PH.loop`), 예시 페이지 23종. 키트 부품을 쓸 때 읽는다.
- `references/ie11-rules.md` — 기존 엔진(대비용)에서 되는 것/안 되는 것과 자동 변환이 하는 일. 기존 엔진에서도 살아야 하는 장을 쓸 때만 읽는다.
- `references/job-file.md` — job 파일 형식과 예(자리 지정, 엔진, 쇼 시험 동작, 옵션).
- `references/shapes.md` — HTML 을 고칠 수 있는 PowerPoint 도형으로 바꾸기(`html2shapes.ps1` 의 옵션·출력·종료 코드), 기존 슬라이드 안에 요소 넣기, 쇼 중에 페이지가 도형을 추가하기(`pptHtml.addShapes`), HTML 위에 올린 PowerPoint 도형, 요소 설명(JSON) 형식. **도형으로 바꾸거나 슬라이드에 요소를 넣을 때 읽는다.**
- `references/how-it-works.md` — 동작 원리(두 엔진의 호스트), 파일 구성, 다른 PC 로 옮기기, 유지보수.
- `assets/page-blank.html` — 빈 웹 페이지의 출발점. `assets/templates/gallery.png` · `assets/kit/themes.png` — 예시 페이지와 테마의 모습.
