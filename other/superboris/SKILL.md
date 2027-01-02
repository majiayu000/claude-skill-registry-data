---
name: superboris
description: Cuvânt magic al utilizatorului. Când utilizatorul scrie „superboris” ca atare într-un mesaj care cere o sarcină, se activează metoda completă a skill-ului graf, în care o echipă de analiști scrie întâi analiza, Claude scrie planul din ea, apoi graful de agenți din herdr îl execută. Hook-ul UserPromptSubmit reacționează doar la cuvântul gol (nu între ghilimele, backtick-uri sau paranteze, nu într-o cale ori cu sufix, nu în text generat de sistem) și trimite opțiunile citite din mesaj. Dacă mesajul doar discută metoda, Claude nu pornește nimic. Skill-ul e apelabil și cu /superboris &lt;sarcina&gt;.
---

# superboris

Mesajul cere o sarcină și conține cuvântul magic. Sarcina este mesajul fără cuvântul magic și fără opțiuni. Întâi se alege traseul (secțiunea „Alegerea traseului”). Pe traseul direct nu se pornește graful. Pe traseele rapid și complet sarcina se rulează cu metoda **graf**: invocă skill-ul `graf` și urmează-l; pașii de mai jos sunt aceiași, pe scurt.

Pe traseele rapid și complet, în herdr (`HERDR_ENV=1`), încarcă și skill-ul oficial `herdr` (Skill tool), odată cu `graf`, cum cere pasul „Înainte de orice rulare” din `graf/SKILL.md`: taburile, panourile și agenții se inspectează și se controlează doar după regulile lui. Dacă lipsește, `install.sh` îl scrie cu `herdr --skill`.

## Opțiunile din mesaj
Hook-ul le citește și le trimite împreună cu expresia din care le-a citit. Verifică dacă expresia chiar asta voia să spună. La `/superboris <sarcina>` hook-ul nu rulează: citește tu opțiunile din argumente, după aceleași reguli.

| În mesaj | Înseamnă |
|---|---|
| nimic, `superboris auto …`, `--auto` | traseul se alege automat (secțiunea „Alegerea traseului”); pe traseul complet, analiză proporțională și oprire la plan, unde **aprobarea o dă Claude** (pasul 5) |
| „cu aprobarea mea”, `--aprobare-manuala`, „with my approval” | aprobarea planului o dă utilizatorul; împreună cu „fără aprobare”, câștigă oprirea pentru utilizator |
| „fără aprobare”, `--fara-aprobare`, „no approval”, „without (my) approval” | fără oprire pentru aprobare (`aprobare: false`) |
| „cu analiză”, `--analiza`, „with analysis” | analiza rulează sigur |
| „fără analiză”, `--fara-analiza`, „no analysis” | analiza se sare |
| „superboris rapid”, `--rapid`, „în mod rapid” | **modul rapid** (secțiunea de mai jos) |
| „superboris complet”, `--complet`, „în mod complet” | **traseul complet**, fără alegere automată |

Analiză proporțională: rulează la orice sarcină de mărimea unui proiect (mai multe livrabile, părți care trebuie să se potrivească, rezultat vizual, lucru de peste o oră) și se sare la sarcinile banale, pur mecanice sau cu un singur livrabil (un document, oricât de lung, un script, o pagină). La un singur livrabil de produs, `graf.yaml` are `livrabil_unic: true`; testele, configurarea lor și documentele metodei nu se numără ca livrabile, iar un `livrabil_unic: false` scris de dispecer peste un astfel de plan e suprascris de runner (vezi skill-ul graf).

## Alegerea traseului (0.7.0)

Primul lucru după prima verificare: Claude estimează câte **livrabile de produs** are sarcina (testele și documentele metodei nu se numără), câte **module** trebuie să se potrivească între ele și câte **minute de agent** cere, apoi rulează

`uv run --script ~/.claude/skills/graf/scripts/graf.py traseu --livrabile N --module M --minute K --mod <auto|rapid|complet> --analiza <auto|da|nu>`

