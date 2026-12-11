---
name: patterns
description: "Dà accesso ai pattern di produzione di Memoteca (16 gotcha verificati: Laravel, Node, Flutter+Stripe, Socket.io, Docker, Cloudflare, multi-tenant, SSO, push FCM, webhook di pagamento) e al workflow dei task comuni (agente per ogni task). Da usare prima di scrivere codice di backend, mobile, deploy o integrazioni, e quando un agente rimanda ai pattern. NON da usare per task che non toccano questi stack."
---

# Pattern e workflow di Memoteca

Questa skill contiene i percorsi dei file di riferimento. Leggili con lo strumento Read quando il task tocca l'argomento.

| File | Contenuto |
|------|-----------|
| `${CLAUDE_SKILL_DIR}/../../patterns/patterns.md` | 16 pattern generalizzati, ognuno con sintomo, causa e fix verificato |
| `${CLAUDE_SKILL_DIR}/../../patterns/field-notes-it.md` | Convenzioni personali dell'autore (deploy, naming, VPS), in italiano: un esempio, non un consiglio |
| `${CLAUDE_SKILL_DIR}/../../workflows/common-tasks.md` | Matrice task, agente primario e di supporto, sequenze operative |

## Come usarli

1. Leggi `patterns.md` prima di scrivere codice nello stack del task. Cerca per titolo: Laravel, Node.js, Flutter, Stripe, Socket.io, Docker, Cloudflare, SSO, push, webhook.
2. Leggi `field-notes-it.md` solo se il progetto segue quelle convenzioni.
3. Leggi `common-tasks.md` per scegliere l'agente e la sequenza.
4. Se un file non si apre, dillo: non ricostruire il pattern a memoria.

## Nota sui percorsi

I file stanno accanto alla skill: due cartelle sopra, in `patterns/` e `workflows/`. Il percorso funziona sia con il plugin sia con `scripts/install.sh` (in quel caso sono `~/.claude/patterns/` e `~/.claude/workflows/`).
