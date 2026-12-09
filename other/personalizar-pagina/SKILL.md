---
name: personalizar-pagina
description: Writes the user's capture page and thank-you page (business name, headline, subheadline, the three reasons, button, colors) from a short interview about their business. Use when the user wants their page, texts, offer, button, logo initials or colors changed.
---

# Personalizar a página

Everything to change is marked `PERSONALIZAR`:
- **Texts:** `index.html` (capture page) and `obrigado.html` (thank-you page). Business name (top, footer, tab title),
  the initials in the square logo, the label above the headline, the headline (`h1`), the subheadline, the three
  reasons, the form title, the button, the `<title>` and the descriptions in `<head>`.
- **Colors:** `pagina/marca.css`, four lines (brand, brand darker for hover, background, text).

Keep the form fields (`id` and `name`), the hidden `empresa_site` field, the script tags and `pagina/pagina.css`
structure. Change text and colors only, unless the user asks for more.

## A entrevista (one question at a time, short)
1. O nome do negócio.
2. O que você vende, e para quem.
3. O que a pessoa ganha ao deixar o contato (um orçamento, uma consulta, uma condição, tirar uma dúvida…).
4. Três motivos concretos para alguém te chamar (resultados, prazos, garantias reais). Nada inventado: se faltar, ask.
5. A cor da marca (hex, or "a cor do logo", and you suggest one, plus a darker shade for hover). Default stays if they
   don't care.

## Como escrever
- **Headline:** what they solve, for whom, in one sentence, no hype, no invented numbers.
- **Subheadline:** what happens next ("Conte o que você procura e a gente te chama no WhatsApp").
- **Reasons:** three short lines, concrete, from their answers.
- **Button:** an action ("Quero meu orçamento", "Falar com um especialista").
- **Title and description** in `<head>` (Google and WhatsApp previews): name + promise.
- **Thank-you page:** confirms, and says when and how they'll be contacted.
- Never claim results, prices or guarantees the user didn't give you. Check contrast: white text must read on the brand
  color (the button).

## Depois
- Show the texts in chat before writing; adjust; then edit the files.
- `npm run check`. If `npm run local` is running, the page updates by itself: ask them to look. Otherwise start it
  (skill `rodar-local`).
- Online already? Deploy only with their OK (`npm run deploy`).
- Commit to their private repository, with their OK.
