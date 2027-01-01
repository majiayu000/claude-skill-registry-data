---
name: minecraft-story
description: Bikin video cerita Minecraft format "In this world / In this town" (fiktif, vertikal) yang dirender penuh di Remotion + three.js tanpa membuka game. Satu sutradara (sesi utama) memimpin - script dari user dikunci apa adanya (atau ditulis sekali dari ide) → cast + VO terkunci → shotlist → dunia W0 → STORYBOARD bergambar (gate) → keying per section paralel + rencana suara → draft (gate) → final 2K 60 fps + stems + captions + paket publish. Durasi = durasi VO. Pakai saat user minta video cerita Minecraft "in this world/town".
---

# Minecraft Story — satu sutradara, storyboard dulu

Lanjutkan dari tahap terakhir yang disetujui dalam STATE.md jika tersedia. Pertahankan naskah dan VO yang sudah dikunci. Gunakan folder output baru untuk setiap render. Pisahkan pembersihan file dari proses render dan batasi perubahan pada proyek yang ditugaskan.

Kamu **SUTRADARA**. Semua keputusan kreatif milikmu: shotlist, storyboard, kamera, transisi, arah suara. Subagent
hanya mengeksekusi. Hanya ada dua gate: **STORYBOARD** dan **DRAFT**. Di luar itu berhenti hanya untuk hal yang
memakai uang (kredit ElevenLabs, layanan berbayar) atau kalau engine tidak ada (R0).

Baca dulu: `RULES.md` (HARD LIMITS + format script). Sebelum S3 dan S5: `CINEMATOGRAPHY.md`. Fitur engine:
`ENGINE_API.md`. `gold/LESSONS.md` + `gold/ANTI.md` sebelum S3.

`SKILL = ~/.claude/skills/minecraft-story`. Semua perintah dijalankan dari root repo (tempat
`projects/`). Skrip `scripts/mcshort/` dan `scripts/mccheck/` ada di repo; skrip `SKILL/scripts/` ada di skill.

## Agent
| Agent | Model | Kapan | Menulis |
|---|---|---|---|
| sutradara (sesi utama) | model sesi | selalu | semua file kreatif + blocking |
| `script-writer` | opus | S1, hanya kalau user tidak memberi script | SCRIPT.md |
| `formula-analyst` | opus | opsional, hanya kalau user memberi script referensi | FORMULA.md |
| `mc-builder` | opus | S4: role `world` selalu, role `fx` hanya kalau ada item BUILD | dunia, anchor, FX baru |
| `mc-keyer` | opus | S6, satu per section, semua dalam SATU pesan, background | key section-nya |
| `sound-designer` | sonnet | S6, paralel dengan keyer | `audio/SOUND_PLAN.md`, sumber SFX/musik |
| `packager-qa` | haiku | S8 | PUBLISH.md, captions.srt, QA.md |

Agent terpasang dari `SKILL/agents/` dengan `node SKILL/scripts/install.mjs`; cek `node SKILL/scripts/doctor.mjs`
→ 0 FAIL. Paralel dibagi **per section** (potongan waktu video), bukan per bidang: posisi figur dan posisi lensa
adalah satu keputusan, jadi kamera tidak punya agent sendiri.

## Sesi, STATE, OWNER
Satu short = tiga sesi sutradara: **pre** (S0–S5, berakhir di GATE STORYBOARD), **build** (S6–S7, berakhir di GATE
DRAFT), **finish** (S8). Dengan gate per section (S5 f) pre dan build bertumpuk; batasnya tetap GATE STORYBOARD
terakhir dan GATE DRAFT. `projects/<slug>/STATE.md` (≤ 40 baris: `Mode gate:`, gate yang lolos, file kunci,
keputusan user, yang terbuka, langkah berikut, biaya) ditulis **setiap kali sebuah gate lolos atau sebuah keyer
melapor**, bukan hanya di akhir sesi: konteks bisa habis kapan saja (proof run _sbtest: STATE baru ditulis di akhir).
Biaya: `python scripts/mcshort/token_report.py since <mulai short>` di akhir S5, S7 dan S8; % mingguan ditulis ke STATE
dan disebut ke user dalam satu baris. Sesi berikut membaca SKILL.md + STATE.md, bukan transcript lama. `projects/<slug>/OWNER` = nama sesi yang sedang menulis; sesi lain hanya membaca.

