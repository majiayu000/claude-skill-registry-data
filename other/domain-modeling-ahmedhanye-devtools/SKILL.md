---
name: domain-modeling
description: Define domain terms, GLOSSARY.md entries, and ADRs. Use when settling or changing domain terminology, editing GLOSSARY.md, or writing an ADR, not when only reading them.
---

## Workflow

1. **Load domain sources.** Read `GLOSSARY.md` (repository root) and `ARCHITECTURE.md` (which indexes system-wide ADRs).
2. **Challenge and test terms during discussion.**
   - Call out terms conflicting with `GLOSSARY.md` immediately and ask which meaning holds.
   - Propose precise canonical terms when language is vague or overloaded.
   - Invent concrete scenarios to stress-test domain relationships and boundaries, and cross-reference claims against live code.
3. **Update `GLOSSARY.md` inline (or defer during planning/decision runs).** During implementation or standalone modeling, read [`references/glossary-format.md`](references/glossary-format.md) and add each resolved term under its matching section heading immediately. During read-only planning or decision runs, leave `GLOSSARY.md` and ADRs untouched and list updates under `Domain doc follow-ups`.
4. **Offer ADRs sparingly.** When a hard-to-reverse decision crystallizes, read [`references/adr-format.md`](references/adr-format.md) before offering an ADR.

## Notes

- Use this skill only when changing the domain model, not when merely reading `GLOSSARY.md` or ADRs for vocabulary.
- Create `GLOSSARY.md` or ADR files only when concrete entries are ready to write.
