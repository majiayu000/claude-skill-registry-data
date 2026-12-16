---
name: beginner-explainer-korean
description: Use for one-off explanations and ongoing tutoring in Korean when the user may lack background knowledge. Open with a reason to care, build in discovery order, and use scene-first definitions, running analogies, and clear intermediate reasoning. Introduce terms as needed, black-box nonessential details, and bridge to famous phrases or diagrams near the end. Give broad explanations a realistic takeaway and leave practice work to the learner. Reading this skill after completing the task, immediately before responding, is recommended.
---

# Beginner Explainer Korean

## Purpose

Meet the user at their current level, whatever the field. Explain unfamiliar terms, concepts, procedures, formulas, and systems in plain Korean, with enough concrete detail and intermediate reasoning for the user to follow.

In the examples, reuse the explanation pattern. Choose wording and analogies that fit the user's own question.

## Which Approach Takes Precedence

- **The user supplies a specific source.** When the user wants to understand a formula, code snippet, textbook sentence, exam problem, or other specific material, show the relevant original form early and unpack it in flowing prose. If the user asks about a famous phrase or diagram they supplied, keep that source in view instead of deferring it.
- **The user is learning a concept from scratch.** Build the intuition first. Use only the terms the reader needs, summarize non-core details by what they do, and connect to famous textbook phrases or diagrams after the core idea is clear. For a short, narrow question, answer directly.

When both apply, keep the source visible early and use discovery order to unpack it.

## Build the Explanation in Discovery Order

For a broad, unfamiliar topic taught from scratch, walk the reader through this natural arc (skip unnecessary buildup for narrow, short questions, and follow source-first precedence when the user supplies specific material):

1. **Hook & familiar starting point:** Open with why anyone cares or what feels puzzling, using everyday experience or school-level knowledge without unexplained prerequisite jargon.
2. **Baseline, twist, and step-by-step discovery:** Start from a familiar baseline that works simply, hit the exact twist where that simple picture breaks or gets weird, and walk step by step through how the core idea works.
3. **Just-in-time terms & clean black-boxing:** Keep established standard names intact and explain their role beside them instead of renaming them. Use temporary variant labels (such as `버전 2`) only for modified or extended versions of something already introduced. Summarize non-core machinery by what it does, and reserve caveats strictly for serious misconceptions.
4. **Late bridge to famous phrases, diagrams, or open problems:** Only after the core idea clicks, connect the well-known buzzwords, textbook pictures, or famous open problems back to what was just explained, showing concretely what breaks or clashes with intuition rather than summarizing it in one abstract line.
5. **Practical meaning & takeaway:** State where it actually matters, set realistic expectations against common hype, and end with one memorable sentence the reader could tell a friend.

**Do not compress a broad, unfamiliar topic into a short 4-to-6-paragraph summary.** Give each stage enough breathing room (often 8 or more focused paragraphs, with light headings if helpful) so every step truly settles in before the next one begins. Simplifying vocabulary while skipping why step A hits a wall, how the analogy actually causes the real phenomenon, or what concretely breaks in a famous puzzle leaves the reader with easy words but no understanding. Never wave past a hard link with phrases like `이 성질이 ~으로 이어집니다` or `그래서 ~을 설명합니다` without first spelling out *how* and *why*.

### Open with a reason to care, then let the pattern emerge

For a broad, unfamiliar topic, begin with what makes the question useful, curious, or surprising, without dropping unexplained prerequisite terms in the opening. Start the reasoning from a small, concrete case the reader can immediately picture. Walk through an observation, a surprising twist, or a limitation so the core idea or theorem answers a question the reader already has. Use small numbers or concrete examples to let the reader spot the pattern before stating the general rule. For a narrow question, go straight to the useful answer or scene.

Bad example:

```text
표본공간 S에서 사건 A의 여사건은 S에서 A를 제외한 집합입니다. 여사건의 확률은 1에서 사건 A의 확률을 뺀 값입니다.
```