## R0 — Engine (sekali per repo)
Harus ada: `src/minecraft/` (`McShort.tsx`, `VoxelWorld.tsx`, `McPost.tsx`, `Actors.tsx`, `mobs/`, composition
`McShort` di `src/Root.tsx`), `scripts/mccheck/` (mcq, gate, sets), `scripts/mcshort/`, tekstur di
`public/mc-preview/` (dari Minecraft Java milik user), `remotion.config.ts` dengan `setChromiumOpenGlRenderer("angle")`.
Tidak ada → engine dari repo publik shorts-studio-skills, folder `engines/minecraft/`: salin, `npm install` (versi
paket jangan di-upgrade), tekstur `python -I tools/mc_extract.py --jar <versions/<ver>/<ver>.jar>`, tes
`python demo/build_demo.py` + render `McDemo`. User tidak punya `.jar` atau tes gagal → **BERHENTI** dan jelaskan
(HARD LIMITS 8).

## S0 — Intake
`python scripts/gold/gold_check.py due` (ada yang due → tawarkan cek 7 hari dulu, lihat S8). Tanya SEKALIGUS:
1. Script: sudah ada (tempel / path) atau ditulis dari ide (+ script referensi kalau ada → `refs/`).
2. Skin: path PNG per karakter (nama file = id aktor = slug nama, mis. `ruby`, `kid1`).
3. Sumber VO: suara user (`audio/vo.wav`) atau ElevenLabs (minta OK sebelum memakai kredit).
Tulis `STATE.md`. Yang sudah dijawab di prompt tidak ditanya lagi.

## S1 — Script
- **Dari user = TERKUNCI.** Simpan apa adanya ke `SCRIPT.md` (format RULES.md; boleh menambah `Bxx | ` di depan
  baris, kata tidak diubah satu huruf). Tidak ada analisa formula, konsep, originality check, skor, cek VOICE, atau
  cek jumlah kata. Kalimat yang sulit divisualkan = tugas shotlist, bukan alasan mengusulkan revisi.
- **Tidak ada script**: `script-writer` satu kali jalan (dengan FORMULA.md dari `formula-analyst` kalau user memberi
  referensi). User membaca, lanjut. Revisi hanya kalau user minta.
- Satu baris info: `node SKILL/scripts/word_count.mjs projects/<slug>/SCRIPT.md` (kata + estimasi), dan satu baris
  `SERIES_LOG.md` (+ satu baris peringatan kalau mirip 3 short terakhir). Tidak pernah memblokir.

## S2 — Cast + VO
1. `CAST.md`: id | skin | tinggi | peran | ciri yang wajib terbaca. Cek skin:
   `node SKILL/scripts/check_skin.mjs projects/<slug>/assets/skins/`.
2. `audio/vo.wav`: suara user, atau ElevenLabs setelah OK. VO mengalir; jeda panjang dipotong lembut dari suaranya.
3. `audio/words.json` (`[{w,s,e}]`) dari alignment audio asli (`python scripts/words_from_voice.py` / faster-whisper),
   bukan dibagi rata. ElevenLabs: cek kata di akhir kalimat (sering 0.3–0.6 s terlambat). Frame = `round(s*30)`.
4. `audio/TIMING.md` per beat. Durasi video = durasi VO terkunci (`word_count.mjs --audio` sebagai info).

## S3 — Shotlist (isi saja, belum gaya)
`SHOTLIST.md` menjawab "apa yang penonton lihat di kata ini". Kamera dan framing TIDAK diputuskan di sini.
- **World W0**: satu dunia bersama (tanpa set palsu per shot): zona dengan koordinat, arah depan, titik berdiri,
  tabel **Stages** (varian blok per tahap cerita). Nama anchor/kamera ditulis dalam backtick (`ruby_plaza`, `HIGH`).
- **Cast**: id kanonik (sama dengan CAST.md).
- **Shots**: `| id | beat | a-b (n f) | @word(f) ... | where | trans | picture | cast | build |`
  - `a-b` dari `words.json`, shot bersambung mulai frame 0; `@word(f)` = frame kata; `where` = zona/anchor W0 (dalam
    backtick); `trans` = `-` sampai S5; `picture` = APA yang terlihat; `build` = EXISTS / REUSE / BUILD + id item.
- **New build items**: tiap item EXISTS (ada di ENGINE_API "FX already built"), REUSE (contoh di FX.md short lama),
  atau BUILD (benar-benar baru, dengan id `R1..Rn`).
- Cek mekanis: `python scripts/mcshort/check_shotlist.py <slug>` (cue vs words.json, celah/tumpang tindih, anchor +
  cast dikenal). FAIL diperbaiki sendiri sampai 0 FAIL. Tidak ada skor.

