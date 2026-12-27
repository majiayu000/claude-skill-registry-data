#!/usr/bin/env node
// DraPub Agent Skill helper. Zero dependencies, Node 18+ (global fetch).
// Reads DRAPUB_API_KEY (and optional DRAPUB_API_BASE_URL) from the environment;
// never pass the key on the command line or write it into project files.
//
// Usage: node drapub.mjs <command> [args] [--flags]
//   whoami                         verify the key and list reachable knowledge bases
//   kbs                            list knowledge bases
//   search <query> [--kb id[,id]] [--limit n]
//   docs --kb id [--keyword text] [--page n] [--page-size n]
//   read <knowledge_id> [--max-chars n]
//   ask <question> [--kb id[,id]]  synthesized answer with citations (uses model credits)
//   skills                         list workspace skills
//   skill <skillKey>               full instructions + resources of one skill
//   ip [profile_id]                IP positioning profile(s)
// Add --json to print the raw API payload.

const VERSION = '1.0.0'
const baseUrl = (process.env.DRAPUB_API_BASE_URL || 'https://api.drapub.com').replace(/\/+$/, '')
const apiKey = (process.env.DRAPUB_API_KEY || '').trim()

const [, , command, ...rest] = process.argv
const { positional, flags } = parseArgs(rest)

const commands = { whoami, kbs, search, docs, read, ask, skills, skill, ip, help, version }

main().catch((error) => {
  console.error(`drapub: ${error instanceof Error ? error.message : String(error)}`)
  process.exit(error?.exitCode ?? 1)
})

async function main() {
  const run = commands[command || 'help']
  if (!run) fail(`unknown command "${command}". Run: node drapub.mjs help`, 2)
  if (!['help', 'version'].includes(command || 'help') && !apiKey) {
    fail(
      'DRAPUB_API_KEY is not set. Create a key at https://app.drapub.com (Settings → API Key), then run:\n' +
        '  export DRAPUB_API_KEY="dp_live_..."',
      3
    )
  }
  await run()
}

async function whoami() {
  const items = await listKnowledgeBases()
  print({ ok: true, baseUrl, knowledgeBases: items.length }, () =>
    `Connected to ${baseUrl}. ${items.length} knowledge base(s) reachable.`
  )
}

async function kbs() {
  const items = await listKnowledgeBases()
  print(items, () =>
    items.length
      ? items.map((kb) => `${kb.id}\t${kb.name}${kb.knowledge_count != null ? `\t${kb.knowledge_count} docs` : ''}`).join('\n')
      : 'No knowledge bases are visible to this key.'
  )
}

async function search() {
  const query = positional.join(' ').trim()
  if (!query) fail('usage: search <query> [--kb id[,id]] [--limit n]', 2)
  const body = { query }
  const kbIds = listFlag('kb')
  if (kbIds.length) body.knowledge_base_ids = kbIds
  if (flags.limit) body.match_count = toInt(flags.limit, 'limit')
  const results = unwrap(await request('POST', '/v1/knowledge-search', body)) || []
  print(results, () =>
    results.length
      ? results
          .map((r, i) =>
            `[${i + 1}] ${r.knowledge_title || r.knowledge_filename || 'Untitled'} (knowledge_id=${r.knowledge_id}, score=${round(r.score)})\n${clip(r.content, 800)}`
          )
          .join('\n\n')
      : 'No matching chunks.'
  )
}

async function docs() {
  const kb = listFlag('kb')[0]
  if (!kb) fail('usage: docs --kb <knowledge_base_id> [--keyword text]', 2)
  const query = new URLSearchParams({
    page: String(flags.page ? toInt(flags.page, 'page') : 1),
    page_size: String(flags['page-size'] ? toInt(flags['page-size'], 'page-size') : 50),
  })
  if (flags.keyword) query.set('keyword', String(flags.keyword))
  const payload = await request('GET', `/v1/knowledge-bases/${encodeURIComponent(kb)}/knowledge?${query}`)
  const items = unwrap(payload) || []
  print(payload, () =>
    items.length
      ? items.map((d) => `${d.id}\t${d.title || d.file_name || 'Untitled'}\t${d.parse_status || ''}`).join('\n') +
        (payload.total != null ? `\n(${items.length} of ${payload.total})` : '')
      : 'No documents.'
  )
}

