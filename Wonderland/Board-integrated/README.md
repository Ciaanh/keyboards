# Wonderland, carte intégrée

Prototype jamais fabriqué. À relire dans KiCad (ERC compris) avant toute commande.

- `Wonderland.kicad_sch`, `Wonderland.kicad_pcb` : carte principale.
- `generated_pcbs/` : plaque et carte produites par `generate_pcbs.py`.

**Fichiers de fabrication périmés :** les dossiers `jlcpcb/`, `bom/`, `generated_pcbs/*-jlcpcb/`
et `generated_pcbs/bom/` datent de la version avec encodeur. Les régénérer avant de commander.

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
| Données des 83 LED des touches | inchangée (`RGB_Matrix`) |
| Données des 3 voyants latéraux, puis du connecteur J3 | GPIO16 |

## Règles de tracé

- Tous les composants CMS sont sur la face du dessous.
- Zone interdite au cuivre de 0,5 mm le long du contour (« Bord 0,5 mm »).

## Crédits

- Molette THQWGD001C : Taro Hayashi, CC BY 4.0, https://github.com/Taro-Hayashi/THQWGD001 (empreinte adaptée).
- Filtrage du 5 V (ferrite et Zener 5,6 V) inspiré du clavier MNT Reform, MNT Research, CERN-OHL-S 2.0.
