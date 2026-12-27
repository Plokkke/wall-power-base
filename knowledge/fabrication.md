# Fabrication

De la commande au socle prêt à poser. Vocabulaire : [`lexique.md`](lexique.md).

## 1. Commander la carte assemblée (JLCPCB)

Produire les fichiers avec `hardware/scripts/export.sh`, puis, sur le site :

| Étape | Fichier ou réglage |
|---|---|
| Circuit | `hardware/fabrication/wall-power-base-gerbers.zip` ; 2 couches, 1,6 mm |
| Assemblage | **Economic**, face **Top** seulement ; trous de calage : ajoutés par le client |
| Pièces et positions | les deux fichiers de `hardware/fabrication/jlcpcb-assembly/` (`-bom.csv`, `-cpl.csv`) |

JLCPCB pose quatre pièces : bornier J1, porte-fusible F1, varistance RV1, convertisseur PS1. L'embase **J2 est sur l'autre face** : la laisser non posée.

Avant de payer, contrôler dans l'aperçu l'orientation de **J1** (corps vers le bas de la carte, à l'opposé du fusible) et de **PS1** (entrées 230 V en haut), d'après [`wall-power-base-top.png`](../hardware/exports/wall-power-base-top.png).

## 2. Pièces à acheter à part

Pour un socle :

| Qté | Pièce | Référence |
|---|---|---|
| 1 | Fusible **T1A 250 V temporisé**, format TR5 | Littelfuse 37211000001, LCSC C142808 |
| 1 | Embase **JST XH 2 points** droite (J2) | B2B-XH-A, LCSC C158012 |
| 3 | Insert laiton M2,5 à chaud, pour un trou de Ø 3,2 mm, 5 mm de profondeur | — |
| 3 | Vis M2,5 × 6, tête de Ø 4,5 mm au plus | — |

### Sens des fils du câble

**Fils vers le bas, détrompeur de face, rouge à gauche**. Le rouge arrive alors sur la broche 1 (+ 5 V), le noir sur la broche 2 (masse).

## 3. Souder et assembler

1. **Souder J2** sur la face sans composants, bien à plat, **côté ouvert vers le bord de la carte**.
2. **Poser les trois inserts** au fer dans les bossages du dos de la platine, au ras du bossage, bien droits.
3. **Enficher le fusible** dans F1.

## 4. Contrôler, hors tension

Au multimètre, vérifiez l'absence de continuté entre :

- L et N
- L et J2-1
- L et J2-2
- N et J2-1
- N et J2-2
- J2-1 et J2-2
