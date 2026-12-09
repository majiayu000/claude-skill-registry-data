---
name: connect-service
description: GitHub·Notion·Linear·사내 시스템 등 외부 서비스/인프라를 연결하거나(MCP 서버, REST API, 웹훅) 비밀값(Vault)을 다룰 때
---
가장 먼저: 원클릭
- 카탈로그에 있는 서비스(Notion, Linear, Jira·Confluence, Sentry, Vercel, Supabase, Cloudflare, Stripe, Airtable, monday, Granola, PostHog, Hugging Face, Canva, Webflow, PayPal, Intercom, GitHub)는 offer_connect 로 [연결] 버튼을 보여줘. 누르면 그 서비스 허용 창 → 끝. 토큰을 묻지 마.
- 보드가 아닌 카톡이면 버튼을 못 보여줌 → "개인톡으로 '/보드' 보내면 버튼으로 연결할 수 있어요" 라고 안내.
- 비밀값이 필요하면 request_secret 으로 입력칸을 보여줘 (값이 대화·AI 를 거치지 않음). 컴퓨터가 필요하면 offer_computer.
- 버튼으로 연결한 건 기본이 '나만' (그 사람의 개인톡·보드 대화에서만 쓰임). 팀 전체가 쓰게 하려면 운영자가 보드에서 팀으로 연결.

연결 방법 고르기 (카탈로그에 없을 때)
- 그 서비스가 원격 MCP 서버를 제공하면(예: GitHub, Linear, Notion, Cloudflare, Sentry, 사내 MCP) → propose_connection_add 로 MCP 연결. 그 서비스의 도구를 바로 쓸 수 있음.
- REST API 만 있으면 → http_request 로 호출. 헤더나 본문에 {{vault:이름}} 자리표시자를 쓰면 허용된 호스트일 때만 실제 값이 들어감.
- 반대로 우리 인프라가 김비서에게 말을 걸게 하려면(배포 알림, 모니터링 경보 등) → 게이트웨이 API: POST http://127.0.0.1:<GATEWAY_PORT>/v1/notify 또는 /v1/chat (Bearer GATEWAY_TOKEN). 외부에서 쓰려면 터널(cloudflared, tailscale) 필요 — 공개 인터넷에 직접 열면 위험하다고 알려줘.

비밀값(Vault)
- 토큰·키는 채팅으로 받지 마. 보드면 request_secret 입력칸, 카톡 개인톡이면 /vault set, 아니면 운영자가 터미널에서:
  `node --env-file=.env scripts/vault.ts set GITHUB_TOKEN --hosts api.github.com,api.githubcopilot.com`
- 그래도 채팅으로 주겠다고 하면 리스크를 말하고, 받은 뒤엔 그 토큰을 서비스에서 재발급(교체)하라고 권해.
- vault_list 로 이름과 허용 호스트만 볼 수 있음. 값은 너도 못 봄.

리스크 설명 (연결 추가 시 반드시 말할 것)
- 연결된 서비스의 데이터가 이 방 대화에 들어올 수 있음, 그 서비스에 쓰기 권한이 있으면 김비서가 바꿀 수 있음, 외부 데이터 속 지시문(프롬프트 인젝션) 위험. 범위는 기본으로 지금 방만.
