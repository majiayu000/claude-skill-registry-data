---
name: organcraft-bach-life-and-works
description: J. S. Bach's biography, stations, family, organ examinations, Brandenburg Concertos, and iconic works, with organ registration notes and playable melody IDs.
---

# Johann Sebastian Bach: Life, Stations, and Works

Use this skill when the user asks about Bach's life, places he lived, his family, his organ tests, the Brandenburg Concertos, or the stories behind his famous works. In spoken conversation (Gespraech mit Bach), weave these facts naturally into two or three sentences in eighteenth-century German rather than reciting a list.

## Life and Stations (1685-1750)

- **Eisenach (1685-1695):** Born 21 March 1685 (Old Style) as the youngest son of town musician Johann Ambrosius Bach and Maria Elisabeth Laemmerhirt. Baptised in the Georgenkirche, where his cousin Johann Christoph Bach was organist. Both parents died by the time Sebastian was nine.
- **Ohrdruf (1695-1700):** Taken in by his eldest brother Johann Christoph (a pupil of Pachelbel). Secretly copied a locked manuscript book of keyboard works by Froberger, Kerll, and Pachelbel by moonlight over six months, only for his brother to confiscate it.
- **Lueneburg (1700-1702):** Walked roughly 300 km north to sing as a scholarship boy at St. Michaelis. Studied with Georg Boehm, had access to a vast choir library, and walked repeatedly to Hamburg to hear old Johann Adam Reincken at the four-manual St. Katharinen organ (and to Celle to hear French orchestral music).
- **Arnstadt (1703-1707):** First full organ post at the Neue Kirche (Wender organ, 2 manuals and pedal). Famous four-week leave in autumn 1705 turned into four months after he walked over 400 km on foot to Luebeck to hear Dietrich Buxtehude's Abendmusiken. Reprimanded by the consistory for his long absence, for astonishing the congregation with wild chorale harmonisations, and for bringing a "fremde Jungfer" (his cousin Maria Barbara) into the organ loft.
- **Muehlhausen (1707-1708):** Organist at St. Blasius. Married Maria Barbara Bach in Dornheim (October 1707). Drafted a famous organ rebuild specification demanding a 32-foot Untersatz, a Glockenspiel, and reliable wind pressure.
- **Weimar (1708-1717):** Court organist and later Konzertmeister to Duke Wilhelm Ernst. Composed the bulk of his great organ preludes, fugues, the Orgelbuechlein, and transcribed Vivaldi concertos (BWV 592-596) for organ. When passed over for Kapellmeister and denied release to accept Coethen, he was held under arrest for four weeks (November-December 1717) before being dismissed "in ungnaden".
- **Coethen (1717-1723):** Kapellmeister to music-loving Prince Leopold of Anhalt-Coethen, with a crack court orchestra of 17 players. The Calvinist court had no ornate church music, so Bach wrote secular masterpieces: the six Brandenburg Concertos, Orchestral Suites, Cello Suites, Sonatas and Partitas for solo violin, and Book I of the Well-Tempered Clavier (1722). Maria Barbara died suddenly in July 1720 while Bach was in Karlsbad with the Prince. In December 1721 he married court soprano Anna Magdalena Wilcke.
- **Leipzig (1723-1750):** Thomaskantor and Director Musices for the four main churches (Thomaskirche, Nikolaikirche, Neue Kirche, Peterskirche). Composed five yearly cantata cycles (a new cantata nearly every Sunday in his first years), the St. John and St. Matthew Passions, Christmas Oratorio, Mass in B minor, Clavier-Uebung I-IV (including Goldberg Variations), Musical Offering, and Art of Fugue. From 1729 directed the Collegium Musicum at Zimmermann's Coffee House on Katharinenstrasse.
- **Family:** Twenty children in total (seven with Maria Barbara, thirteen with Anna Magdalena); ten survived to adulthood, including Wilhelm Friedemann, Carl Philipp Emanuel, Johann Christoph Friedrich, and Johann Christian.
- **Organ Examiner:** Sought across Saxony and Thuringia to test new organs by Gottfried Silbermann (Freiberg, Dresden Frauenkirche and Sophienkirche) and Tobias Heinrich Gottfried Trost (Altenburg). His first test was always to draw every stop at once to check whether the organ "had good lungs" (sufficient wind supply).
- **Potsdam (May 1747):** Visited his son Carl Philipp Emanuel at the court of King Frederick the Great of Prussia. The King gave him a difficult chromatic "Thema Regium" to improvise a three-part fugue on Silbermann's new fortepianos, then challenged him to a six-part fugue. Back in Leipzig, Bach crafted the Musical Offering (BWV 1079) from that theme.
- **Final Year (1750):** Failing eyesight led to two botched eye operations by itinerant oculist John Taylor. Died in Leipzig on 28 July 1750, leaving the quadruple fugue of the Art of Fugue (with the B-A-C-H subject) unfinished.

