# Architecture et décisions

Contexte : [`README.md`](../README.md). Contrat avec les appareils : [`user-guide.md`](user-guide.md). Vocabulaire : [`lexique.md`](lexique.md). Cotes : [`geometry.toml`](../geometry.toml), lu par la carte et les appareils ; pour la platine, il suit le modèle 3D (`enclosure/wall-power-base.solidcraft`), qui fait foi.

## Principe

- **DÉCIDÉ** Un socle mural sur boîte d'encastrement NF C 15-100 porte tout le secteur (bornier à vis, fusible temporisé, varistance, convertisseur isolé) ; l'appareil se pose dessus et ne reçoit que la basse tension.
- **DÉCIDÉ** Socle **universel en 5 V** : tous les appareils muraux de la maison s'y posent. Une variante 12 V éventuelle aura un autre connecteur.
- **DÉCIDÉ** Mean Well **IRM-10-5** (5 V, 2 A) pour tous les socles 5 V.
- **DÉCIDÉ** Pas de détrompage par courant.
- **DÉCIDÉ** Pas d'interrupteur sur le socle : il est sur l'appareil, côté 5 V.

- **DÉCIDÉ** Fusible **T1A** temporisé (Littelfuse 372, 37211000001), vérifié par le calcul. Il fond à 7,5 A²s (fiche Littelfuse). L'appel de l'IRM-10 (40 A à froid sous 230 V, fiche Mean Well) en demande environ 0,15 avec un condensateur d'entrée estimé à 22 µF (Mean Well ne le publie pas), et 1,6 même si les 40 A duraient 1 ms entière. En régime, 0,15 A. Limite connue : son pouvoir de coupure est de 35 A ; sur un court-circuit franc, c'est aussi le disjoncteur du tableau qui protège.

- **DÉCIDÉ** Bornier **Kefa KF128R-5.08** (LCSC C475082), broches coudées : les fils rigides arrivent droit du fond de la boîte au lieu de se plier dans 5 mm contre la paroi. Il occupe 10,2 × 15,2 mm sur la carte (broches comprises), logé entre le porte-fusible et la vis du bas ; ses vis se serrent carte sortie de la boîte.

## Socle

- **DÉCIDÉ** Toute l'électronique est **dans la boîte** : la carte est vissée derrière la platine, composants vers le fond de la boîte. Seule la platine dépasse du mur ; l'appareil la recouvre.
- **DÉCIDÉ** (26/12/2026, remplace les pointes à ressort sur plots) Liaison par **câble court**, sur une embase **JST XH 2 points** de la face avant de la carte : broche 1 = + 5 V, broche 2 = masse. Pourquoi : les pointes imposaient à l'appareil une carte à distance fixe de la platine, donc peu d'épaisseur et des composants sur les deux faces ; un câble laisse la carte de l'appareil libre, LED en façade comprises. Écartés : l'USB-C (contrôleur côté socle, câbles de moins de 10 cm raides), un connecteur 4 points qui prévoirait le 12 V (YAGNI). Le XH tient par friction : il convient à des déposes occasionnelles.
- **DÉCIDÉ** La carte est à **10,5 mm de la face avant** : l'embase et sa fiche (9,8 mm) ne dépassent pas de la platine.
- **DÉCIDÉ** L'embase est **décentrée** (19,5 mm à droite, vu de face) : elle est traversante et ses broches ressortent côté composants, où l'IRM-10-5 occupe le centre.
- **DÉCIDÉ** Un **manchon** descend de l'ouverture jusqu'à la carte : sans lui, un doigt d'enfant passerait derrière la platine, où sont les soudures du secteur.
- **DÉCIDÉ** **Pose** : l'appareil s'accroche en haut de la platine (crochets), pivote, se clipse en bas (verrou). Le bord haut a deux **encoches en biseau** côté mur, le bord bas trois **creux** dans sa tranche.
- **DÉCIDÉ** Platine **carrée, 74 × 74 × 3,5 mm** (remplace 72 × 80 × 4 mm). Son sens est donné par les encoches, sur le seul bord haut, et par une flèche au dos : un appareil ne s'accroche pas sur une platine tournée.
- **DÉCIDÉ** Platine fixée sur la boîte par ses deux vis Ø3 mm, dans des lumières en arc à 60 mm d'entraxe sur les **deux axes** (±12° pour la mettre de niveau) : elle va sur toute boîte, vis horizontales ou verticales.
- **DÉCIDÉ** Carte vissée sur la platine par **inserts laiton M2,5 posés à chaud** dans des bossages (vis autotaraudeuses pour un essai) : c'est la pose qui charge la fixation (fils rigides repoussés dans la boîte, qui tirent sur le bornier), et une languette imprimée cède ou flue sous cet effort.
- **DÉCIDÉ** **Aucun métal de fixation près du secteur** : les vis de la carte (et leurs inserts) sont à **7 mm au moins du cuivre secteur** (6 mm d'isolement plus le débord de la tête de vis), vérifié par la DRC (`mains_to_mounting_holes`) ; le manchon de l'embase appuie aussi sur la carte, sans vis. Un insert laiton n'est séparé de la face avant que par quelques millimètres de plastique : une vis ne doit jamais pouvoir toucher le secteur.
- **DÉCIDÉ** Trois vis **désalignées** : la carte ne se visse sur la platine que dans un sens.
- **DÉCIDÉ** Carte ronde **Ø 61 mm, entaillée sur les quatre axes** des vis de la boîte : un cercle de Ø 53 qui passe entre les bossages ne laisse pas la place du bornier, du fusible et de la varistance à côté de l'IRM-10-5. Composants sur le dessus (vers le fond de la boîte), connecteur sur le dessous (vers la platine).
- **DÉCIDÉ** Platine en **PETG** (PLA pour les essais seulement). Ce n'est pas le feu qui écarte le PLA (PLA, PETG et ASA brûlent tous ; les remparts sont la boîte, autoextinguible, et l'IRM-10, en boîtier V-0 noyé de silicone) mais la chaleur : la transition vitreuse du PLA est vers 55–60 °C, l'IRM-10-5 (77 % de rendement) dissipe environ 2,4 W à 8 W de sortie dans une boîte fermée, et Mean Well le déclasse dès 50 °C ambiants. Sous effort permanent, le PLA flue : vis desserrées, verrou qui prend du jeu.