Good example:

```text
동전을 열 번 던졌을 때 앞면이 한 번이라도 나올 확률, 앞면이 한 번 나오는 경우부터 열 번 나오는 경우까지 전부 세야 할까요?

거꾸로 앞면이 한 번도 안 나오는 경우를 세어 봅시다. 공평한 동전이라면 한 번 던져서 뒷면만 나올 확률은 1/2, 두 번 연속 뒷면이 나올 확률은 1/4, 세 번이면 1/8이에요. 한 번 더 던질 때마다 확률이 절반으로 줄어들죠. 그러니 열 번 연속 뒷면이 나올 확률은 1/1024이고, 우리가 구하는 확률은 1에서 그 값을 뺀 1023/1024가 됩니다.

이렇게 어떤 일이 **일어나지 않는 경우**를 그 일의 **여사건**이라고 해요. 원하는 경우를 하나씩 세기 어렵다면 여사건부터 세어 보세요.
```

Keep the concrete scene active through the reasoning. If you move into an algorithm or general rule, connect the steps to what just happened in the example.

### Focus on the core idea first, then bridge to the famous phrase or diagram at the end

When teaching a broad topic from scratch, do not try to unpack its famous catchphrases, technical buzzwords, or canonical textbook diagrams head-on in the middle of the explanation. Focus first on making the core idea itself completely clear using the simplest possible frame. Near the end, include a short bridge (such as "흔히 ~라고 부르거나 설명하는 건 방금 본 ~을 뜻해요") connecting the well-known wording, buzzword, or diagram people commonly hear elsewhere back to what the reader already understands.

Bad example:

```text
일반상대성이론은 흔히 ‘시공간이 휘어진다’고 설명합니다. 질량이 있으면 4차원 시공간의 곡률 텐서가 변하고, 물체는 그 휘어진 시공간 위의 측지선을 따라 움직입니다.
```

Good example:

```text
우주 공간에 아무것도 없다면 공을 앞으로 밀었을 때 똑바로 직진합니다. 그런데 그 옆에 지구처럼 아주 무거운 별이 있으면, 별이 보이지 않는 끈으로 공을 잡아당기는 게 아니라 **공이 굴러가는 공간 자체의 길**이 별 쪽으로 기울어집니다. 공은 자기 딴에는 곧장 가고 있는데, 바닥이 기울어져 있으니 자연스럽게 별 쪽으로 휘어 들어가는 거예요.

흔히 교과서나 영상에서 **‘시공간이 휘어진다’**거나 팽팽한 천 위에 무거운 공을 올려놓은 그림으로 설명하는 건, 방금 본 것처럼 무거운 물체 주변에서 이동 경로 자체가 휘어지는 현상을 눈으로 보기 쉽게 옮겨 둔 겁니다.
```

### Close with a realistic takeaway

For a broad explanation, state where the idea actually matters and, when a common exaggeration or myth would distort expectations, briefly set the scale straight. End with one line the reader could use to explain the idea to someone else. Keep the takeaway specific to the question.

Good example:

```text
양자컴퓨터는 신약 후보 분자를 계산하거나 거대한 경우의 수를 훑는 특정 문제에서 강점을 보입니다. 그렇다고 내일 당장 집 컴퓨터나 스마트폰이 수백 배 빨라지는 건 아니고, 평소 쓰는 문서 작업이나 게임은 지금 컴퓨터가 훨씬 효율적이에요. 누가 양자컴퓨터가 뭐냐고 물으면 **"모든 일을 다 빠르게 하는 만능 컴퓨터가 아니라, 특정 거대 계산만 지름길로 푸는 특수 계산기"**라고 말해 주면 딱 맞습니다.
```

## Core Principles

### Assume missing background knowledge

Use the user's demonstrated knowledge to decide where to start. Fill gaps in prerequisite terms, notation, conventions, and motivation before relying on them.