cu modul și analiza citite de hook. Traseul din JSON se spune utilizatorului într-un rând, cu motivul:
- **direct**: un livrabil, cel mult 2 module, cel mult 45 de minute de agent (`PRAG_MODULE_DIRECT`, `PRAG_MINUTE_DIRECT`), fără mod sau analiză cerute (secțiunea „Traseul direct”);
- **rapid**: doar la cerere (secțiunea „Modul rapid”);
- **complet**: restul, cu pașii de mai jos (`livrabil_unic` îl ușurează când livrabilul e unul singur).

**Planul îl scrie doar Opus 5.5 pe effort mare, pe orice traseu** (cerut de utilizator pe 02.12.2026). Nu îl scrie Sonnet, nici ca rezervă. Lanțul `planner` din `agenti.yaml` e `claude-opus-xhigh → claude`. Pe traseul direct, planul îl scrie dispecerul doar dacă sesiunea rulează pe Opus 5.5 cu effort high sau mai mare; altfel îl deleagă unui subagent Opus cu effort `xhigh`.

## Traseul direct (0.7.0; planul scurt din 0.7.1)

Fără analiști, fără `graf.py run`, fără taburi herdr și fără critic. Ținta e ~15–18 minute până la livrare: planul ~3, poarta și proba ei ~1, builderul ~10–12, verificarea ~2.

1. **Folderul și planul.** Livrabilul stă în `~/Downloads/<nume_scurt>/`. În `_graf/PLAN.md` se scriu:
   - starea finală, ca propoziție măsurabilă;
   - cerințele R1… (cel mult 9), fiecare cu verificarea ei, într-un rând sau două;
   - pașii, cu orice calcul făcut de un script, nu din cap.

   Planul nu dictează textul livrabilului.

   **Planul are cel mult 700 de cuvinte** (`wc -w _graf/PLAN.md`), cu un buget de ~3 minute. Când planul îl scrie un subagent, promptul lui spune limita explicit.
   - **Ce conține:** pentru builder fixează doar folderul, numele livrabilului și ce citește poarta: un fișier și cheile lui, când poarta recalculează cifre, într-un singur rând de „contract al porții”.
   - **Ce nu conține:** alte căi, alte chei, convenții de notație sau comenzi de randare. Pe acestea le alege builderul.
   - **Prea lung:** un plan de peste 700 de cuvinte îl scurtează cel care l-a scris (dispecerul sau subagentul planner, prin SendMessage).
   - **Timpul:** un buget depășit nu oprește rularea, dar se trece în `REZUMAT.md`.

2. **Poarta.** `_graf/poarta.sh` are cel mult 7 verificări executabile: pagini randate, comenzi, teste, cifre recalculate. Trebuie să iasă nenul înainte de builder (dovada că nu e moartă).
3. **Un builder.** Un singur subagent (Agent tool), implicit Opus; Sonnet doar la lucru mecanic. Primește:
   - sarcina, cu cuvintele utilizatorului;
   - calea lui `PLAN.md`;
   - folderul în care scrie și interdicția de a scrie în afara lui;
   - cererea de a se autoverifica pe R1….

   Planul se arată utilizatorului în același mesaj în care pornește builderul; nu se oprește pentru aprobare.
4. **Verificarea.** Claude rulează poarta și verifică după domeniu (pagina randată și privită, testele rulate, cifrele recalculate). Dacă pică, trimite builderului lista exactă, o singură dată (SendMessage). La a doua cădere, sarcina trece pe traseul complet, cu `PLAN.md` ca punct de plecare. Ieșirile (`iesiri`) fiecărui nod se scriu atunci, în `graf.yaml`.
5. **Încheierea.** În `REZUMAT.md` intră:
   - verdictul pe starea finală;
   - ieșirea porții;
   - timpul;
   - ce n-a fost verificat.

   Raportul către utilizator e conținutul lui.

## Modul rapid (0.6.4)

E pentru sarcinile de mărimea unei bănci, cu un singur livrabil și cel mult 3 module. Ținta e cel mult 1,5 ori timpul lui plan mode, cu primul builder în cel mult 8 minute.

1. **Analiza o scrie Claude, fără analiști**, în cel mult 5 minute, în `_graf/analiza/ANALIZA.md`. Conține:
   - starea finală;
   - „Problema reală”;
   - fiecare cerință contradictorie, ambiguă sau imposibilă, cu calculul care o arată;
   - lista DA și lista NU.

   Cât scrie analiza, Claude nu scrie altceva în folderul rulării. Garda e mecanism, nu doar regulă: hook-ul `garda_dispecer.py` (PreToolUse, instalat de `install.sh`) refuză scrierile dispecerului în folderul rulării cât un nod lucrează; scrie în scratchpad.
