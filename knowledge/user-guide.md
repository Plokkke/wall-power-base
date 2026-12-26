# Guide d'utilisation

Deux lecteurs : celui qui **conçoit un appareil** à poser sur le socle, et celui qui **installe le socle** au mur. Vocabulaire : [`lexique.md`](lexique.md). Raisons des choix : [`architecture.md`](architecture.md).

> [!WARNING]
> Le socle travaille en 230 V. C'est un prototype non certifié : l'installer demande de savoir couper, vérifier et raccorder un circuit secteur.

## Concevoir un appareil

C'est **le contrat** : il ne change plus une fois un appareil fabriqué. Les cotes viennent de [`geometry.toml`](../geometry.toml) : un script ou un modèle les lit là, sans les recopier.

### Interface électrique

| | |
|---|---|
| Tension | **5 V** continu isolé du secteur (± 2,5 %, ondulation 200 mV crête à crête au plus) |
| Courant | **2 A au plus**, tous usages compris (10 W) |
| Embase, côté socle | **JST XH 2 points**, pas de 2,5 mm, B2B-XH-A (LCSC C158012) |
| Fiche, côté câble | boîtier **XHP-2**, contacts sertis SXH, 2 fils AWG22 souples |
| Broche 1 (en haut, vu de face) | **+ 5 V** |
| Broche 2 (en bas) | **masse** |
| Mise en route | environ 0,6 s après l'arrivée du secteur |
| Surcharge | la sortie se coupe puis réessaie seule, dès 115 % de la puissance |

L'autre bout du câble est libre : connecteur, bornier ou fils soudés.

À prévoir dans l'appareil :

- **une diode en série sur l'entrée 5 V** si l'appareil a une autre alimentation (USB) : il ne doit jamais renvoyer de courant vers le socle ;
- une TVS et un condensateur réservoir sur l'entrée ;
- un interrupteur s'il en faut un : le socle n'en a pas.

> [!CAUTION]
> Les câbles XH tout faits n'ont **pas tous le même ordre de fils**, et la couleur ne prouve rien. Mesurer la polarité au multimètre avant le premier branchement.

Une autre tension prendra **un autre connecteur**, jamais celui-ci.

### Interface mécanique

![Plan coté de l'interface](interface.svg)

Cotes en millimètres. En gris : les lumières des vis de la boîte.

- **Accroche** : deux languettes de l'appareil entrent derrière le bord haut de la platine, dans les encoches en biseau, puis l'appareil pivote vers le mur.
- **Verrou** : trois bossages de l'appareil se clipsent dans les creux de la tranche du bas.
- **Câble** : embase et fiche restent derrière la face avant ; seuls les fils sortent. Le dos de l'appareil laisse donc un creux devant l'ouverture, pour le coude des fils et le mou du câble.
- **Vis de la boîte** : leurs têtes se logent dans la platine si elles font au plus Ø 6,4 mm et 1,6 mm d'épaisseur. Sinon elles dépassent : prévoir un creux au dos de l'appareil.
- **Sens** : les encoches n'existent qu'en haut, un appareil ne se pose pas à l'envers.

**Pas encore fixés** : le jeu des languettes et des bossages, la vis anti-enfant, la longueur du câble et le poids admissible. Ils se règlent avec le premier appareil ([`backlog.md`](backlog.md)).

## Installer le socle

Il faut une **boîte d'encastrement Ø 67 mm**, vis à 60 mm d'entraxe. Le socle s'enfonce d'environ 30 mm, sans compter les fils : préférer une boîte de **50 mm** de profondeur (à confirmer à l'essai).

1. **Couper le disjoncteur** du circuit et vérifier l'absence de tension au bornier ou sur les fils.
2. Mettre le fusible dans son support : **T1A 250 V temporisé, format TR5**, jamais un autre calibre.
3. Dénuder la phase et le neutre sur 6 à 7 mm (2,5 mm² au plus) et les serrer dans le bornier : **L** = phase, **N** = neutre, 0,4 N·m. Les vis se prennent par le bas de la carte, donc **avant** de la fixer sur la platine. Tirer sur chaque fil pour vérifier.
4. La terre ne se raccorde pas : l'isoler et la ranger au fond de la boîte.
5. Visser la carte derrière la platine avec ses trois vis M2,5 ; elle ne se monte que dans un sens.
6. Ranger les fils au fond, poser la platine, **flèche du dos vers le haut**, la mettre de niveau et serrer les deux vis de la boîte.
7. Remettre le courant et mesurer l'embase au multimètre : **5 V, + en haut**.

## Poser et déposer un appareil

- **Pose** : brancher la fiche, loger le mou du câble, accrocher en haut, pivoter, clipser en bas.
- **Dépose** : déclipser en bas, pivoter, décrocher, puis débrancher en tenant **la fiche, pas les fils**.

## En cas de panne

| Symptôme | À regarder |
|---|---|
| Pas de 5 V | disjoncteur ; puis, **courant coupé**, le fusible T1A |
| Le 5 V apparaît et disparaît | l'appareil tire trop de courant ou est en court-circuit : le débrancher et mesurer à nouveau |
| Le fusible saute de nouveau après remplacement | ne pas insister : la carte est en défaut |
| 5 V à l'embase, appareil éteint | câble, polarité, interrupteur de l'appareil |
