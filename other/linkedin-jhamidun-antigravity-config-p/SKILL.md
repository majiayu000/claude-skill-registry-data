---
name: "linkedin"
description: "Разведка в LinkedIn (только чтение): профили людей и компаний, чужие посты, контакты. Триггеры: «пробей профиль linkedin», «найди контакты в linkedin». НЕ: свой пост→linkedin-post-creator; коммент→linkedin-comment-drafter"
---


# LinkedIn Intelligence (Scraping API)

> One API key covers all endpoints. Auth: `SCRAPECREATORS_API_KEY` from `~/.claude/.credentials.master.env`

## Когда применять

- «пробей профиль linkedin»
- «найди контакты в linkedin»

## API Endpoints

| Endpoint | Path | Credits | Use Case |
|----------|------|---------|----------|
| Person Profile | `/v1/linkedin/profile` | 1 | Полное досье: опыт, навыки, образование |
| Company Page | `/v1/linkedin/company` | 1 | Размер, индустрия, описание, HQ |
| Company Posts | `/v1/linkedin/company/posts` | 1 | Контент-мониторинг конкурентов |
| Post Details | `/v1/linkedin/post` | 1 | Engagement: likes, comments, reposts |
| Ad Search | `/v1/linkedin/ads/search` | 1 | Рекламные кампании конкурентов |
| Ad Details | `/v1/linkedin/ad` | 1 | Детали конкретного объявления |

## Base URL & Auth

```
BASE_URL = https://api.Scraping API.com
HEADER: x-api-key: $SCRAPECREATORS_API_KEY
```

## Operations

### 1. Profile Enrichment (основное)

Получить полные данные о человеке по LinkedIn URL или username.

```bash
# Load API key. ТОЛЬКО так: голый `source` оставляет ключ переменной оболочки,
# и дочерний python/скрипт получит None (проверено). `set -a` экспортирует.
set -a && source ~/.claude/.credentials.master.env && set +a

# By LinkedIn URL
curl -s "https://api.Scraping API.com/v1/linkedin/profile?url=https://www.linkedin.com/in/username/" \
  -H "x-api-key: $SCRAPECREATORS_API_KEY" | python3 -m json.tool

# By username
curl -s "https://api.Scraping API.com/v1/linkedin/profile?username=username" \
  -H "x-api-key: $SCRAPECREATORS_API_KEY" | python3 -m json.tool
```

**Output:** name, headline, summary, experience[], education[], skills[], certifications[], location, connections, profilePicture

**Use cases:**
- Обогащение лидов перед звонком (`/call-prep`)
- Исследование спикеров/экспертов
- Подготовка персонализированного outreach

### 2. Company Research

```bash
curl -s "https://api.Scraping API.com/v1/linkedin/company?url=https://www.linkedin.com/company/company-name/" \
  -H "x-api-key: $SCRAPECREATORS_API_KEY" | python3 -m json.tool
```

**Output:** name, description, industry, companySize, headquarters, specialties, founded, website, followers

### 3. Company Posts Monitoring

```bash
curl -s "https://api.Scraping API.com/v1/linkedin/company/posts?url=https://www.linkedin.com/company/company-name/" \
  -H "x-api-key: $SCRAPECREATORS_API_KEY" | python3 -m json.tool
```

**Use cases:**
- Мониторинг контент-стратегии конкурентов
- Анализ engagement rate по постам
- Выявление тем, которые резонируют с аудиторией

### 4. Post Deep Dive

```bash
curl -s "https://api.Scraping API.com/v1/linkedin/post?url=https://www.linkedin.com/feed/update/urn:li:activity:1234567890/" \
  -H "x-api-key: $SCRAPECREATORS_API_KEY" | python3 -m json.tool
```

### 5. LinkedIn Ad Library

```bash
# Search ads by company or keyword
curl -s "https://api.Scraping API.com/v1/linkedin/ads/search?query=ExampleCompany" \
  -H "x-api-key: $SCRAPECREATORS_API_KEY" | python3 -m json.tool

# Get specific ad details
curl -s "https://api.Scraping API.com/v1/linkedin/ad?id=AD_ID" \
  -H "x-api-key: $SCRAPECREATORS_API_KEY" | python3 -m json.tool
```

**Use cases:**
- Конкурентная разведка: какую рекламу крутят конкуренты
- Benchmarking рекламных креативов
- Мониторинг рекламной активности в нише

## Outreach Workflow

1. **Find targets:** WebSearch `site:linkedin.com/in [role] [company] [location]`
2. **Enrich profiles:** `/v1/linkedin/profile` — получить полные данные
3. **Research company:** `/v1/linkedin/company` — контекст о компании
4. **Check their posts:** `/v1/linkedin/company/posts` — темы для персонализации
5. **Generate message:** Персонализированный outreach на основе данных
6. **Track:** Сохранить в CRM (CRM skill) или Google Sheets

## Batch Processing

Для массового обогащения используй Python-скрипт. Ключ должен быть ЭКСПОРТИРОВАН
(`set -a && source ~/.claude/.credentials.master.env && set +a`), иначе `os.getenv`
вернёт `None` и все запросы уйдут с `x-api-key: None`.

```bash
python3 -c "
import json, os, time
import urllib.request

API_KEY = os.getenv('SCRAPECREATORS_API_KEY')
urls = ['https://www.linkedin.com/in/user1/', 'https://www.linkedin.com/in/user2/']

for url in urls:
    req = urllib.request.Request(
        f'https://api.Scraping API.com/v1/linkedin/profile?url={url}',
        headers={'x-api-key': API_KEY}
    )
    resp = urllib.request.urlopen(req)
    data = json.loads(resp.read())
    # 'company' в документированном выходе профиля (см. раздел 1) НЕТ — компания лежит
    # внутри experience[]; берём последнее место работы, а плоское поле только как фолбэк
    exp = (data.get('experience') or [{}])[0]
    print(json.dumps({'name': data.get('name'), 'headline': data.get('headline'), 'company': exp.get('company') or data.get('company')}, ensure_ascii=False))
    time.sleep(1)  # rate limit courtesy
"
```

## Integration with Other Skills

| Workflow | Skills Chain |
|----------|------------|
| Lead enrichment → Call prep | `linkedin` → `call-prep` |
| Company research → Outreach | `linkedin` → `account-research` → `draft-outreach` |
| Competitor monitoring → Analysis | `linkedin` (company posts) → `competitive-analysis` |
| Ad intelligence → Campaign planning | `linkedin` (ads) → `campaign-planning` |
| Profile → CRM | `linkedin` → `CRM` (create contact/deal) |

## Safety & Limits

- Scraping API кредиты: 1 credit per request
- Не отправляй сообщения через API — только сбор данных
- Для outreach используй персонализированные шаблоны, не спам
- Храни результаты локально или в CRM, не в git
- Rate limit courtesy: 1 sec delay между запросами в batch mode