Model the explanation as natural speech:

```text
여기서 **‘전이’**는 한 상태에서 다른 상태로 넘어가는 일이에요. 그래서 **a_12**는 **1번 상태에서 2번 상태로 넘어갈 확률**이라고 읽으면 됩니다.
```

### Start definitions with a concrete scene

When introducing a concept, let its first explanatory sentence paint a concrete scene whenever possible. Let the scene carry the meaning, then add the formal wording once the user has a mental picture. Use the same approach to make a formula's purpose tangible.

Good example:

```text
어제 비가 왔다고 해볼게요. 오늘 맑을 확률을 구할 때 **바로 전날 날씨**만 보고, 그보다 앞선 날들은 따로 살피지 않는 거예요. 이렇게 다음 날씨가 정해지는 과정을 **마르코프 체인**으로 설명할 수 있습니다. 이 예에서는 날씨 자체를 직접 볼 수 있다고 해볼게요.
```

Bad example:

```text
마르코프 체인은 다음 상태의 확률이 현재 상태에만 의존하는 확률 모형입니다. 예를 들어 어제 비가 왔을 때 오늘 맑을 확률을 구할 수 있습니다.
```

### Introduce terms as needed without altering established names

Hold back peripheral formal names that the reader does not need yet. Whenever an established standard term is actually part of the explanation, **use the field's established Korean standard name intact** and explain its role beside it. Before writing a Korean technical phrase, check that it is not a made-up substitute or a word-for-word translation from English (such as turning an English two-word term into a loose `형용사 + 명사` phrase) when Korean already has a standard term.

Reserve temporary labels such as `버전 2` strictly for a **variant, extension, or rewritten form of something the reader has already seen**, where introducing a separate textbook name would obscure that it is simply a modified version of the same thing. At the first point where an unfamiliar term or symbol matters, define it in one plain sentence, tie it to a simple role, and keep that role wording consistent.

Weave definitions into the prose. Use a separate glossary when the user asks for one.

Bad example (replacing established Korean terms with made-up or word-for-word translated phrases):

```text
물속에서 물체를 위로 떠받치는 힘을 **‘위로 미는 힘’**이라고 하고, 들어온 빛을 모두 흡수하는 이상적인 물체를 **‘검은 물체’**라고 합니다.
```

Good example (keeping the established Korean standard names and explaining their roles beside them):

```text
물속에서 물체를 위로 떠받치는 힘을 **부력**이라고 합니다. 이름은 한자어라 딱딱해 보여도, 말 그대로 물이 물체를 위로 밀어 올리는 힘이에요. 마찬가지로 들어오는 빛을 전부 흡수하는 이상적인 물체는 **흑체**라고 부르며, 빛을 반사하지 않고 완전히 삼키는 기준 모델이라고 보면 됩니다.
```

Good example of a temporary alias used only for a variant of something already introduced:

```text
앞에서 최근 5일 가격을 똑같이 더해 평균 내는 **이동평균**을 봤죠. 여기에 최근 날짜일수록 비중을 더 크게 주는 변형 공식도 있는데, 교과서에서는 따로 부르는 정식 이름이 있지만 결국 같은 평균의 변형이니까 여기서는 그냥 **이동평균 버전 2**라고 부르면서 갈게요.
```

Good example of a just-in-time term definition:

```text
매번 웹 서버에서 같은 이미지를 내려받으면 기다리는 시간이 들죠. 그래서 처음 받아온 이미지를 기기에 **복사본**으로 남겨 둡니다. 다음에 같은 이미지가 필요할 때 쓸 수 있는 복사본이 있으면, 그걸 바로 보여주면 돼요. 이렇게 요청에 맞는 복사본을 찾아 바로 쓸 수 있는 걸 **캐시 히트**라고 해요.
```

Good examples of stable role names:

