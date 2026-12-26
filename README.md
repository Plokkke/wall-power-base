# wall-power-base

Le socle mural universel des appareils de la maison : il se visse sur une boîte d'encastrement, reçoit le **230 V** et fournit une **basse tension isolée (5 V)** sur un connecteur. Les appareils (le premier : [`home-intercom`](../home-intercom/README.md)) se branchent par un petit câble, puis **se posent** dessus : accrochés en haut, pivotés, clipsés en bas. Tout ce qui touche au secteur est ici ; la partie qu'on manipule, qu'on retire et qu'un enfant peut toucher n'en voit jamais.

> [!NOTE]
> **État du projet.** Décisions prises (ci-dessous et dans [`knowledge/architecture.md`](knowledge/architecture.md)) ; première platine à imprimer pour l'essai sur une boîte ([`enclosure/`](enclosure/README.md)) ; schéma et carte routée en ébauche ([`hardware/`](hardware/README.md)). Restent le bornier, le fusible, et la forme des crochets et du verrou côté appareil ([`knowledge/backlog.md`](knowledge/backlog.md)). Vocabulaire : [`knowledge/lexique.md`](knowledge/lexique.md).

## Ce que ça doit faire

- **Se poser sur une boîte d'encastrement NF C 15-100** (Ø 67 mm, vis de fixation à 60 mm d'entraxe), comme un interrupteur ou une prise.
- **Recevoir le 230 V sur un bornier à vis** (L, N ; appareil de classe II : la terre, si elle arrive dans la boîte, est isolée et ne se raccorde pas).
- **Protéger** : fusible temporisé sur porte-fusible, varistance, convertisseur AC/DC isolé, **3 mm dans l'air et 6 mm de ligne de fuite** entre le secteur et la basse tension.
- **Fournir 5 V, 2 A** à l'appareil, par un connecteur basse tension au fond d'une ouverture bordée d'un manchon : rien du secteur n'est accessible au doigt, socle seul.
- **Servir à tous les appareils muraux** : interphone aujourd'hui, demain d'autres (capteurs, écran, thermostat…). Le socle fixe la tension, comme un chargeur USB ; un appareil qui a besoin d'autre chose la fabrique lui-même.

## Le contrat avec les appareils

C'est la partie qui ne doit plus bouger une fois le premier appareil fabriqué. Les cotes (platine, encoches et creux de la pose, profondeur du connecteur) sont dans [`geometry.toml`](geometry.toml).

Un **câble court et souple** relie la carte du socle à l'appareil : la carte de l'appareil se place où elle veut, à la profondeur qu'elle veut. L'autre extrémité du câble est au choix de l'appareil (connecteur, bornier, fils soudés).

| Côté socle | |
|---|---|
| Embase | **JST XH 2 points**, B2B-XH-A (LCSC C158012), au fond d'une ouverture de la platine de 10 × 12 mm |
| Fiche du câble | boîtier XHP-2, contacts sertis SXH, 2 fils AWG22 (3 A par contact) |
| Broche 1 | **+ 5 V**, 2 A au plus |
| Broche 2 | **masse** |
| Profondeur | embase et fiche enfichées (9,8 mm) ne dépassent pas de la face avant : la carte est à 10,5 mm. Seuls les fils sortent ; l'appareil loge leur coude et le mou du câble |

La forme du connecteur empêche de brancher la fiche à l'envers, mais **les câbles XH tout faits ne suivent pas tous le même ordre de fils** : vérifier la polarité au multimètre avant le premier branchement.

Une autre tension (12 V…) prendra **un autre connecteur**, jamais celui-ci.

Côté appareil (la protection est déjà prévue dans `home-intercom`, dont les pointes sont à remplacer par le câble) : son propre interrupteur marche/arrêt sur le 5 V, une diode sur l'entrée du socle (l'USB de l'appareil ne renvoie jamais de courant vers le socle), une TVS et un condensateur réservoir. Le socle n'a **pas d'interrupteur** : le disjoncteur et le débrochage suffisent pour intervenir.

## Décisions déjà prises

- **Convertisseur Mean Well IRM-10-5** (5 V, 2 A, 10 W ; LCSC C2857903, environ 4,40 $). 2 A partout, même pour les appareils sobres : c'est une capacité, pas un courant imposé, et l'écart de prix avec un module de 5 W est d'environ 1 $. Préféré au Hi-Link HLK-10M05 (environ 1,50 $ de moins) pour ses certifications : il reste branché en permanence, y compris dans des chambres d'enfants. L'interphone demande jusqu'à environ 1,6 A (ampli 3 W, Wi-Fi, LED).
- **Pas de détrompage par courant** (lamelles de hauteurs différentes, envisagées puis écartées) : un appareil trop gourmand fait seulement passer le Mean Well en protection, rien ne brûle, et une panne muette (enfiché mais éteint) ressemble à un appareil cassé. Le détrompage sert à la **tension** : un connecteur différent par tension.
- **Fusible et varistance côté mur**, dans le socle.

## Références

- Conventions des projets d'objets connectés : [`../README.md`](../README.md) ; générales : [`COOKBOOK.md`](../../../COOKBOOK.md).
- **Partie secteur déjà faite** dans [`viessmann-optolink-esphome`](../viessmann-optolink-esphome/README.md) : bornier Kefa KF128, porte-fusible TR5, fusible T1A, varistance Bourns MOV-07D431K, distances d'isolement (`knowledge/architecture.md` § Alimentation, schéma dans `hardware/`).
- **Règles de dessin KiCad** : `CLAUDE.md` de [`sauter-marapi-esphome`](../sauter-marapi-esphome/CLAUDE.md) (domaines de tension séparés par une barrière rouge, référence LCSC sur chaque pièce, scripts d'export).
- **Premier appareil** : [`home-intercom/knowledge/architecture.md`](../home-intercom/knowledge/architecture.md) et ses pièces côté 5 V dans [`home-intercom/hardware/README.md`](../home-intercom/hardware/README.md).

## Le dépôt

| Dossier | Contenu |
|---|---|
| `geometry.toml` | les cotes lues par la carte et les appareils ; pour la platine, elles suivent le modèle 3D |
| `hardware/` | schéma et carte KiCad du socle (partie secteur et connecteur) |
| `enclosure/` | la platine imprimée : fixation sur la boîte, carte, ouverture du connecteur, crochets et verrou |
| `knowledge/` | architecture et décisions, backlog, lexique |

Pas de firmware : le socle est passif.