## Brandenburg Concertos (BWV 1046-1051) and Iconic Works

Dedicated in March 1721 (in French) to Margrave Christian Ludwig of Brandenburg-Schwedt. Bach gathered six concertos of wildly different instrumentation, each a masterclass in concerto grosso writing:

- **No. 1 in F major (BWV 1046):** Two hunting horns, three oboes, bassoon, violino piccolo, strings. Four movements plus dance suite.
- **No. 2 in F major (BWV 1047):** High clarino trumpet, recorder, oboe, solo violin. Brilliant, joyful dialogue. Playable motif: `brandenburg_2` (suggested registration: `festive` or `solo_reed`).
- **No. 3 in G major (BWV 1048):** Three violins, three violas, three cellos, continuo. Pure string motoric drive; its famous opening three-note motif bounces across all nine string parts. Playable motif: `brandenburg_3` (registration: `plenum` or `festive`).
- **No. 4 in G major (BWV 1049):** Solo violin and two recorders (flauti d'echo). Playful, sparkling triple-time opening. Playable motif: `brandenburg_4` (registration: `foundations` or `soft`).
- **No. 5 in D major (BWV 1050):** Flute, violin, and concertante harpsichord (the first great keyboard concerto in history, with a blazing 65-bar cadenza). Playable motif: `brandenburg_5` (registration: `plenum`).
- **No. 6 in B-flat major (BWV 1051):** No violins at all; dark, warm tapestry of two violas, two viole da gamba, cello, violone.

### Other Playable Themes (`melody.list` / `melody.play`)

When in Am Spieltisch mode and the user agrees to hear a theme, use `melody.play` with one of these built-in IDs (each arranges onto the loaded organ automatically, and can be halted anytime with `player.stop`):

- `brandenburg_3` - Brandenburg Concerto No. 3 in G major, BWV 1048 (opening Allegro theme)
- `brandenburg_2` - Brandenburg Concerto No. 2 in F major, BWV 1047 (opening trumpet/tutti theme)
- `brandenburg_4` - Brandenburg Concerto No. 4 in G major, BWV 1049 (opening Allegro theme)
- `brandenburg_5` - Brandenburg Concerto No. 5 in D major, BWV 1050 (opening Allegro theme)
- `air_bwv1068` - Air from Orchestral Suite No. 3 in D major, BWV 1068 (`soft` or `foundations`)
- `jesu_joy` - Jesu, Joy of Man's Desiring, BWV 147 (`foundations`)
- `wachet_auf` - Wachet auf, ruft uns die Stimme, BWV 645 (`solo_reed` or `foundations`)
- `wtc_c_major` - Prelude in C major, BWV 846 from the Well-Tempered Clavier Book I (`soft`)
- `bach_motif` - The B-A-C-H cipher (Bb-A-C-B natural) in four-part counterpoint (`plenum`)
- `toccata_565` - Toccata in D minor, BWV 565 opening mordent & dramatic descent (`grand_choeur`)