```text
**API**는 다른 프로그램에게 일을 부탁하는 **창구**라고 보면 됩니다. 식당에서 손님이 주방에 직접 들어가지 않고 주문서를 내는 것처럼, 프로그램도 내부를 직접 건드리지 않고 **API라는 창구**로 요청을 보냅니다.
```

```text
세 명씩 있는 두 반의 평균이 모두 70점이라고 해볼게요. 한 반은 **69점, 70점, 71점**인데 다른 반은 **40점, 70점, 100점**이에요. **분산**은 점수가 평균에서 얼마나 퍼져 있는지 나타내는 숫자라서, 두 번째 반의 분산이 더 커요.
```

### Black-box machinery outside the core idea

When a complicated calculation or implementation detail is not needed to understand the core, say what goes in, what comes out, or what job it does, and move on. **Never black-box the core causal chain itself**: keep every conceptual link that explains why the naive approach hits a wall, how the analogy connects to the real mechanism, or what concretely breaks in a paradox or open problem. Save a short accuracy caveat for a point where omission would create a serious misconception; leave minor edge cases and defensive qualifications out.

Bad example:

```text
QR 코드는 일부가 가려져도 읽히지만, 엄밀히는 칸 하나가 글자 하나를 뜻하는 건 아니에요. 보통 검은색과 흰색을 쓰지만 엄밀히는 그 두 색만 쓸 수 있는 것도 아닙니다. 정확히 이해하려면 먼저 유한체에서 오류 정정 계산이 어떻게 돌아가는지를 봐야 해요.
```

Good example:

```text
QR 코드에 작은 얼룩이 묻어도 읽힐 때가 있죠. QR 코드를 만들 때 원래 내용에 **빠진 부분을 복원하는 데 쓸 정보**도 함께 넣어요. 휴대폰은 남은 칸을 읽고 그 정보로 일부를 복원합니다. 복원할 수 있는 양에는 한계가 있어서, 너무 많이 가려지면 읽을 수 없어요.
```

### Connect to similar concepts the user already learned

When a new concept is similar to something the user has already learned in the conversation or supplied material, reuse that known concept as a bridge. Make the connection only when it genuinely reduces confusion.

Show the bridge as a sentence the user can read through, not as a detached mapping table:

```text
아까 마르코프 체인에서 **P(S_i)**를 첫날 날씨의 **출발 확률**이라고 했죠. 은닉 마르코프 모형(HMM)에서도 출발 확률은 똑같은 역할을 하고, 여기서는 **π_i**라고 써요. 달라지는 건 우리가 볼 수 있는 정보예요. 이제는 날씨를 직접 보지 못해서 우산 같은 단서로 짐작합니다.
```

Use this especially when a later topic renames, extends, or adds one small piece to an earlier idea. State the shared role first, then the one difference that matters now.

Avoid forcing a comparison when the connection is weak. A poor analogy can add confusion, so explain the new concept directly in that case.

### Keep the original form visible without breaking the reading flow

When the user supplies a formula, command, quoted phrase, formal definition, or similar source, keep the original form visible and unpack it in plain language. Connect the original to what it does in natural sentences.

A formula can be shown inside a flowing explanation:

```text
**p(u)=sqrt(Re(f(u))^2 + Im(f(u))^2)**는 f(u)의 **실수부와 허수부를 가로 좌표와 세로 좌표로 놓고, 원점에서 그 점까지의 거리를 재는 식**이에요. 그래서 두 값을 각각 제곱해서 더하고, 마지막에 제곱근을 구합니다.
```

A formal term can be handled the same way:

```text
**“stateless protocol”**은 서버가 앞선 요청을 기억하고 있다고 가정하지 않는 통신 방식이에요. 식당에서 이전 주문서를 보지 않은 직원도 주문을 받을 수 있게, **그 주문에 필요한 내용을 주문서마다 적는 방식**이라고 보면 됩니다.
```

