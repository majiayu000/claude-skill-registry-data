---
name: "figma-api"
description: "Figma REST API (FIGMA_ACCESS_TOKEN): чтение и правка файлов, экспорт. Триггеры: «что в фигме», «скриншот фрейма». НЕ код из дизайна→плагин figma"
full_description: "Figma REST API (FIGMA_ACCESS_TOKEN): чтение и правка файлов, экспорт фреймов. Триггеры: «что в фигме», «скриншот фрейма». НЕ код из дизайна→плагин figma"
---


# Figma API Skill

> Direct Figma REST API access for reading, browsing, and modifying designs.
> Token: `FIGMA_ACCESS_TOKEN` from `.credentials.master.env`

## When to Use

- "зайди в фигму", "что в фигме", "покажи файлы фигмы"
- "прочитай дизайн", "какие страницы", "листы в фигме"
- "скопируй блок", "измени текст в фигме"
- "экспортируй из фигмы", "скриншот фрейма"
- Any Figma file/project/team browsing

## Important

The **Figma plugin** (`figma@claude-plugins-official`) provides ONLY development skills:
- `figma:implement-design` — translate Figma to code
- `figma:code-connect-components` — connect components
- `figma:create-design-system-rules` — generate design rules

For **reading/browsing/modifying** Figma files, use **direct API calls** via Python.

## Authentication

```python
import os
from dotenv import load_dotenv

load_dotenv(os.path.expanduser("~/.claude/.credentials.master.env"))
TOKEN = os.getenv("FIGMA_ACCESS_TOKEN")
# Read from env: os.getenv('FIGMA_ACCESS_TOKEN')
# Current token: figd_<REDACTED> — source of truth: ~/.claude/.credentials.master.env FIGMA_ACCESS_TOKEN, rotated 2026-06-03, all scopes enabled
# If you get 403 Token expired — recreate at <https://www.figma.com/settings> → Personal access tokens → Generate new token
```

## Account Info

- **Handle:** ExampleCompany
- **Email:** team@your-domain.invalid
- **User ID:** YOUR_FIGMA_USER_ID
- **Team ID:** YOUR_FIGMA_TEAM_ID

## API Endpoints Reference

Base URL: `https://api.figma.com/v1/`

### Read Operations

| Endpoint | Description |
|----------|-------------|
| `GET /me` | Current user info |
| `GET /teams/{team_id}/projects` | List team projects |
| `GET /projects/{project_id}/files` | List files in project |
| `GET /files/{file_key}?depth=N` | Get file structure (depth 1 = pages only) |
| `GET /files/{file_key}/nodes?ids=X&depth=N` | Get specific nodes with children |
| `GET /images/{file_key}?ids=X&format=png` | Export nodes as images |
| `GET /files/{file_key}/comments` | Get file comments |
| `GET /files/{file_key}/versions` | Get file version history |
| `GET /files/{file_key}/components` | Get published components |
| `GET /files/{file_key}/styles` | Get published styles |

### Write Operations (Figma REST API)

| Endpoint | Description |
|----------|-------------|
| `POST /files/{file_key}/comments` | Add comment |
| `DELETE /files/{file_key}/comments/{comment_id}` | Delete comment |

### Write Operations (Figma Plugin API — NOT REST)

Figma REST API is **read-heavy**. To modify designs (add/copy/edit nodes), you need:
1. **Figma Plugin API** (runs inside Figma desktop/browser)
2. **Figma Variables REST API** (for variables/tokens only)

For text modifications: export → modify externally → re-import, or use Figma Plugin.

## Figma Console MCP + Desktop Bridge (134 Tools, Full Write & Variables Without Enterprise Limits)

For **creating/editing frames, shapes, text, components, variables/tokens, prototype flows, animations, shaders, and live console/parity checks** directly on the Figma canvas without REST API rate limits or Enterprise plan restrictions:

- **MCP Server**: `figma-console` (registered in `~/.gemini/config/mcp_config.json`, powered by `~/tools/figma-console-mcp/run-with-master-env.mjs`, `v1.46.0`, **134 tools**).
- **Figma Desktop Bridge Plugin**: pre-installed at `~/.figma-console-mcp/plugin/manifest.json` and auto-registered in Figma Desktop (`%APPDATA%/Figma/settings.json`).
  - Inside Figma Desktop, open any file and launch: **Plugins → Development → Figma Desktop Bridge** (connects via WebSocket on `ws://localhost:9223`..`9232`).
- **Key MCP Tools (`figma-console`)**:
  - **Connection & Status**: `figma_get_status`, `figma_list_open_files`, `figma_navigate`, `figma_reconnect`
  - **Canvas Write / Edit / Execute**: `figma_execute` (arbitrary Plugin API JS on canvas), `figma_create_child`, `figma_clone_node`, `figma_modify_node`, `figma_set_text`, `figma_set_fills`, `figma_set_strokes`, `figma_set_effects`, `figma_set_auto_layout`, `figma_delete_node`, `figma_move_node`, `figma_resize_node`
  - **Variables & Design Tokens (No Enterprise API needed via Desktop Bridge)**: `figma_get_variables`, `figma_create_variable_collection`, `figma_create_variable`, `figma_update_variable`, `figma_setup_design_tokens`, `figma_bind_variable`
  - **Components & Variants**: `figma_instantiate_component`, `figma_create_component`, `figma_combine_as_variants`, `figma_set_instance_properties`, `figma_get_component_for_development`
  - **Prototypes, Motion & Shaders**: `figma_get_prototype_flows`, `figma_set_reactions`, `figma_FlowToMermaid`, `figma_generate_motion_spec`, `figma_apply_shader`
  - **Audit & Parity**: `figma_check_design_parity`, `figma_audit_design_system`, `figma_audit_accessibility`, `figma_capture_screenshot`, `figma_get_console_logs`