async function read() {
  const id = positional[0]
  if (!id) fail('usage: read <knowledge_id> [--max-chars n]', 2)
  const meta = unwrap(await request('GET', `/v1/knowledge/${encodeURIComponent(id)}`)) || {}
  const chunks = []
  for (let page = 1; page <= 50; page += 1) {
    const payload = await request('GET', `/v1/chunks/${encodeURIComponent(id)}?page=${page}&page_size=200`)
    const items = unwrap(payload) || []
    chunks.push(...items)
    const total = Number(payload?.total ?? 0)
    if (!items.length || (total && chunks.length >= total)) break
  }
  chunks.sort((a, b) => (a.chunk_index ?? 0) - (b.chunk_index ?? 0))
  const text = chunks
    .filter((c) => !c.chunk_type || c.chunk_type === 'text')
    .map((c) => c.content)
    .join('\n')
  const max = flags['max-chars'] ? toInt(flags['max-chars'], 'max-chars') : 60000
  const result = { id, title: meta.title || meta.file_name || '', source: meta.source || '', text: clip(text, max) }
  print(result, () => `# ${result.title || id}\n(knowledge_id=${id}${result.source ? `, source=${result.source}` : ''})\n\n${result.text}`)
}

async function ask() {
  const question = positional.join(' ').trim()
  if (!question) fail('usage: ask <question> [--kb id[,id]]', 2)
  const args = { question }
  const kbIds = listFlag('kb')
  if (kbIds.length) args.knowledge_base_ids = kbIds
  const result = await mcpCall('ask', args)
  print(result, () => mcpText(result))
}

async function skills() {
  const items = unwrap(await request('GET', '/v1/client-console/skills')) || []
  const enabled = items.filter((s) => s.enabled !== false)
  print(enabled, () =>
    enabled.length
      ? enabled.map((s) => `${s.skillKey}\t${s.name}${s.description ? `\t${clip(s.description, 120)}` : ''}`).join('\n')
      : 'No skills in this workspace.'
  )
}

async function skill() {
  const key = positional[0]
  if (!key) fail('usage: skill <skillKey>', 2)
  const value = unwrap(await request('GET', `/v1/skills/by-key/${encodeURIComponent(key)}`))
  if (!value) fail(`skill "${key}" not found. Run: node drapub.mjs skills`, 4)
  print(value, () => {
    const resources = Array.isArray(value.resources) ? value.resources : []
    const lines = [`# ${value.name || key} (${value.skillKey || key})`]
    if (value.description) lines.push('', value.description)
    lines.push('', '## Instructions', '', value.instructions || '(empty)')
    if (resources.length) {
      lines.push('', '## Resources')
      for (const r of resources) lines.push(`- ${r.path || r.name}${r.encoding ? ` (${r.encoding})` : ''}`)
      lines.push('', 'Re-run with --json to read resource contents.')
    }
    return lines.join('\n')
  })
}

async function ip() {
  const id = positional[0]
  const payload = unwrap(await request('GET', id ? `/v1/ip-profiles/${encodeURIComponent(id)}` : '/v1/ip-profiles'))
  const profiles = id ? [payload?.profile ?? payload].filter(Boolean) : payload?.items ?? payload ?? []
  print(profiles, () =>
    profiles.length
      ? profiles
          .map((p) =>
            [
              `# ${p.name || 'IP'} (id=${p.id})`,
              p.positioning && `定位：${p.positioning}`,
              p.audience && `受众：${p.audience}`,
              p.voice && `语气：${p.voice}`,
              p.details && Object.keys(p.details).length ? `详情：${JSON.stringify(p.details, null, 2)}` : '',
            ]
              .filter(Boolean)
              .join('\n')
          )
          .join('\n\n')
      : 'No IP profile yet. Ask the user to set it up in DraPub → IP 经营.'
  )
}

function help() {
  const text = []
  text.push(`drapub.mjs ${VERSION}`)
  text.push('Commands: whoami | kbs | search <q> [--kb id] | docs --kb id | read <knowledge_id> | ask <q> | skills | skill <key> | ip [id]')
  text.push('Env: DRAPUB_API_KEY (required), DRAPUB_API_BASE_URL (default https://api.drapub.com). Add --json for raw output.')
  console.log(text.join('\n'))
}

function version() {
  console.log(VERSION)
}

async function listKnowledgeBases() {
  return unwrap(await request('GET', '/v1/knowledge-bases')) || []
}

