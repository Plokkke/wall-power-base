# Règles du dépôt

Conventions des objets connectés : `../README.md` ; générales : `../../../COOKBOOK.md`. Règles de dessin KiCad : `../sauter-marapi-esphome/CLAUDE.md`. Partie secteur de référence : `../viessmann-optolink-esphome/`.

- Le **contrat avec les appareils** (connecteur, brochage, tension, courant : `knowledge/user-guide.md`) ne change plus une fois un appareil fabriqué : toute modification passe par l'accord de l'utilisateur, une mise à jour de `knowledge/architecture.md` et la mise à jour des appareils (`../home-intercom/`).
- Le contrat inclut les cotes de `geometry.toml` (section « Contrat ») : la carte et les appareils les lisent, aucune cote du contrat n'est recopiée ailleurs. Le plan coté du guide en est tiré : relancer `enclosure/scripts/interface-drawing.py` après tout changement. Les coupes du cadre d'exemple viennent de `enclosure/device.solidcraft` : relancer `enclosure/scripts/device-sections.py`. Pour la platine, le **modèle 3D fait foi** (`enclosure/platine.solidcraft`) : en cas d'écart, c'est `geometry.toml` et la documentation qu'on corrige.
- Rien du secteur ne doit atteindre l'embase, ni être accessible au doigt socle seul (sans appareil posé).
- Documentation : `README.md` présente le projet à un inconnu (modèle : `../viessmann-optolink-esphome/README.md`) ; les gestes sont dans `knowledge/fabrication.md`, `montage.md` et `user-guide.md` (usage), les raisons dans `architecture.md`. Pas de marqueur « DÉCIDÉ », malgré le cookbook.
- Vocabulaire : `knowledge/lexique.md` (boîte, socle, platine, carte, embase, ouverture, manchon…).
