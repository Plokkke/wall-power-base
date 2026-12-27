# Guide d'usage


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

L'embase a son côté ouvert, celui du détrompeur, à **droite** vu de face. Sens des fils de la fiche : [fabrication](fabrication.md#sens-des-fils-du-câble). L'autre bout du câble est libre : connecteur, bornier ou fils soudés.

À prévoir dans l'appareil :

- **une diode en série sur l'entrée 5 V** si l'appareil a une autre alimentation (USB) : il ne doit jamais renvoyer de courant vers le socle ;
- une TVS et un condensateur réservoir sur l'entrée ;
- un interrupteur s'il en faut un : le socle n'en a pas.

> [!CAUTION]
> Sur les câbles XH tout faits, **le fil rouge n'est pas toujours du même côté** de la fiche. Avant de raccorder l'appareil, vérifier que le rouge est bien en face de la broche 1 (+ 5 V) : à l'œil, fiche en main, ou au multimètre au bout du câble une fois branché au socle sous tension.

### Interface mécanique

![Plan coté de l'interface](../exports/interface.svg)

Cotes en millimètres. En gris : les lumières des vis de la boîte.

- **En haut** : deux encoches en biseau, ouvertes côté mur.
- **En bas** : trois creux dans la tranche, à mi-épaisseur. Calotte de sphère Ø 2,45, profondeur 0,61, rayon 1,53.
- **Câble** : embase et fiche restent derrière la face avant, seuls les fils sortent.
- **Vis de la boîte** : têtes noyées dans la platine jusqu'à 1,6 mm d'épaisseur ([montage](montage.md), étape 6).

## Poser et déposer un appareil

- **Pose** : brancher la fiche, loger le mou du câble, engager le haut avec le bas écarté du mur, rabattre, clipser en bas.
- **Dépose** : déclipser en bas, pivoter, décrocher, débrancher.

## Suggestion pour l'appareil

Un cadre à reprendre au dos de l'appareil : [`device.solidcraft`](../enclosure/device.solidcraft).

![Coupes du cadre accroché à la platine](../exports/device-sections.svg)

- Deux languettes s'accrochent en haut, trois bosses sur lames souples se clipsent en bas.
- Prévoir au dos la place des fils et du mou du câble.
- Si le boîtier dépasse de plus de 10 mm au-dessus du cadre, tailler son dos en biseau de 3°. Sinon il bute contre le mur à l'accrochage.

![Boîtier accroché en biais, puis clipsé](../exports/device-bevel.svg)
