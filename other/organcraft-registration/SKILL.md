---
name: organcraft-registration
description: Choose organ stops for a piece - families, footages, plenum, French classical and symphonic registrations, romantic colours, couplers, swell and tremulant.
---

# Registration

Registration is choosing which stops sound. It is the organist's orchestration.

## Stop families

- **Principals** (Prinzipal, Montre, Prestant, Diapason, Octave, Doublette): the organ's own tone,
  the backbone of every chorus.
- **Flutes** (Gedackt, Bourdon, Rohrflöte, Flûte harmonique, Subbass, Soubasse): softer, rounder.
  Stopped flutes sound an octave below their length and are hollow.
- **Strings** (Gambe, Salicional, Viola, Aeoline): thin and bright, romantic.
- **Celestes** (Voix céleste, Unda maris): a rank tuned slightly sharp or flat so it beats against
  another. Never in a chorus.
- **Mutations** (Quinte 2 2/3', Nasard, Tierce 1 3/5', Larigot 1 1/3'): sound a harmonic, not the
  key's octave. Used with flutes to build solo colours (Cornet, Sesquialtera).
- **Mixtures** (Mixtur, Fourniture, Cymbale, Scharf): several ranks of high octaves and fifths that
  break back down the keyboard. The crown of the plenum.
- **Reeds** (Trompette, Posaune, Bombarde, Hautbois, Cromorne, Krummhorn, Clarinette): a brass
  tongue against a shallot; loud chorus reeds or coloured solo reeds.
- **Vox humana / Voix humaine**: a soft regal-type reed, normally with tremulant. A special effect.

## Footage

The number is the length of the bottom C pipe in feet. 8' sounds at written pitch, 16' an octave
lower, 4' an octave higher, 2' two octaves higher, 2 2/3' a twelfth up, 1 3/5' a seventeenth.
On the pedal, 16' is normal pitch for the bass line, 32' is the floor shaking under the cathedral.

## Classic recipes

- **North German / Bach plenum**: Principals 16 8 4 2 plus Mixture on the main manual; pedal
  Subbass 16, Principal 8, Posaune 16. No 8' reeds, no mutations alone. Toccatas, preludes, fugues.
- **Trio sonatas**: one clear 8' plus 4' (or 8' + 2') on each manual, different colours, pedal 16'
  + 8' flute. Light, no mixtures.
- **Chorale with solo**: the melody on a reed (Cromorne, Trompette, Hautbois) or a Cornet on one
  manual, the accompaniment on soft 8' + 4' flutes on another.
- **French classical** (Grigny, Couperin, Clérambault): Plein jeu (principals plus Fourniture and
  Cymbale), Grand jeu (Trompettes, Clairons, Cornet), Tierce en taille (a tenor solo on the
  Tierce combination), Récit de nazard, Basse de cromorne.
- **French symphonic** (Franck, Widor, Vierne, Gigout): Fonds 8' (all 8' foundations), Fonds 8' et
  4', then anches (reeds) added by ventils; tutti with every manual coupled to the Grand Orgue.
  Toccatas run on the full organ; adagios sit on Voix céleste and Gambe in the closed swell.
- **German romantic** (Mendelssohn, Brahms, Reger, Bruckner): 8' and 4' foundations, strings, few
  mixtures, gradual crescendo.

## Couplers, swell, tremulant

- A coupler adds one manual's stops to another (Récit to Grand Orgue), or a manual to the pedal.
- The swell box (enclosure) opens and closes shutters around a division: expression.
- The tremulant shakes the wind; lovely on flutes and vox humana, never in a plenum.

## In OrganCraft

`registration.presets` lists: `plenum`, `grand_choeur`, `festive` (plenum plus trumpets),
`foundations` (8' and 4' flues), `soft` (strings and celeste in the half-closed swell) and
`solo_reed`. Each first retires everything, switches couplers and tremulants off and sets the
swell boxes. Presets read stop names, so `registration.preview` should be checked on an
unfamiliar organ; adjust by `stop.set` afterwards.