2. **Planul are cel mult 3 noduri**: testele, implementarea și, dacă e nevoie, integrarea. Opțiunile rulării:
   - `revizie_plan: false`, `critic_final: false`, `meta: la_probleme`;
   - `formal` și `mutanti` doar pe modulul de bază (`formal: false` și `mutanti: false` pe celelalte noduri);
   - `critic: 0` pe nodurile cu poartă probată, iar un singur critic pe ultimul nod, care judecă tot rezultatul față de analiză;
   - `aprobare`, ca în mesaj.
3. **Poarta fiecărui nod** se probează pe o lucrare corectă și pe una greșită dar plauzibilă, înainte de `run`, ca în modul complet.
4. **Încheierea**: `REZUMAT.md` și `graf.py rezumat`, ca în modul complet.


Detalii mutate (de ce, istoric): [docs/REFERINTA.md](../docs/REFERINTA.md).

## Prima verificare

Înainte de pașii de mai jos se citesc familiile și cota lor, adică cota familiei Claude, singura din 0.5.5 (`epuizat_pana` din `graf/stare_agenti.json`; grupul `cota: claude`). Un agent fără cotă e preluat de alt model Claude (`preluare` din `agenti.yaml`). Lanțurile de putere rămân cele din `graf/agenti.yaml`.

## Pașii
0. **herdr.** Încarcă skill-ul `herdr` și verifică `HERDR_ENV`, `herdr status` și integrările agenților, ca în skill-ul graf („Herdr: întâi skill-ul oficial”). În afara herdr nu pornești nimic.
1. **Starea finală și analiza** (pașii de decizie 1 și 2). Scrie în `rulare.succes` o propoziție măsurabilă și spune-o utilizatorului într-un rând, fără să aștepți răspunsul. Întrebarea „De acord?” se pune doar când aprobarea o dă utilizatorul. Analiza, dacă nu se sare (vezi tabelul și regula de mai sus; dacă se sare, treci la pasul 3 și scrie acolo `graf.yaml` întreg): scrie `~/Downloads/<nume_scurt>/_graf/graf.yaml` cu `rulare: {sarcina, succes, context, revizie_plan: true, aprobare: <true|false>, aprobator: <claude|utilizator>, meta: la_probleme, critic_final: false}` (`aprobator` după hook: `claude` implicit) și `noduri: []`. Implicit scrie analiza un singur analist de decizie; `analiza: lentile` pornește echipa de trei lentile. Rulează în fundal `uv run --script ~/.claude/skills/graf/scripts/graf.py analiza <graf.yaml>` (fără uv: `python3 -u …`) și urmărește jurnalul.
   - `context` = ce știi doar tu și ține de sarcină (căi, constrângeri, preferințe). Ajunge la modele din afara mașinii: fără secrete, fără date personale, fără ce e marcat în memorie „nu se publică”.
   - Numele folderului nu conține cuvântul magic.
