# Backlog

| Sujet | Quoi | État |
|---|---|---|
| Essai de la platine | imprimer `enclosure/wall-power-base.stl` (PLA), la poser sur une boîte : centrage, lumières, planéité contre le mur, vis de la boîte (têtes, griffes) | à faire |
| Bornier | le KF128 prend le fil parallèle à la carte, sortie vers la paroi de la boîte (5 mm) : difficile à câbler. Chercher un bornier à **entrée verticale** (fil perpendiculaire à la carte, venant du fond de la boîte), à vis ou automatique, 2,5 mm², pas de 5 mm | à décider |
| Fusible | calibre du fusible temporisé pour l'IRM-10-5 (courant d'appel 40 A à froid sous 230 V) ; T1A repris de viessmann | à faire |
| Interphone | `../home-intercom/` attend encore des pointes (J1) et son script d'empreintes lit `[plots]`, retiré de `geometry.toml` : passer au câble | à faire |
| Câble | longueur, gaine, ordre des fils ; jeu réel de la fiche dans l'ouverture (la sortir sans tirer sur les fils) | à vérifier à l'essai |
| Crochets et verrou | forme côté appareil (crochets dans les deux encoches du haut, bossages dans les trois creux du bas), vis anti-enfant | à décider avec le boîtier de l'interphone |
| Profondeur de boîte | entretoises 7 mm + carte 1,6 mm + IRM-10-5 21,5 mm : environ 30 mm sous le nu du mur, 4 mm de plus qu'avec les plots ; il reste environ 10 mm pour les fils dans une boîte de 40 mm, conseiller 50 mm ? | à vérifier à l'essai |
| Carte | ébauche routée (`hardware/`) ; revoir après le choix du bornier et du fusible ; modèle 3D de l'IRM-10 (absent de KiCad) pour le `.step` du boîtier | en cours |
| Exports | `hardware/scripts/export.sh` fait ; il appelle les scripts JLCPCB de `viessmann-optolink-esphome` : les remonter dans un endroit partagé | à faire |
| Dépôt | dépôt git local créé ; reste `Plokkke/wall-power-base` sur GitHub | à faire |