async function request(method, path, body) {
  const response = await fetchWithRetry(`${baseUrl}${path}`, {
    method,
    headers: {
      authorization: `Bearer ${apiKey}`,
      accept: 'application/json',
      ...(body ? { 'content-type': 'application/json' } : {}),
      'user-agent': `drapub-agent-skill/${VERSION}`,
    },
    body: body ? JSON.stringify(body) : undefined,
  })
  const text = await response.text()
  let payload = null
  try {
    payload = text ? JSON.parse(text) : null
  } catch {
    payload = { raw: text }
  }
  if (!response.ok || payload?.success === false || payload?.ok === false) {
    const message =
      (typeof payload?.error === 'string' ? payload.error : payload?.error?.message) || payload?.message || `HTTP ${response.status}`
    const hint =
      response.status === 401
        ? ' — the API key is invalid or expired; create a new one in DraPub → Settings → API Key.'
        : response.status === 403
          ? ' — this key is not allowed to do that (capability or knowledge-base scope). Adjust the key in DraPub settings.'
          : ''
    const error = new Error(`${method} ${path} failed: ${message}${hint}`)
    error.exitCode = response.status === 401 || response.status === 403 ? 3 : response.status === 404 ? 4 : 1
    throw error
  }
  return payload
}

async function mcpCall(name, args) {
  const response = await fetchWithRetry(`${baseUrl}/v1/mcp`, {
    method: 'POST',
    headers: {
      authorization: `Bearer ${apiKey}`,
      'content-type': 'application/json',
      accept: 'application/json, text/event-stream',
      'user-agent': `drapub-agent-skill/${VERSION}`,
    },
    body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name, arguments: args } }),
  })
  const text = await response.text()
  if (!response.ok) fail(`MCP ${name} failed: HTTP ${response.status} ${clip(text, 300)}`, response.status === 401 || response.status === 403 ? 3 : 1)
  const message = parseRpc(text)
  if (message?.error) fail(`MCP ${name} failed: ${message.error.message}`)
  if (message?.result?.isError) fail(`MCP ${name} failed: ${mcpText(message.result)}`)
  return message?.result
}

function parseRpc(text) {
  const trimmed = text.trim()
  if (trimmed.startsWith('{')) return JSON.parse(trimmed)
  // Streamable HTTP may answer with an SSE stream; the last data line carries the response.
  const data = trimmed
    .split('\n')
    .filter((line) => line.startsWith('data:'))
    .map((line) => line.slice(5).trim())
  return data.length ? JSON.parse(data[data.length - 1]) : null
}

function mcpText(result) {
  return (result?.content || [])
    .filter((c) => c.type === 'text')
    .map((c) => c.text)
    .join('\n')
}

async function fetchWithRetry(url, init) {
  try {
    return await fetch(url, init)
  } catch (error) {
    // One retry for transient network errors only; never loop.
    await new Promise((resolve) => setTimeout(resolve, 800))
    try {
      return await fetch(url, init)
    } catch {
      fail(`cannot reach ${baseUrl}: ${error instanceof Error ? error.message : String(error)}`, 7)
    }
  }
}

function unwrap(payload) {
  return payload && typeof payload === 'object' && 'data' in payload ? payload.data : payload
}

function print(value, human) {
  if (flags.json) console.log(JSON.stringify(value, null, 2))
  else console.log(human())
}

function parseArgs(argv) {
  const positional = []
  const flags = {}
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i]
    if (arg.startsWith('--')) {
      const [name, inline] = arg.slice(2).split('=', 2)
      if (inline !== undefined) flags[name] = inline
      else if (argv[i + 1] && !argv[i + 1].startsWith('--')) flags[name] = argv[++i]
      else flags[name] = true
    } else positional.push(arg)
  }
  return { positional, flags }
}

function listFlag(name) {
  const value = flags[name]
  if (!value || value === true) return []
  return String(value).split(',').map((v) => v.trim()).filter(Boolean)
}

function toInt(value, name) {
  const n = Number.parseInt(String(value), 10)
  if (!Number.isFinite(n) || n <= 0) fail(`--${name} must be a positive integer`, 2)
  return n
}

function clip(value, max) {
  const text = String(value ?? '')
  return text.length > max ? `${text.slice(0, max)}…` : text
}

function round(value) {
  return typeof value === 'number' ? Math.round(value * 1000) / 1000 : value
}

function fail(message, exitCode = 1) {
  const error = new Error(message)
  error.exitCode = exitCode
  throw error
}