## S4 — Dunia + FX
1. `python scripts/mcshort/new_project.py <slug>` → `anim/project.json` (section ≤ 5 shot; geser batasnya ke batas
   sekuens kalau perlu), `anim/autokey.json` (kerangka), `anim/hooks.py`, `anim/KEYING_BRIEF.md`, dua baris
   composition untuk `src/Root.tsx`: **tempel sekarang, wajib** (cek `grep -n '"<Comp>"' src/Root.tsx`), karena
   render_draft/final butuh composition dengan durasi short ini. Isi bagian cerita KEYING_BRIEF (≤ 1.5k token).
   Hanya untuk salinan tes (`_sbtest`) boleh numpang composition short asal yang durasinya sama + `--base
   mc-preview/<slug>/short`; tulis itu di STATE.
2. `subagent_type: mc-builder`, background, satu pesan: `<slug> world` (selalu) dan `<slug> fx` + id item BUILD
   (hanya kalau ada). Hasil: W0 + varian stage, `sets/anchors.json` (anchor, titik berdiri, kamera bernama), SETS.md,
   still bukti; FX baru + FX.md.
   Sebelum menulis item BUILD fx: `grep -n '^| B' FX_BACKLOG.md`. Kartu yang butuh baris backlog → item BUILD dengan
   id itu (mc-builder menghapus barisnya setelah jadi). Baris backlog lain TIDAK dibangun kecuali user minta
   ("kerjakan backlog FX").
3. Setelah builder: `python scripts/mcshort/catalog.py` (ENGINE_API ikut fitur baru), cek `git status`/diff,
   `python scripts/mccheck/sets.py <slug>` → 0 FAIL, `check_shotlist.py <slug>` lagi (anchor sekarang dari anchors.json).

