# Carte du socle

Schéma et circuit imprimé KiCad 10 : bornier, fusible, varistance, Mean Well IRM-10-5, connecteur de sortie. Règles de dessin : `../../sauter-marapi-esphome/CLAUDE.md` ; partie secteur reprise de `../../viessmann-optolink-esphome/hardware/`. Choix de conception : [`../knowledge/architecture.md`](../knowledge/architecture.md).

> [!NOTE]
> **Ébauche.** ERC et DRC (avec parité du schéma) sans erreur ni avertissement ; rien n'est commandé. Points ouverts : [`../knowledge/backlog.md`](../knowledge/backlog.md).

## La carte

- **Ronde, Ø 61 mm, entaillée sur les quatre axes** des vis de la boîte (55 mm entre les bossages) ; deux couches.
- **Dessus (F)** : les composants, tournés vers le fond de la boîte. L'IRM-10-5 est debout, entrées secteur en haut ; fusible, varistance et bornier à gauche vu de face (à droite sur la vue de dessus de KiCad), le bornier couché, fils arrivant droit du fond de la boîte, vis serrées par le bas de la carte (avant de la visser sur la platine).
- **Dessous (B)** : l'embase **JST XH 2 points** (J2, B2B-XH-A, LCSC C158012), face à l'ouverture de la platine ; broche 1 = + 5 V, broche 2 = masse. Elle est décentrée pour que ses broches, qui ressortent côté composants, tombent à côté de l'IRM-10-5. C'est la seule pièce de cette face : à souder à la main, après les autres ([fabrication](../knowledge/fabrication.md)).
- **Secteur / basse tension** : 6 mm entre cuivre secteur et basse tension, 2,5 mm entre conducteurs secteur (`wall-power-base.kicad_dru`, classe de nets `Mains` pour `/L`, `/L_FUSED`, `/N`). Pistes de 1 mm (2 A en basse tension, 0,15 A côté secteur).
- **Fixation** : trois vis M2,5 désalignées (un seul sens de montage) dans les inserts de la platine, à 7 mm au moins du cuivre secteur (règle `mains_to_mounting_holes`) ; le manchon de l'embase appuie aussi sur la carte, sans vis.

## Fichiers

| Fichier | Contenu |
|---|---|
| `wall-power-base.kicad_sch` / `.kicad_pcb` / `.kicad_pro` | le projet KiCad, édité dans KiCad |
| `no-frame.kicad_wks` | feuille sans cadre ni cartouche, pour un schéma au plus juste |
| `wall-power-base.kicad_dru` | distances d'isolement secteur |
| `wall-power-base.pretty/` | empreintes du projet : bornier Kefa KF128R (et son volume `.step`) et varistance MOV-07D, tirés des fiches techniques ; l'embase vient de la bibliothèque KiCad |
| `scripts/export.sh` | contrôles (ERC, DRC), puis `fabrication/` (Gerbers, panier LCSC, BOM et CPL JLCPCB ; non versionné) et la carte dans `../exports/` (rendus, schéma, `.step`) ; réutilise les scripts JLCPCB de `../../viessmann-optolink-esphome/` |
| `scripts/geometry.py` | applique `../geometry.toml` à la carte : contour, position de l'embase, trous de fixation, trous de calage JLCPCB |

## Après un changement de `geometry.toml`

```sh
/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 scripts/geometry.py wall-power-base.kicad_pcb
kicad-cli pcb drc --schematic-parity --severity-all wall-power-base.kicad_pcb
```

Puis reprendre les pistes qui ne suivent plus, et régénérer la platine (`../enclosure/`).

## Repère

`geometry.toml` est **vu de face** (depuis la pièce, y vers le haut). KiCad dessine la carte vue **de dessus**, côté composants, donc côté boîte : x est inversé (x KiCad = 100 − x, y KiCad = 100 − y, centre de la carte en (100, 100)). L'embase, sur la face B, apparaît à sa place sur la vue de dessous.
