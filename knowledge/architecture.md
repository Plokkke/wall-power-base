# Choix de conception

Les partis pris du socle et leurs raisons. Les cotes sont dans [`geometry.toml`](../geometry.toml), l'interface avec les appareils dans le [guide d'usage](user-guide.md).

## Principe

- **Tout le 230 V reste dans le mur.** L'appareil, qu'on manipule et qu'un enfant peut toucher, ne reçoit que du 5 V isolé.
- **Un seul socle pour tous les appareils : 5 V, 2 A.** Un appareil qui a besoin d'une autre tension la fabrique lui-même.
- **Un connecteur par tension.** Un éventuel socle 12 V aura un autre connecteur, pour qu'on ne puisse pas se tromper.
- **Pas d'interrupteur sur le socle.** S'il en faut un, il est sur l'appareil.

## Électronique

- **Convertisseur Mean Well IRM-10-5**, un peu plus cher qu'un Hi-Link mais certifié : il reste branché en permanence, y compris dans une chambre d'enfant.
- **Fusible T1A temporisé** : il supporte par le calcul l'appel de courant du convertisseur (à confirmer sur les premières cartes). Il coupe 35 A au plus ; un court-circuit franc relève aussi du disjoncteur.
- **Câble court et JST XH 2 points**, plutôt que des contacts à ressort, qui imposeraient la position de la carte dans l'appareil, ou de l'USB-C, plus complexe et aux câbles trop raides. Il tient par friction : fait pour des déposes occasionnelles.
- **Bornier à entrée par l'arrière** : les fils rigides arrivent droit du fond de la boîte.

## Sécurité

- **6 mm entre le 230 V et le 5 V**, et 7 mm entre le 230 V et les vis de la carte, vérifiés par la DRC.
- **Un manchon entoure le connecteur** jusqu'à la carte : aucun doigt n'atteint les soudures du secteur, même sans appareil.

## Mécanique

- **L'électronique est dans la boîte** : seule la platine dépasse du mur, et l'appareil la recouvre. Connecteur et fiche ne dépassent pas de la platine.
- **Un seul sens de montage** : encoches en haut seulement pour l'appareil, vis désalignées pour la carte.
- **Accroche en haut, clips en bas** : l'appareil se pose et se retire sans outil.
- **Lumières de vis sur les deux axes** : la platine va sur une boîte aux vis horizontales ou verticales, et se règle de niveau.
- **Inserts laiton pour fixer la carte** : les fils rigides tirent dessus à la pose, des clips imprimés céderaient.
- **Platine en PETG, pas en PLA** : le PLA se ramollit vers 55-60 °C et se déforme sous effort, or le convertisseur chauffe dans une boîte fermée.