## URL Parsing

```python
import re

def parse_figma_url(url):
    """Extract file_key, node_id, team_id from Figma URL."""
    # File: figma.com/design/FILE_KEY/Name?node-id=X-Y
    file_match = re.search(r'figma\.com/(?:design|file)/([a-zA-Z0-9]+)', url)
    node_match = re.search(r'node-id=([0-9]+-[0-9]+)', url)
    team_match = re.search(r'team/([0-9]+)', url)

    return {
        'file_key': file_match.group(1) if file_match else None,
        'node_id': node_match.group(1) if node_match else None,
        'team_id': team_match.group(1) if team_match else None,
    }

# Examples:
# figma.com/design/YOUR_FIGMA_FILE_KEY/Name?node-id=534-901 → file_key=YOUR_FIGMA_FILE_KEY, node_id=534-901
# figma.com/files/team/YOUR_FIGMA_TEAM_ID/recents → team_id=YOUR_FIGMA_TEAM_ID
```

## Python Helper Pattern

```python
import urllib.request, json, sys

sys.stdout.reconfigure(encoding='utf-8')  # CRITICAL on Windows!

def figma_get(path, token):
    """GET request to Figma API."""
    req = urllib.request.Request(f'https://api.figma.com/v1/{path}')
    req.add_header('X-Figma-Token', token)
    resp = urllib.request.urlopen(req)
    return json.loads(resp.read().decode('utf-8'))

# IMPORTANT: Always use `python -X utf8` on Windows to avoid encoding issues
```

## Common Recipes

### List all team projects
```python
projects = figma_get(f'teams/{TEAM_ID}/projects', TOKEN)
for p in projects['projects']:
    print(f"{p['name']} (id: {p['id']})")
```

### List files in a project
```python
files = figma_get(f'projects/{PROJECT_ID}/files', TOKEN)
for f in files['files']:
    print(f"{f['name']} (key: {f['key']}, modified: {f['last_modified'][:10]})")
```

### Get file pages (листы)
```python
data = figma_get(f'files/{FILE_KEY}?depth=1', TOKEN)
for page in data['document']['children']:
    print(f"{page['name']} (id: {page['id']})")
```

### Read all text from a page
```python
data = figma_get(f'files/{FILE_KEY}/nodes?ids={NODE_ID}&depth=10', TOKEN)

def extract_text(node, indent=0):
    if node.get('characters'):
        print(f"{'  '*indent}{node['name']}: {node['characters'][:100]}")
    for child in node.get('children', []):
        extract_text(child, indent+1)

node = data['nodes'][NODE_ID.replace('-', ':')]['document']
extract_text(node)
```

### Export frame as PNG
```python
data = figma_get(f'images/{FILE_KEY}?ids={NODE_ID}&format=png&scale=2', TOKEN)
image_url = data['images'][NODE_ID.replace('-', ':')]
# Download image_url with urllib
```

### Print full node tree
```python
def print_tree(node, indent=0):
    t = node.get('type', '')
    name = node.get('name', '')
    chars = node.get('characters', '')
    prefix = '  ' * indent
    if chars:
        display = chars[:120].replace('\n', ' | ')
        print(f'{prefix}{t}: "{name}" => "{display}"')
    else:
        print(f'{prefix}{t}: "{name}"')
    for c in node.get('children', []):
        print_tree(c, indent + 1)
```

## Known Projects (Example Team)

| Project | ID |
|---------|-----|
| Product App | YOUR_PROJECT_ID_1 |
| Marketing | YOUR_PROJECT_ID_2 |
| Design System | YOUR_PROJECT_ID_3 |

## Known Files

| File | Key | Description |
|------|-----|-------------|
| Brand Kit | YOUR_FIGMA_FILE_KEY | Example Figma file |

## Windows Gotchas

1. **Always** use `python -X utf8` flag for Russian text
2. **Always** add `sys.stdout.reconfigure(encoding='utf-8')` at script start
3. `chcp 65001` does NOT work in bash shell — use Python flag instead
4. Node IDs use `:` in API but `-` in URLs (e.g., `534:901` vs `534-901`)
5. `depth=1` returns only direct children (pages), `depth=10` for full tree
6. `?depth=0` in `/files/` returns no children at all — just metadata

## References (merged skills, 2026-07-18)

- `references/figma-import/SKILL.md` — ex-скилл **figma-import**: Figma-файл как референс (структура фреймов, цвета, типографика, PNG-превью, tokens.css); скрипт `references/figma-import/templates/figma-pull.mjs`; расширенная legacy-версия (styles→CSS токены-трансформ, components, антипаттерны) — `references/figma-import/references/legacy-figma-import.md`. Читай когда дали ссылку на Figma и надо «сделать как тут» / взять токены.
- `references/figma-write-back/SKILL.md` — ex-скилл **figma-write-back**: постинг комментариев в Figma (comment.mjs), обновление Variables из HTML (update-vars.mjs), pre-push hook, workflow «HTML как source-of-truth», этика и антипаттерны. Читай когда надо держать дизайнера в курсе правок HTML.

## Limitations

- **No `/me/files` endpoint** — must go through teams → projects → files
- **No file search** — browse by team/project only
- **REST API is read-mostly** — can't create/move/copy nodes
- **Token expires** — source of truth: `~/.claude/.credentials.master.env` FIGMA_ACCESS_TOKEN, rotated 2026-06-03. If 403 — regenerate at <https://www.figma.com/settings> → Personal access tokens → Generate new token
- **Rate limits** — respect 429 responses, add delays for batch operations