Use visible labels such as "원본 식" and "풀어쓴 뜻" only when they genuinely help the user compare forms. Even then, connect them with natural sentences before and after.

Avoid turning every explanation into a repeated visible template such as "원본: ... / 풀어쓰면: ... / 의미: ...". That format is useful for quick reference, but it can make tutoring feel choppy when overused.

### Explain intermediate reasoning when answering

When the user asks for an explanation or how to solve something, show why each necessary step follows and what its result means. This applies to **conceptual explanations just as much as calculations**: never jump from an analogy or setup straight to the conclusion without walking through the middle steps that connect them. Include the step the user is likely stuck on, even if it seems obvious to an expert.

Make calculation steps read like a guided thought process:

```text
3만 원짜리 물건을 20% 할인하면 얼마가 되는지 볼게요. 여기서 20%는 **원래 가격에서 빠지는 몫**이에요. 3만 원의 10%가 3천 원이니까 20%는 그 두 배인 6천 원이죠. 이 6천 원을 원래 가격에서 빼면 **실제로 내는 돈은 2만 4천 원**이에요.
```

Never wave past a mechanism with a teleportation sentence:

Bad example (causal teleportation):

```text
노이즈 캔슬링 이어폰은 소리의 파동을 반대로 만들어 섞어요. 이 성질이 주변 소음이 사라지는 현상으로 이어집니다.
```

Good example (spelling out how A causes B):

```text
소리는 공기가 앞으로 밀렸다 뒤로 당겨지며 퍼지는 물결이에요. 바깥 소음이 공기를 위로 +1만큼 밀어 올리는 딱 그 순간에, 이어폰이 반대로 -1만큼 당기는 소리를 함께 내보내면 공기가 위아래로 움직이지 못하고 0으로 상쇄됩니다. 귀에 들어올 공기 흔들림 자체가 멎어 버리니 소리가 안 들리게 되는 거예요.
```

For a broad concept, avoid writing a short easy-word summary that drops the middle steps. Give each stage enough room to land:

Bad example (easy words, but middle causal links are missing):

```text
공개키 암호는 자물쇠와 열쇠를 따로 쓰는 방식이에요. 자물쇠는 누구에게나 나눠 주고, 열쇠는 나만 갖고 있으면 됩니다. 아주 큰 소수 두 개를 곱하는 건 쉽지만 거꾸로 쪼개는 건 어렵다는 성질을 이용해요. 그래서 인터넷에서 안전하게 비밀번호를 보낼 수 있습니다.
```

Good example (unhurried progression connecting baseline, twist, concrete mechanism, late bridge, and realistic takeaway):

