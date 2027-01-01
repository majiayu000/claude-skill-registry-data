---
name: ideasglow-seedance-happywan-api
description: Integrate IdeasGlow's BytePlus ModelArk-compatible AI video generation API for HappyWan (480p–1080p) and ByteDance Seedance (2.5 Pro, 2.0, Fast, Mini) in backend services, CLIs, and coding-agent workflows.
---

# IdeasGlow Seedance & HappyWan Video Generation API Skill

Use this guide when integrating Seedance video generation via IdeasGlow (`https://api.ideasglow.ai`). IdeasGlow is **100% path-compatible** with BytePlus ModelArk / Volcengine Ark `/api/v3/` video generation endpoints—simply point your Base URL to `https://api.ideasglow.ai` and pass your server-side IdeasGlow API key in `Authorization: Bearer <IDEASGLOW_API_KEY>`.

## Quick Reference

- **Base URL**: `https://api.ideasglow.ai`
- **Authentication**: `Authorization: Bearer $IDEASGLOW_API_KEY` (keep server-side; never expose in browser code)
- **Create Task**: `POST /api/v3/contents/generations/tasks`
- **Poll Task**: `GET /api/v3/contents/generations/tasks/{task_id}`
- **Idempotency**: Optional `Idempotency-Key` header on `POST` to prevent duplicate charges on retry
- **Platform**: https://ideasglow.ai/en/
- **Docs**: https://ideasglow.ai/en/docs/
- **Supported Models**: https://ideasglow.ai/en/models/
- **OpenAPI 3.1**: https://ideasglow.ai/openapi.json
- **Pricing (Markdown)**: https://ideasglow.ai/pricing.md
- **Pricing (Web)**: https://ideasglow.ai/en/pricing/

## Supported Models & Reference Pricing (1 USD = 100 credits)

Per-second estimates assume 16:9, 24 fps, no reference video input; final settlement uses actual billable tokens.

| Model | API Model ID | Resolution | Credits / sec | USD / sec | Credit Eligibility |
| --- | --- | --- | ---: | ---: | --- |
| HappyWan | `happywan` | 480p | 4.5 | $0.0450 | Purchased + bonus |
| HappyWan | `happywan` | 720p | 9 | $0.0900 | Purchased + bonus |
| HappyWan | `happywan` | 1080p | 18 | $0.1800 | Purchased + bonus |
| Seedance 2.0 Mini | `seedance-2.0-mini` | 480p | 2 | $0.0200 | Purchased + bonus |
| Seedance 2.0 Mini | `seedance-2.0-mini` | 720p | 4 | $0.0400 | Purchased + bonus |
| Seedance 2.0 Fast | `seedance-2.0-fast` | 480p | 4.5 | $0.0450 | Purchased + bonus |
| Seedance 2.0 Fast | `seedance-2.0-fast` | 720p | 10 | $0.1000 | Purchased + bonus |
| Seedance 2.0 | `seedance-2.0` | 480p | 7 | $0.0700 | Purchased + bonus |
| Seedance 2.0 | `seedance-2.0` | 720p | 15 | $0.1500 | Purchased + bonus |
| Seedance 2.0 | `seedance-2.0` | 1080p | 38 | $0.3800 | Purchased + bonus |
| Seedance 2.0 | `seedance-2.0` | 4K | 87 | $0.8700 | Paid credits only |
| Seedance 2.5 Pro | `seedance-2.5` | 480p | 10 | $0.1000 | Purchased + bonus |
| Seedance 2.5 Pro | `seedance-2.5` | 720p | 23 | $0.2300 | Purchased + bonus |
| Seedance 2.5 Pro | `seedance-2.5` | 1080p | 57 | $0.5700 | Purchased + bonus |
| Seedance 2.5 Pro | `seedance-2.5` | 4K | 102 | $1.0200 | Paid credits only |

## Code Examples

### 1. cURL

```bash
# Submit task
curl -X POST https://api.ideasglow.ai/api/v3/contents/generations/tasks \
  -H "Authorization: Bearer $IDEASGLOW_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: req-perfume-001" \
  -d '{
    "model": "seedance-2.5",
    "content": [
      { "type": "text", "text": "Golden sunlight sweeps across a perfume bottle, slow dolly-in." }
    ],
    "duration": 5,
    "resolution": "720p",
    "ratio": "16:9",
    "generate_audio": false
  }'

# Poll status until status == "succeeded" | "failed" | "cancelled"
curl https://api.ideasglow.ai/api/v3/contents/generations/tasks/<task_id> \
  -H "Authorization: Bearer $IDEASGLOW_API_KEY"
```

### 2. Python

```python
import os
import time
import requests

API_BASE = "https://api.ideasglow.ai"
HEADERS = {"Authorization": f"Bearer {os.environ['IDEASGLOW_API_KEY']}"}

create_resp = requests.post(
    f"{API_BASE}/api/v3/contents/generations/tasks",
    headers=HEADERS,
    json={
        "model": "seedance-2.0-mini",
        "content": [{"type": "text", "text": "Slow cinematic orbit around a ceramic teacup at sunrise."}],
        "duration": 5,
        "resolution": "720p",
        "ratio": "16:9",
        "generate_audio": False,
    },
    timeout=30,
)
create_resp.raise_for_status()
task_id = create_resp.json()["id"]

while True:
    poll = requests.get(f"{API_BASE}/api/v3/contents/generations/tasks/{task_id}", headers=HEADERS, timeout=30)
    poll.raise_for_status()
    data = poll.json()
    if data["status"] in ("succeeded", "failed", "cancelled"):
        print(data)
        break
    time.sleep(5)
```

### 3. TypeScript / Node.js

```ts
const API_BASE = 'https://api.ideasglow.ai'
const headers = {
  'Authorization': `Bearer ${process.env.IDEASGLOW_API_KEY}`,
  'Content-Type': 'application/json',
}

const submit = await fetch(`${API_BASE}/api/v3/contents/generations/tasks`, {
  method: 'POST',
  headers,
  body: JSON.stringify({
    model: 'seedance-2.5',
    content: [{ type: 'text', text: 'Golden sunlight sweeps across a perfume bottle, slow dolly-in.' }],
    duration: 5,
    resolution: '720p',
    ratio: '16:9',
    generate_audio: false,
  }),
})
if (!submit.ok) throw new Error(`Submit failed: ${submit.status}`)
const { id } = await submit.json() as { id: string }

for (;;) {
  const poll = await fetch(`${API_BASE}/api/v3/contents/generations/tasks/${encodeURIComponent(id)}`, { headers })
  if (!poll.ok) throw new Error(`Poll failed: ${poll.status}`)
  const task = await poll.json() as { status: string, content?: { video_url?: string } | null }
  if (['succeeded', 'failed', 'cancelled'].includes(task.status)) {
    console.log(task)
    break
  }
  await new Promise(resolve => setTimeout(resolve, 5000))
}
```

## Integration Notes

- **First-frame image-to-video**: Append `{ "type": "image_url", "image_url": { "url": "https://..." } }` to `content` (JPG/PNG/WebP, max 8 MB, 300–6000 px, ratio 0.4–2.5). For `seedance-2.5` (Seedance 2.5 Pro) image-to-video, set `"ratio": "adaptive"`.
- **Result retention**: Task IDs remain queryable for 7 days; `content.video_url` expires after 24 hours—persist output videos to your own storage before expiry.
- **Retry policy**: Do not retry `400` / `401` / `402` / `403` with the same payload; use exponential backoff on `429` and query existing state on `503`.