## S5 — Storyboard (inti; sutradara sendiri)
**a. Sekuens.** Bagi video jadi 3–6 sekuens. Tiap sekuens: satu ide visual (mis. "kamera makin rendah dan dekat,
ruang makin sempit"), energi kamera, look, ritme ukuran shot. Tulis juga **busur kamera** seluruh video: bagaimana
gambar berubah dari hook ke twist ke penutup.

**b. Kartu per shot** di `STORYBOARD.md`:
```
### S12 · f 1840–1921 · "...the WALL starts to crack"
Tujuan   : satu kalimat, apa yang harus dipahami atau dirasakan penonton
Subjek   : apa yang wajib terbaca di layar HP
Frame    : komposisi awal → komposisi akhir
Kamera   : dari mana, gerak, mulai di kata apa, alasan geraknya
Staging  : siapa di mana, hadap ke mana; lapisan depan / tengah / belakang
Look     : waktu, cahaya, grade
Sambung  : transisi masuk + kenapa; kaitan ke shot sebelum/sesudah (arah layar, arah pandang, match cut)
Suara    : SFX atau perubahan musik yang jatuh di shot ini
```
Transisi kartu ditulis juga ke kolom `trans` SHOTLIST (HC / SD / XD).

**c. Blocking.** Tiap kartu langsung jadi entri di `anim/autokey.json`: `cam` (`from` + `move`/`moves`, mulai di
`@word`), `figs` di anchor dengan `facing`/`look`, `compose` (see / min / count / open) sesuai Subjek kartu, `raw` untuk
look. **Belum ada act.** Lalu:
```
python scripts/mcshort/autokey.py <slug> --spec projects/<slug>/anim/autokey.json --base storyboard
python scripts/mcshort/keys.py board <slug>
node   scripts/mcshort/render_key.mjs <slug> storyboard
python scripts/mcshort/keys.py boardsheet <slug>
```
Baris pertama mengunci semua shot sekaligus dan menjalankan gate (FAIL teknis diperbaiki sekarang, bukan di keying).
Hasil: `out/<slug>/storyboard/board_*.png` berurutan cerita, label id + kata VO. Per shot: still `a` (awal), sampai 2
still tengah `m-<kejadian>` (label cyan: bolt, wave setengah jalan, pintu terbuka, boom, titik `see` bernama pada
katanya) dan `z` (akhir). Kejadian yang tidak muncul sebagai still tengah tidak dipasang di `raw`/`see` blocking.
Ulang sebagian: `autokey.py <slug> 31-39 ...` hanya meng-key ulang shot itu; shot lain di base `storyboard` dipertahankan
(`--fresh` = semua shot lain jadi placeholder). Daftar sid: `26,27`, `26 27` atau `26-30`; sid yang tidak ada = FAIL.

**c2. Kelayakan kartu (sebelum d).** Board hanya menunjukkan awal dan akhir shot, jadi kartu yang tidak bisa dieksekusi
baru ketahuan di keying (proof run _sbtest: 31 grid terlalu besar, 32 framing, 33 ring keluar safe zone, 37 timing
band, 39 witch tertutup kandang, semua diubah keyer). Buktikan setiap kartu bisa jalan sekarang:
- Setiap hal di **Subjek** = satu entri `compose.see` di frame saat ia harus terbaca (`"f": ["@word", ...]`): figur
  dengan `id` + `min`, benda/tempat dengan `name` + `at`. Kerumunan = `count`.
- Kejadian di tengah shot yang diandalkan kartu (bolt, wave, pintu, patch, ledakan) = di `raw` pada `@word`-nya, plus
  satu `see` titik di frame itu, supaya gate mengecek ia terlihat, tidak terhalang, dan di dalam safe zone.
- Gate base `storyboard` harus 0 FAIL termasuk SEE / SEE_SMALL / COUNT. Subjek yang tidak bisa lulus (terhalang
  geometri, figur terlalu kecil, keluar safe zone) = **ubah kartunya sekarang** dan sebut di GATE sebagai "kartu diubah",
  jangan diserahkan ke keyer.
- Ukuran benda yang terlihat dari dekat (grid, item, rod di depan lensa) dicek di still akhir, bukan ditebak.

**d. Nilai board sendiri sebelum menunjukkan** (pertanyaan, bukan checklist):
- Dengan suara dimatikan, apakah ceritanya terbaca dari gambar saja?
- Ada dua shot bersebelahan yang terlihat sama (ukuran, sudut, tinggi kamera)?
- Subjek tiap shot terbaca dalam ukuran layar HP?
- Penonton tahu di mana mereka berada sebelum masuk close-up?
- Twist mendapat gambar paling kuat di video?
Perbaiki kartu + blocking, render ulang hanya shot yang berubah (`render_key.mjs <slug> storyboard <sid,sid>`).

**e. GATE STORYBOARD:** tunjukkan board + ringkasan sekuens + busur kamera + 3 shot paling berisiko. Setelah user
setuju: `SHOTLIST.md`, `STORYBOARD.md`, `anim/autokey.json`, `SCRIPT.md`, `CAST.md`, `audio/` jadi **BACA SAJA**.
Akhiri sesi "pre".

**f. Kapan berhenti (aturan gate).** Dua mode, dicatat di STATE.md baris `Mode gate:`.
- **Per section (default).** Busur kamera + sekuens disetujui sekali di awal (board kosong boleh, cukup teks). Lalu
  tiap section (potongan yang sama dengan keyer): kartu → blocking → c2 → board → GATE section itu. Setelah OK,
  keyer section itu boleh langsung jalan di background (S6) sambil storyboard section berikut dibuat. Kartu section
  yang sudah OK jadi BACA SAJA; section berikut tidak boleh mengubahnya tanpa bertanya.
- **Tanpa berhenti.** User bilang "langsung kerjakan", "terus saja", "jangan berhenti" (proof run _sbtest:
  "langsung kerjakan 5 langkah") → sisa storyboard + keying jalan tanpa gate. Catat di STATE: `Mode gate: tanpa
  berhenti sejak section <n> (user, <tanggal>)`. Di akhir: satu laporan dengan semua board + daftar kartu yang
  diubah. Tetap BERHENTI dan bertanya kalau: Tujuan atau Subjek kartu harus berubah (bukan hanya kamera), beat cerita
  dihapus (mis. witch S39), HARD LIMIT tidak bisa dipenuhi, kredit berbayar, atau hapus/timpa file milik user.
- **GATE DRAFT selalu berhenti**, di mode apa pun.

## S6 — Keying ‖ rencana suara (satu pesan, semua background)
- `subagent_type: mc-keyer`, satu per section, prompt baris 1 = `<slug> <n>` (+ catatan per section kalau perlu).
  Keyer mengeksekusi storyboard: menyalin entri blocking shot-nya ke `anim/autokey/sec<n>.json`, menambah akting,
  timing, FX, dan menghaluskan gerak. Ukuran shot, sudut, subjek, dan tujuan kartu tidak diubah; kartu yang tidak
  bisa dicapai dilaporkan.
- `subagent_type: sound-designer`, prompt `<slug>`: `audio/SOUND_PLAN.md` (peta musik per sekuens, daftar SFX + sumber,
  cue terikat ke `@word` atau kejadian shot) dan sumbernya di `audio/`. Sekali untuk **seluruh** video, setelah semua
  kartu disetujui. Kartu yang berubah sesudahnya (beat dihapus, kejadian pindah) → sound-designer lagi untuk shot itu
  saja (baris 2 prompt: `shots <sid,sid>`).
- Laporan keyer menyebut shot terbuka → mc-keyer BARU untuk sisa itu (dari `out/<slug>/key-<n>/STATUS.txt`).
- Laporan keyer "NEW features needed" / STATUS.txt → satu baris di `FX_BACKLOG.md` per kebutuhan (sudah ada →
  tambah sid ke "Seen in"). Shot itu tetap dikunci dengan workaround; renderer tidak disentuh di S6.
- Semua section selesai: `python scripts/mcshort/build.py <slug> --base short` → gate seluruh short 0 FAIL.

## S7 — Draft
1. Gambar: `keys.py frames <slug> short` → `render_key.mjs <slug> short` → `keys.py sheet <slug> short`. Bandingkan tiap
   baris sheet dengan kartunya (bukan sekadar gate PASS). Shot meleset → mc-keyer baru untuk section itu dengan
   daftar perbaikan saja.
2. Suara.
   - **SFX = `python scripts/mcsound/cues.py <slug> --check`** (sejak 2026-12-02; tidak menyalin `sfx_build.py` lagi).
     Ini membaca tabel `## Cues` SOUND_PLAN dan menaruh tiap cue dari words.json dan direction.json short ini
     (`06:bolts[0]`, `04:doors[0]+3`, `12:acts.ruby[panicJump]`, `07:waves[max]`). `--check` mencetak frame tiap baris,
     shot tanpa cue, dan FAIL per baris untuk kata, kejadian, atau sumber yang tidak ada. FAIL → perbaiki barisnya
     (kejadian pindah atau dihapus di keying) atau sound-designer `shots <sid>`. 0 FAIL → jalankan tanpa `--check` →
     `audio/build/out/sfx_main.wav`, `sfx_boom.wav`, `sfx_cues.json`, `thunder_frames.json` (baris `dip`).
     Gambar berubah setelah ini → jalankan lagi saja, frame ikut direction yang baru.
   - Skor + mix masih per short (`score_<slug>.py`, `mix.py`, `dsp.py`/`inst_vsco.py` dari short terakhir yang mirip):
     - [ ] `grep -n "<slug-lama>" audio/build/*.py` → semua path ke slug ini (`frames.py` DIRECTION, `mix.py` STEMS2,
       judul `MIX.md`).
     - [ ] Skor ditulis ulang dari peta musik SOUND_PLAN, bukan dipakai apa adanya.
     - [ ] Sumber musik ada di `audio/music/` + `SOURCE.md`.
   - Mix sementara (HARD LIMITS 16); jumlah cue di `MIX.md` = baris `sfx_cues.json`.
3. Draft 30 fps: `node scripts/render_draft.mjs <Comp> out/<slug>/draft/<slug>_draft1.mp4 projects/<slug>/audio/mix.wav`
   lewat Bash `run_in_background` (`<Comp>` = composition dari S4 langkah 1; tidak ada → tempel dulu, jangan numpang). Gerak yang perlu video: periksa klip pendek shot itu saja.
4. **GATE DRAFT:** draft + daftar SFX (user mendengar langsung) + yang masih terbuka + biaya sejauh ini
   (`token_report.py since`). STATE.md diperbarui sebelum draft ditunjukkan. Revisi → pemilik section
   (agent baru dengan daftar perbaikan), merge ulang, draft ulang. Akhiri sesi "build".

## S8 — Final + paket
1. `node scripts/mcshort/render_final.mjs <slug> "<Judul upload>"` (cek dulu `--dry`), Bash `run_in_background`:
   2K 60 fps per chunk, mux `stems/mix.wav`. File di `out/<slug>/final/` bernama judul upload, plus `stems/`.
2. Caption green-screen: skill `captions` dengan `--fps 60`.
3. `packager-qa` (Haiku): PUBLISH.md, captions.srt, QA.md.
4. `token_report.py since <mulai short>` → STATE.md dan ke user.
5. Gold loop: setelah user upload → `gold_check.py register <slug> <url> <tanggal> minecraft-story`. 7 hari kemudian:
   statistik Shorts (vidIQ 5 kredit, atau CSV YouTube Studio gratis) → `gold_check.py ingest <file>`; GOLD → ≤ 3
   baris `gold/LESSONS.md`, ANTI → 1 baris `gold/ANTI.md`.