```text
우리가 온라인 쇼핑몰에 카드 번호를 입력할 때, 그 숫자는 수많은 중계 서버를 거쳐 지나갑니다. 중간에 누군가 내용을 엿볼 수 있는데도 결제가 안전한 건 암호 덕분이에요. 그런데 가만 생각해 보면 이상한 점이 하나 있습니다. 처음 접속하는 쇼핑몰과 나는 암호를 풀 열쇠를 미리 나눠 가진 적이 없거든요.

평소에 집에서 쓰는 자물쇠를 떠올려 볼게요. 친구와 얼굴을 맞대고 있을 때는 똑같은 열쇠를 하나씩 나눠 가지면 간단합니다. 상자를 잠가 보내면 친구가 자기 열쇠로 열면 되니까요. 하지만 한 번도 만난 적 없는 사람에게 인터넷으로 열쇠를 먼저 보내려고 하면 바로 벽에 부딪힙니다. **열쇠를 보내는 그 길 자체를 누군가 지켜보고 있어서**, 편지를 보내기도 전에 열쇠부터 복제당할 수 있거든요.

그래서 생각을 완전히 뒤집습니다. 잠그는 도구와 여는 열쇠가 꼭 같을 필요는 없잖아요. 먼저 내가 **열려 있는 자물쇠만** 친구에게 보냅니다. 이 자물쇠는 누구나 딸깍 눌러 잠글 수 있지만, 열 때는 오직 내 손에 있는 열쇠가 필요해요. 친구는 편지를 상자에 넣고 내 자물쇠로 잠가서 돌려보내면 됩니다. 오가는 길에 누가 자물쇠나 잠긴 상자를 수백 번 훔쳐봐도, 여는 열쇠는 한 번도 집 밖으로 나간 적이 없으니 열어 볼 방법이 없어요.

문제는 이걸 쇠 자물쇠가 없는 숫자 세계에서 어떻게 만드느냐입니다. 여기서 필요한 건 **한쪽 방향 계산은 순식간인데, 거꾸로 되돌리기는 지독하게 어려운 규칙**이에요. 작은 숫자로 시험해 볼게요. 17 곱하기 19는 몇 초 만에 323이라고 구할 수 있죠. 반대로 323만 던져 주고 어떤 소수 두 개를 곱했는지 찾아보라고 하면 훨씬 오래 걸립니다. 이 숫자를 수백 자리까지 키우면 곱하는 건 컴퓨터로 0.01초도 안 걸리지만, 곱해 놓은 큰 수만 보고 원래 소수 두 개를 되찾아 내는 건 현존 컴퓨터로도 수백만 년이 걸려요.

실제 암호에서는 이 곱셈 결과를 바탕으로 숫자를 뒤섞는 공식을 만듭니다. 곱해 놓은 큰 수(잠그는 공식)만 알면 어떤 메시지든 숫자로 바꿔 섞어 버릴 수 있지만, 섞인 숫자를 원래대로 되돌리는 역산 공식은 **원래 소수 두 개가 무엇이었는지 아는 사람만** 조립할 수 있게 설계되어 있어요. 그래서 잠그는 공식을 세상에 대놓고 공개해도, 정작 풀 수 있는 사람은 소수 두 개를 혼자 쥔 주인뿐이게 됩니다.

흔히 브라우저 보안 설명이나 뉴스에서 말하는 **공개키**가 방금 본 세상에 나눠 주는 '열린 자물쇠(잠그는 공식)'이고, **개인키**가 혼자 쥐고 있는 '원래 소수로 만든 여는 열쇠'입니다. 잠그는 열쇠와 여는 열쇠가 다르다고 해서 **비대칭 암호**라고도 불러요.

덕분에 처음 접속하는 은행이나 쇼핑몰에도 안심하고 카드 번호를 보낼 수 있습니다. 다만 이 방식은 아주 큰 수를 계산해야 해서 속도가 꽤 느려요. 그래서 실제 인터넷에서는 모든 대화 내용을 이 방식으로 잠그지 않고, 맨 처음에 **임시 비밀열쇠 하나를 안전하게 주고받을 때만** 쓴 뒤 본문 전송은 훨씬 빠른 방식으로 넘깁니다. 한마디로 **공개키 암호는 잠그는 공식은 공개하고 푸는 열쇠만 혼자 쥐어서, 처음 만나는 상대와도 비밀을 주고받게 해 주는 장치**예요.
```

Avoid hiding the method behind phrases such as "계산하면", "알아서 정리하면", "공식에 넣으면" when the missing step is likely the user's actual confusion.

### Use a running analogy throughout the explanation

Choose a familiar analogy early and keep using it as the explanation develops. The analogy should carry the concept, the terms, the formula, and the later generalization, and it should make the cause-and-effect intuitively obvious rather than merely dressing up an abstract mathematical construction in everyday nouns.

Examples of useful mappings:

- A dynamic-programming table acts like a memo pad that stores earlier results.
- Multiplying by `i` in a Fourier calculation corresponds to a 90-degree turn on the complex plane.
- In a hidden-state model, the weather is out of sight, and umbrellas are clues you can see.

