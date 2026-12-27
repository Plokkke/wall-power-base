# wall-power-base

Un socle mural qui transforme une boîte électrique standard en alimentation 5 V : on y accroche un interphone, un clavier, un écran ou un capteur, sans prise, sans bloc secteur et sans câble apparent.

| Côté pièce | Côté mur |
|---|---|
| ![Socle vu de face](exports/socle-face.png) | ![Socle vu de dos, avec sa carte](exports/socle-dos.png) |

> [!NOTE]
> **État du projet.** La carte, la platine et les fichiers de commande sont prêts, mais **rien n'est encore fabriqué ni testé**. Prochaine étape : essayer la platine imprimée sur une vraie boîte, puis commander les cartes ([ce qui reste à faire](knowledge/backlog.md)).

## Ce que ça permet

- **Alimenter un appareil mural** en 5 V, jusqu'à 2 A (10 W) : de quoi faire tourner un ESP32 avec écran, LED et haut-parleur.
- **Garder un mur propre** : toute l'électronique est dans la boîte, l'appareil recouvre la platine.
- **Changer d'appareil sans toucher au 230 V** : il se débranche et se décroche à la main ; un autre prend sa place.
- **Concevoir ses propres appareils** : l'interface est documentée et cotée, et la même pour tous.

## Compatibilité

- **Au mur** : boîte d'encastrement 1 poste de **Ø 67 mm**, vis à **60 mm** d'entraxe, celle d'une prise ou d'un interrupteur français. Profondeur conseillée : 50 mm. Il faut la **phase et le neutre** dans la boîte.
- **Côté appareil** : tout ce qui s'alimente en 5 V et reprend l'interface du [guide d'usage](knowledge/user-guide.md).

## Comment ça marche

Le socle est passif : ni firmware, ni réglage. Le 230 V arrive sur un bornier, traverse un fusible et une varistance, puis un convertisseur isolé en fait du 5 V, disponible sur un petit connecteur au fond de la platine.

```mermaid
flowchart LR
  M[Boîte murale<br>230 V] --> J1[Bornier] --> F[Fusible T1A<br>+ varistance] --> PS[Convertisseur isolé<br>230 V → 5 V] --> J2[Connecteur JST XH]
  J2 -- câble court --> A[Appareil]
```

## Le matériel

> [!WARNING]
> Ce montage travaille en 230 V et n'est pas certifié. Couper le disjoncteur et vérifier l'absence de tension avant toute intervention. En cas de doute, faites appel à un électricien.

### Alimentation 230 V

- **Convertisseur isolé** Mean Well IRM-10-5 (5 V, 2 A), choisi pour ses certifications : il reste branché en permanence.
- **Fusible T1A** temporisé, sur porte-fusible, et **varistance** contre les surtensions.
- **Bornier à vis** pour la phase et le neutre.
- **6 mm** entre le 230 V et le 5 V sur la carte.

### Schéma

<img src="exports/carte-schema.svg" alt="Schéma" width="100%">

### Carte

Circuit 2 couches rond, d'environ 60 mm de diamètre, entaillé pour passer entre les vis de la boîte.

| Côté mur | Côté pièce |
|---|---|
| ![Dessus](exports/carte-dessus-nue.png) | ![Dessous](exports/carte-dessous-nue.png) |

### Platine

Une seule pièce imprimée en 3D, en PETG, de 74 × 74 mm et 3,5 mm d'épaisseur. Elle porte la carte, se visse sur la boîte et reçoit l'appareil. **[Voir la platine en 3D](exports/platine.stl)**.

## Fabriquer, monter, utiliser

1. **[Fabrication](knowledge/fabrication.md)** : commander la carte assemblée, acheter les pièces à part, souder et assembler.
2. **[Montage](knowledge/montage.md)** : préparer la boîte, raccorder les fils et fixer le socle au mur.
3. **[Usage](knowledge/user-guide.md)** : concevoir un appareil compatible, le poser, dépanner.

## Limites connues

- **Prototype** : les cotes ajustées (accroche, clips, place des fils dans la boîte) restent à valider en vrai.
- **Pas d'interrupteur**.
- **Câbles JST XH** : selon le vendeur, le fil rouge est d'un côté ou de l'autre de la fiche. Vérifier qu'il arrive bien sur le + 5 V ([comment choisir le bon](knowledge/fabrication.md#sens-des-fils-du-câble)).

## Pour aller plus loin

- [`knowledge/architecture.md`](knowledge/architecture.md) : les choix de conception et leurs raisons.
- [`knowledge/lexique.md`](knowledge/lexique.md) : les mots du projet.

## Licence

[MIT](LICENSE) : carte et platine sont libres de reproduction, de modification et de commercialisation.

---

**Mots-clés** : alimentation murale 5 V, boîte d'encastrement 67 mm, 230 V vers 5 V isolé, Mean Well IRM-10-5, JST XH, support mural ESP32, domotique, Home Assistant, ESPHome, DIY, circuit imprimé KiCad, JLCPCB, impression 3D.
