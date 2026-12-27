# Montage au mur

Le socle se pose comme une prise domestique, sur une boîte d'encastrement standard.

> [!WARNING]
> Le socle travaille en **230 V** et c'est un prototype non certifié. Ce guide ne remplace ni la norme NF C 15-100 ni un électricien.

## Ce qu'il faut

| | |
|---|---|
| Boîte d'encastrement | 1 poste, **Ø 67 mm**, vis à **60 mm** d'entraxe, **50 mm de profondeur** conseillés : le socle en prend environ 30, sans les fils (à confirmer à l'essai) |
| Trou, cloison creuse | scie cloche **Ø 67 mm** (ou le diamètre indiqué sur la boîte) |
| Trou, mur plein | boîte à sceller : trépan au diamètre indiqué par son fabricant, plus grand que 67 mm |
| Alimentation | **phase et neutre**, fils rigides de **1,5 mm²** (le bornier accepte 2,5), sous gaine jusque dans la boîte ; circuit protégé par un disjoncteur (16 A au plus en 1,5 mm²) et un différentiel 30 mA |
| Couleurs | neutre **bleu** ; phase **rouge, marron ou noir** ; terre **vert-jaune** |
| Outils | vérificateur d'absence de tension, multimètre, pince à dénuder, tournevis |

**Et la terre ?** Le socle ne l'utilise pas : il n'a ni borne de terre, ni métal accessible. Mais le conducteur vert-jaune doit tout de même arriver dans la boîte, comme sur tout circuit : le laisser **en attente, isolé** dans une borne de connexion, au fond. Ne jamais s'en servir comme phase ou neutre.

## Étapes

1. **Couper le disjoncteur**, empêcher qu'on le réenclenche, et **vérifier l'absence de tension** sur les fils.
2. Percer, passer la gaine et les fils, fixer la boîte **au ras du mur**, ses vis de préférence sur un axe vertical ou horizontal.
3. **Raccorder le bornier**, carte sortie de la platine (les vis du bornier sont ensuite inaccessibles) : dénuder sur 6 à 7 mm, **phase sur L, neutre sur N**, serrer à 0,4 N·m, tirer sur chaque fil. L est du côté du convertisseur, N du côté du bord. Le fusible est après L : inverser les fils laisserait la phase sur la carte, fusible fondu.
4. **Visser la carte à la platine**, trois vis M2,5, sans forcer (un seul sens possible).
5. Ranger les fils au fond de la boîte sans appuyer sur les composants.
6. **Visser la platine à la boîte**, **flèche vers le haut** : la présenter de niveau, passer les deux vis de la boîte par l'avant, dans les lumières, corriger le niveau et serrer. Têtes de Ø 6 mm et 1,6 mm d'épaisseur au plus, sinon elles dépassent.
   Si les vis sont déjà en place, leurs têtes passent par le bout large des lumières : platine penchée de 12° vers la gauche, puis tournée vers la droite. À essayer : dans certaines boîtes, la carte pourrait buter sur les bossages des vis.
7. **Remettre le courant** et mesurer, sans appareil : **5 V** à l'embase, puis au bout du câble, fils séparés, **+ sur le rouge**. Couper de nouveau avant tout raccordement du câble.

> [!CAUTION]
> Ne jamais mettre sous tension une carte qui n'est pas vissée derrière sa platine, platine vissée sur la boîte : toutes les soudures du secteur sont à nu.