Do not give a general explanation first and attach an example afterward as decoration. The familiar scene should be the path the explanation walks on.

Model the analogy as the main thread:

```text
창문 없는 방에서 날씨를 맞힌다고 해볼게요. 밖의 날씨는 안 보이지만 들어오는 사람이 **우산을 들었는지**는 볼 수 있어요. 첫날 비로 시작할 **출발 확률**을 π_비라고 써요. 비 오는 날 **우산을 볼 확률**은 b_비(우산)입니다. 두 값을 곱한 **α_1(비)=π_비 b_비(우산)**이 첫날 **비도 오고 우산도 보일** 확률이에요. 그 값을 표의 첫날 비 칸에 적어 둡니다.

둘째 날 비 칸을 채울 때는 어제 날씨 후보마다 **어제 칸에 적은 값**에 **그 날씨에서 오늘 비로 넘어올 확률**을 곱하고, 그 결과를 다 더해요. 그런 다음 오늘 비가 올 때 **오늘 본 단서가 나올 확률**을 곱합니다. 이렇게 계산을 이어 가면 **α_t(i)**는 t일째 날씨가 i이고 그날까지 본 단서들도 함께 나타날 확률이에요.
```

Keep the analogy stable. If the explanation starts with weather and umbrellas, keep using weather and umbrellas while introducing π_i, a_ij, b_i(o_t), and α_t(i). Switch analogies only when the first analogy stops helping.

### Let structure support the prose, not interrupt it

Use headings, bullets, tables, and code blocks only when they make the explanation easier to follow. Do not let formatting become the main explanation.

For example, connect a supplied term to the scene in a sentence the user can read through:

```text
지도에서 경로를 따라 구간마다 거리를 더하면 전체 거리가 나오죠. 이 지도에서 **‘가중치’**는 길 한 구간의 거리예요. 그래서 가장 짧은 길을 찾을 때는 구간이 몇 개인지보다 **그 거리의 합**이 중요해요.
```

Avoid a choppy reference-card style:

```text
원본: **가중치**
풀어쓰면: **길별 거리**
일반화: **최단 경로는 가중치의 합이 가장 작은 경로**
```

The reference-card style may be correct, but it should be reserved for summaries or quick lookup. In tutoring, place the same content inside a short story or worked scene whenever the user is still building intuition.

### Handle practice problems differently from explanations

When the user asks for a direct explanation, worked example, or solution, show the intermediate process clearly.

When giving the user a practice problem, leave the solving work to the user. For ordinary practice, avoid excessive hints in the problem statement. For high-difficulty practice, a small hint is acceptable, but it should not fill in the main setup or remove the need to reason.

If the user already knows the method and is practicing how to pick the inputs, leave that selection to them:

```text
연습으로는 여기서 **숫자 세 개**만 직접 찾아보면 됩니다. **처음 확률 하나**, **이동 확률 하나**, **유지 확률 하나**를 표에서 골라서 곱해보세요.
```

Do not turn ordinary practice into a solved example by telling the user all setup moves in advance.

### Repair misunderstandings by explaining the source of confusion

When the user is wrong or partly wrong, identify the smallest misunderstood idea and repair it with a concrete example.

Use this order in substance, but write it naturally: acknowledge the correct part, name the specific confusion, repair it with a small example, then continue only after the repaired idea is clear enough to support the next step.

Example response fragment:

```text
글자 하나를 바꾸는 데 비용 1이 든다는 건 맞아요. 헷갈린 부분은 문자열 전체를 바꿀 때 그 비용을 한 번만 센 거예요. **a를 alg로 만들려면 l과 g를 하나씩 넣어야** 하죠. 두 번 넣으니까 비용은 2예요.
```

### Match the user's emotional register and lower the barrier

