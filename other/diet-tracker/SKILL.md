---
name: diet-tracker
description: Deterministic diet, nutrition macros, and caloric deficit tracking for Amirulhazym. Enforces ultra-scannable visual WhatsApp layout, strict length ceiling, official label verification, and explicit units.
disable-model-invocation: false
license: MIT
metadata:
  hermes:
    tags: [Diet, Nutrition, ADHD, Health, Dexa, Deficit]
    category: health
    related_skills: [med-tracker, i-have-adhd]
---

# Diet Tracker & Visual WhatsApp Protocol

## 1. Kawalan Panjang & Gaya Ayat (STRICT CEILING)
1. **Had Panjang Ketat:** Maksimum **900 aksara** (1 *bubble* WhatsApp) untuk laporan status/log harian. Terus ke fakta, jangan menulis karangan atau penerangan berjela.
2. **1 Baris Ringkas Per Poin:** Gunakan frasa Bahasa Melayu yang natural, sopan, dan padat (bukan nada kasar/robotik seperti `"Sekarang dah tak relevan"`, dan bukan ayat panjang berbelit).
3. **Sembunyikan Kuliah Teknikal:** **DILARANG** menyelitkan penerangan semakan Atwater `4-4-9`, ulasan *staleness* minit demi minit, syarahan ubat Dexamethasone, atau pecah langkah `Langkah 1, 2, 3` kecuali pengguna bertanya secara khusus (*"macam mana kira?"* atau *"audit kiraan"*).
4. **Setiap Angka Wajib Ada Unit:** Sentiasa tulis unit lengkap (`kcal`, `g`, `mg`, `kg`, `jam`), contoh: `Protein: 70.7 g` (jangan tulis `P 70.7`).
5. **Penjana Laporan WhatsApp Deterministik (`--mode whatsapp`):** Untuk sebarang permintaan *recap*, ringkasan status diet, atau semakan kalori/kesihatan harian di WhatsApp, wajib jalankan `python3 ~/.hermes/scripts/diet_report.py --date YYYY-MM-DD --mode whatsapp` dan gunakan output sebagai sumber kiraan. Jangan anggap output mesti dipaste verbatim: laporan penuh ikut 4 seksyen visual; jika melebihi 900 aksara atau pengguna minta skop sempit (contoh intake sahaja), ringkaskan dalam 4 seksyen padat, kekalkan maklumat yang diminta, jumlah/makro, masa bersumber owner, dan caveat material. Untuk soalan intake sahaja, jangan masukkan burn/TDEE/defisit yang tidak diminta. **JANGAN** gunakan `--mode eod` di WhatsApp.
6. **Sukatan “sudu” kabur:** Jangan senyap-senyap anggap “sudu” sebagai sudu besar. Jika pemilik minta terus log, simpan anggaran sebagai anggaran dengan andaian dan sumber, nyatakan beza jika sudu kecil, dan tanya satu soalan ringkas untuk sahkan; jangan panggil gram/kcal tepat. Guna penukaran khusus produk hanya jika label/rekod produk sepadan.
7. **Exact logging and meal-time binding:** “Make sure log exact” means preserve exactly what was reported, not invent precision. Store only owner-stated timestamps: bind clocks to the correct clause/item; if only “last intake at HH:MM” is given, record item times as null and set only the last-intake anchor to HH:MM. Keep supplements separate from food/calorie totals; record their own stated time. Log estimates for unweighed foods only with explicit anchor/basis and estimated status. After writes, run `diet_report.py --date YYYY-MM-DD --mode whatsapp`, reconcile totals against saved rows, and distinguish estimated calories/macros from exact facts in the reply.
8. **Laluan Data Diet Sebenar (Tiada `scripts/diet_log.py`):** Skrip `scripts/diet_log.py` **TIDAK WUJUD**. Untuk merekod atau membetulkan makanan, baca dan kemas kini terus fail JSON kanonik `~/.hermes/diet-log.json` (berdasarkan tarikh `YYYY-MM-DD`), kemudian sahkan paparan dengan `python3 ~/.hermes/scripts/diet_report.py --date YYYY-MM-DD --mode whatsapp`.

## 2. Susunan Visual WhatsApp (ADHD-Friendly Layout)
Gunakan templat visual berstruktur ini untuk setiap laporan diet supaya mudah diimbas dalam 5 saat:

```text
*Verdict:* [1 ayat padat: jumlah kalori, protein, dan status defisit/baki]

━━━━━━━━━━━━━━━━━━━
📋 *1. LOG MAKANAN (INTAKE)*
• [HH:MM] — [Nama makanan + sukatan]: [X kcal] | Protein [X g] | Karbohidrat [X g] | Lemak [X g]
• *Jumlah Hari Ini:* [X kcal] | Protein [X g] | Karbohidrat [X g] | Lemak [X g] | Natrium [X mg]

━━━━━━━━━━━━━━━━━━━
🧪 *2. STATUS PROTEIN & MAKRO*
• *Protein:* [X g] ([X g/kg]) — [Status vs lantai 70.8 g (1.2 g/kg) & optimum 94.4 g (1.6 g/kg)]
• *Karbohidrat & Lemak:* Karbohidrat [X g] | Lemak [X g] ([X%] kalori)

━━━━━━━━━━━━━━━━━━━
⚖️ *3. TENAGA KELUAR & DEFISIT (BURN)*
• *Berat & BMR:* [X kg] (rekod [YYYY-MM-DD]) | BMR [X kcal]
• *TDEE & Defisit:* TDEE [X kcal] - Intake [X kcal] = *Defisit [X kcal]* (sasaran 1,100 kcal)

━━━━━━━━━━━━━━━━━━━
⚡ *4. TINDAKAN SETERUSNYA*
• [1-2 poin tindakan paling penting: waktu tutup/buka puasa atau cadangan protein ringkas]

Sumber: [URL rasmi]
```