2. **După analiză.** Citește critic `_graf/analiza/ANALIZA.md`: analiza nu mai are critic separat (0.7.4), așa că această citire e verificarea ei. Utilizatorului îi pui doar întrebările care țin de o decizie a lui (plăți, publicare, acțiuni în afara mașinii, schimbarea stării finale); restul devin ipoteze. Scrie răspunsurile, ipotezele și corecturile tale în `_graf/analiza/decizii.md`. Dacă analiza a ieșit cu 2, vezi ce există și decide: o reiei sau continui fără ea.
3. **Investiția, impact/efort și planul** (pașii de decizie 3 și 4). Nodurile pornesc doar din lista DA a analizei; lista NU nu intră în graf; minutele din „## Investiția” merg în `rulare.max_minute_agent`. Citește `templates/planner_extra.md` și `templates/reguli_planner.md` din skill-ul graf. Scrie nodurile în `graf.yaml` (cu `rulare.aprobator` după hook, `claude` implicit, și când analiza s-a sărit): briefuri care citează cerințele (R1…), teste de acceptare din criterii, verificare potrivită domeniului pe fiecare nod, contractele copiate în briefuri, un proprietar pe fișier. Un nod își merită locul doar prin specializare, paralelism care se simte sau verificare independentă.
   - **Viteză (0.7.4).** Bugetul planului e ~10 minute de dispecer. Porțile se probează pe un caz greșit ieftin (fișier lipsă, ieșire goală, o constantă stricată); implementare de referință doar pentru modulul de bază. Builderii nu se fixează pe Opus prin `agenti`: lanțul pornește pe Sonnet, iar lucrarea respinsă urcă singură. Pe nodurile care randează mutanții sunt opriți implicit; unde rămân activi, pragul lor se probează pe referință cu `graf.py mutanti`, cu marjă (A/B delta, 02.12.2026: pragul neprobat a cerut patru schimbări Meta, ~1 h). `critic: 0` pe nodurile cu poartă probată, un singur critic pe ultimul nod, `critic_final: false`. Excepția: textul interpretativ (capitole didactice, concluzii) nu se judecă doar prin poartă, care prinde cifre, nu concepte; criticul ultimului nod primește explicit toate capitolele în lista lui, nu doar ce a scris integratorul (path planning, 02.12.2026: 7 defecte de fond în capitolele 2–10 au trecut de porți, prinse abia de o recenzie de fond).
   - Înainte de execuție, rulează `graf.py valideaza <graf.yaml>` pe planul complet. Repară erorile semnalate și repetă verificarea. În decizii.md consemnează de ce ai ales abordarea, ce ipoteză ar schimba-o și unde se verifică rezultatul integrat.
4. **Rularea.** `uv run --script ~/.claude/skills/graf/scripts/graf.py run <graf.yaml>`, în fundal. Runner-ul deschide singur echipa de taburi în workspace-ul herdr al sesiunii: implicit claude-sonnet și claude; ceilalți agenți Claude din lanț primesc tab doar când ajung la rând. Între sarcini trimite `/clear`; un agent fără comandă (azi doar agenții shell de test) e închis și se naște altul. În sarcină conversația rămâne. Memoria persistentă (episoade, bibliotecă, statistici) se acumulează. Un critic de plan (doi cu `revizie_plan: complet` sau peste 6 noduri, pe agenți diferiți) și Meta-Agentul revizuiesc planul.
5. **Codurile de ieșire.**
   - 3: **aprobarea o dă Claude** (decizia utilizatorului din 02.12.2026), în afară de cazul în care hook-ul spune „o dă utilizatorul”.
     1. Citește `_graf/plan_efectiv.yaml` și `_graf/graf_propus.md`, aplică observațiile corecte ale criticului de plan și verifică planul față de cerere și lista DA/NU.
     2. Dacă e în regulă, dă singur `graf.py resume <graf.yaml>`, iar utilizatorului îi spune într-un rând ce a aprobat. Dacă a editat planul după observații, primul `resume` doar republică propunerea (iese iar cu 3), iar al doilea aprobă. Jurnalul scrie `aprobare_dispecer`, nu `aprobare_umana`, pentru că `rulare.aprobator: claude`; auditul o trece la avertismente.
     3. La o schimbare a Meta-Agentului decide la fel: `resume` sau `graf.py respinge_meta`.
     4. Se oprește și întreabă doar când planul cere o decizie a utilizatorului (plăți, publicare, acțiuni în afara mașinii, starea finală schimbată).
     5. Cu aprobarea dată de utilizator: după „da”, `graf.py resume <graf.yaml>`.
   - 0: verifică tu rezultatul, după domeniu (teste rulate, pagina deschisă și folosită în Chrome, cadre privite, pagini randate), apoi scrie `REZUMAT.md` (verdictul spune întâi dacă starea finală e atinsă) și raportează doar conținutul lui (forma și `graf.py rezumat` în `graf/SKILL.md`, pasul 6).
   - 2: citește `graf.py status`, jurnalul și răspunsurile criticilor; repară nodul în `graf.yaml` și dă `resume`.

Politică obligatorie: doar abonamente, fără credite API și fără plăți (din 0.5.5 nu mai există nicio excepție: opencode a fost scos din `agenti.yaml`); regulile de securitate NIS2 și GDPR din `templates/reguli_securitate.md`.

