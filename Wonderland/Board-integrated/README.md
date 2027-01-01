# Wonderland, carte intégrée

Prototype jamais fabriqué. À relire dans KiCad (ERC compris) avant toute commande.

- `Wonderland.kicad_sch`, `Wonderland.kicad_pcb` : carte principale.
- `generated_pcbs/` : plaque et carte produites par `generate_pcbs.py`.

## Fabrication (JLCPCB)

`python3 generate_fabrication.py` (KiCad 7 ou plus) régénère les fichiers ci-dessous.
Le relancer après chaque modification du PCB, une fois le DRC passé et les zones remplies.

| À envoyer | Fichier |
| --- | --- |
| Carte, Gerber et perçages | `jlcpcb/production_files/GERBER-Wonderland.zip` |
| Carte, composants à souder | `jlcpcb/production_files/BOM-Wonderland.csv` |
| Carte, positions | `jlcpcb/production_files/CPL-Wonderland.csv` |
| Plaque, Gerber et perçages | `generated_pcbs/plate-jlcpcb/production_files/GERBER-plate.zip` |

- Carte : 2 couches, 1,6 mm, assemblage sur la face du dessous (« bottom ») uniquement.
- À souder à la main : 83 sockets CPG151101S11, 86 LED SK6803MINI-E, les deux boutons, la molette et J3.
  Aide au repérage : `bom/ibom.html`.
- `generated_pcbs/middle.kicad_pcb` a le même cuivre et le même contour que la carte : ne pas le commander en plus.
- Avant de payer, contrôler dans l'aperçu de JLCPCB la broche 1 de U1, U2, U3, U4, U5 et J1,
  et la cathode de D1 et des diodes 1N4148. Les angles viennent de tables publiques et n'ont pas été
  comparés aux empreintes de JLCPCB. U5 et J1 sont les moins sûrs.

## Prise USB

La prise USB-C est sur une petite carte séparée, la Unified Daughterboard C5 en version JST
(https://github.com/Unified-Daughterboard/UDB-C-JSH, MIT), reliée à J1 par un câble JST SH 4 fils droit (1:1).

| Broche de J1 | Signal |
| --- | --- |
| 1 | 5 V |
| 2 | D- |
| 3 | D+ |
| 4 | Masse |

Vérifier cet ordre au multimètre avant le premier branchement.

## Alimentation des LED

86 SK6803MINI-E en 5 V (83 touches et 3 voyants latéraux), sans condensateur par LED
(choix du projet), données adaptées en 5 V par un 74AHCT2G125. Limiter la luminosité à 100/255 dans le firmware.

| Signal | Broche RP2040 |
| --- | --- |
| Données des 83 LED des touches (`RGB_Matrix`) | GPIO9 |
| `col12` | GPIO7 |
| `col13` | GPIO8 |
| Données des 3 voyants latéraux, puis du connecteur J3 | GPIO16 |

## RP2040

Le RP2040 est au centre, à la place de l'ancienne vis centrale. Le placement suit le guide
« Hardware design with RP2040 » (PDF dans ce dossier).

- Quartz Y1 : ABM8-272-T3 (12 MHz, 10 pF, 50 Ω) avec deux condensateurs de 15 pF (C2, C3).
- Aucune piste étrangère sous le quartz ni sous la liaison USB ; la masse y reste continue sur l'autre face.
- Sans vis centrale, la carte n'est plus fixée sur environ 18 cm au milieu : le boîtier doit l'y soutenir.

## Molette

Molette THQWGD001C aux dimensions d'origine (roue de 18 mm), axe gauche-droite : défilement vertical.
L'encodeur est à gauche, le bouton du clic à droite. Si le sens est inversé, permuter A et B dans le firmware.

## Règles de tracé

- Tous les composants CMS sont sur la face du dessous.
- Zone interdite au cuivre de 0,5 mm le long du contour (« Bord 0,5 mm »).

## Crédits

- Molette THQWGD001C : Taro Hayashi, CC BY 4.0, https://github.com/Taro-Hayashi/THQWGD001 (empreinte adaptée).
- Filtrage du 5 V (ferrite et Zener 5,6 V) inspiré du clavier MNT Reform, MNT Research, CERN-OHL-S 2.0.