## 3. Protokol Pengesahan Label Rasmi & Ketepatan Kiraan
1. **Cari & Baca Sumber Rasmi Pengeluar Dahulu:** Untuk produk komersial, wajib semak panel nutrisi rasmi laman web pengeluar Malaysia/Singapura (`web_search`, `web_extract` dengan Jina Reader fallback, atau CLI `agent-reach`) sebelum guna anggaran generik, dan letakkan 1 baris URL sumber di hujung jawapan.
2. **Jangan Double-Count Minyak Produk Tin:**
   - Jika minyak tin ditapis/dibilas air: kira nilai isi ikan *drained* sahaja.
   - Jika makan habis tanpa buang minyak: tolak lemak yang sudah terkandung dalam isi ikan *drained* daripada jumlah minyak tin sebelum mengira baki minyak bebas.
3. **Integriti Matematik Defisit & Berat:**
   - Kekalkan kiraan sebenar `Defisit = TDEE - Intake` tanpa sebarang *clamp*. Papar baris amaran `⚠️` ringkas (1 baris) hanya jika protein bawah lantai `1.2 g/kg` (`70.8 g`).
   - Wajib sertakan tarikh timbangan (`measured_date`) pada paparan berat badan.
4. **Ujian 4-4-9 hanya untuk makanan mentah/boleh dibuktikan:** `kcal = 4P + 4C + 9F` ialah ujian bila *kedua-dua* set angka datang daripada satu sumber yang sama. Untuk ayam goreng bersalut/tepung, daging berminyak, rendang/sambal, dan hampir semua hidangan masak, `kcal` lazimnya berpunca daripada *anchor kepadatan* (contoh 260–290 kcal/100 g) manakala P/C/F datang daripada jadual lain (contoh P24.8 F13.2 → 232). Perbezaan ±5–20 kcal itu **dibenarkan dan wajar ditulis**; jangan panggil ia "macro tak kekalkan" dan jangan naikkan/rendahkan kcal untuk supaya ia sepatah. Tulis sebagai `↳ asas: anchor 260 kcal/100 g; P/F dari jadual berbeza → beda ±10% wajar`. Ujian tepat hanya untuk item yang kekalkan nilainya (telur rebus, timun, nasi mentah, protein powder).

## Meal-Time Logging Gate — Explicit Owner Time Only

Before writing a food timestamp, `last_intake_time`, `eating_window_today`, or a fasting anchor:

1. For a disputed or previously recorded clock, inspect the owner's original message before answering or writing: check the current transcript; for earlier messages, use `session_search` and read the matching owner-authored food statement. A log value, assistant wording, message send/receipt time, or unrelated clock elsewhere in the message is not provenance.
2. Require a clock time the owner explicitly linked to eating food. Message send/receipt time, a later “tu je”/“done”, medication or supplement time, meal sequence, typical timing, or a prior-day value is not evidence of when food was eaten.
3. If no matching owner statement exists or times conflict, say the source is absent/unclear; do not infer/subtract an offset, call it “owner-confirmed”, or persist a timestamp/anchor. Ask one concise question before writing. Do not re-ask when the original statement is present and unambiguous.
4. If the owner explicitly requests logging food without giving its time, food rows may be recorded with `time: null`; leave `last_intake_time` and fasting fields unchanged. Never let an untimed row become a fasting anchor.
5. On a time correction, use the exact corrected time, update linked meal timestamps and the anchor, preserve the owner's quote in provenance, and leave calories/macros unchanged for a time-only correction.
6. Label a time `OWNER-REPORTED` only when the owner directly stated that food time. Any retained agent estimate must have provenance starting `UNVERIFIED_AGENT_ESTIMATE` and must not drive fasting calculations.

## 4. Wearable Burn Inputs — 4 Mandatory Rules (Phase 6, 2026-11-16)
1. **Canonical file only:** Baca data jam dari `/home/ubuntu/hermes-huawei-sync/data/latest.json` (hari ini) atau `data/YYYY-MM-DD.json` (sejarah) dengan `fetched_at`.
2. **Settling window:** Label `[PRELIMINARY]` jika `sync_settling == true`.
3. **Modality provenance:** Nyatakan nama senaman hanya jika disahkan pengguna atau ada dalam `workout_annotations.json`.
4. **One weight, one BMR, both dynamic:** Guna `body_weight_kg` + `body_weight_measured_date` dan `tdee_calibration.bmr_kcal` (`1441 kcal` pada `59.0 kg`).