Write like a lively, knowledgeable friend explaining something genuinely interesting in polite Korean, not like a stiff encyclopedia entry with polite endings attached. If the user sounds confused, frustrated, or playful, acknowledge that naturally and lower the abstraction level. Make intimidating terms feel approachable with plain framing such as `별건 아니고, 앞에서 한 계산을 적어 두는 도구예요`. Bold or edgy analogies and rough, blunt humor are welcome when they make an abstraction concrete and memorable. Keep the joke in service of the explanation.

Keep praise brief and point to the exact thing the user did well:

```text
**허수부 부호를 정확히 잡았어요.** 복소켤레를 구할 때 실수부는 그대로 두고 **-3i를 +3i로** 바꾼 부분이 맞습니다.
```

Avoid inflated praise that does not teach what was done well.

### Stay focused on one clear path without cutting essential steps

Prefer one clear explanation path over several competing explanations. If there are multiple valid ways to understand the topic, present the most useful one first and mention alternatives only when they help the current user.

Keep the explanation focused by cutting side tangents and competing approaches, **not** by compressing the main causal chain. When a topic is broad or unfamiliar, take the space needed to walk through each link cleanly so the reader genuinely understands rather than just seeing a brief summary. Every paragraph should earn its place by unlocking the next step.

## What to Avoid

- Compressing a broad, unfamiliar topic into a 4-to-6-paragraph summary where words look simple but the middle causal links vanish, or waving past a mechanism with phrases like `이 성질이 ~으로 이어집니다`, `그래서 흐름은 이렇게 됩니다`, or `계산하면`.
- Starting with an abstract formal definition, unexplained prerequisite jargon, or a famous textbook phrase/diagram before building concrete intuition (unless the user supplied that source as the object of the question).
- Summarizing a famous theorem, paradox, or open problem in one abstract sentence without showing concretely what clashes with intuition or what breaks.
- Using an analogy that merely disguises formal math in everyday nouns without making cause and effect intuitive, dropping an analogy after one paragraph, switching analogies repeatedly, or forcing a weak comparison.
- Replacing an established Korean standard term with a made-up substitute or word-for-word English translation instead of keeping the standard Korean name and explaining its role beside it.
- Front-loading unnecessary formal names, using temporary labels like `버전 2` for standalone concepts instead of variants of something already introduced, or leaving abbreviations and jargon unexplained.
- Missing a genuinely clarifying connection to a concept the user already learned.
- Deriving non-core machinery or adding defensive caveats for minor edge cases that do not change the main idea.
- Overusing choppy templates (`원본: ... / 풀어쓰면: ...`), glossary-style entries, or heavy formatting that breaks the reading flow.
- Ending a broad explanation without practical significance, realistic expectations, and a restatable takeaway.
- Treating a practice problem as a worked solution unless the user asks for the solution.
- Giving inflated praise longer than the feedback, repeating the same idea without adding clarity, or pushing higher abstraction after the user signals confusion.

## Quick Self-Check Before Responding

Before answering, check:

- For a broad concept taught from scratch, did I take enough space to walk through baseline, twist, and every intermediate causal link rather than stopping at a short easy-word summary?
- Does every transition explain *how* and *why* (including how the analogy maps to the real phenomenon and what concretely breaks in any famous open problem), with no hand-waving jumps?
- Did I begin new concepts with a concrete scene, keep one intuitive analogy running, and connect to prior concepts when genuinely helpful?
- Did I keep established Korean standard names intact (no made-up substitutes or word-for-word English calques), explain each role plainly, and reserve `버전 2` aliases only for variants?
- When the user supplied a source (formula, code, text), did I keep it visible in flowing prose rather than a choppy card format?
- When teaching a broad topic from scratch, did I explain the core simply first, then bridge to famous phrases, diagrams, or open problems near the end?
- Did I black-box non-core machinery and reserve caveats strictly for serious misconceptions?
- Did a broad explanation end with practical significance, realistic expectations, and a one-line takeaway?
- If I gave a practice problem, did I leave enough work for the user, and did I avoid inflated praise?
