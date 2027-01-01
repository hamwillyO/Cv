# Les métiers de l'informatique, en suivant un message

Quatre pages web sur les mêmes métiers, de quatre façons :

- `une-seconde.html` : la version pour adultes. Un film illustré de moins de deux minutes sur ce qui se passe pendant qu'un message voyage.
- `film-3d.html` : un film d'animation 3D de deux minutes et quart, avec dialogues, musique et sous-titres.
- `dessin-anime.html` : la version dessinée, en huit séquences, racontée par Ahmed avec musique et bruitages.
- `index.html` : six démonstrations à manipuler, une par métier.

Aucun suivi, aucun cookie, aucun chargement extérieur. Ouvrez les fichiers dans un navigateur, ou publiez-les avec GitHub Pages.

## Modifier le film

Les sources sont dans `film-3d-source/`. `npm install` puis `npm run build` recrée `film-3d.html`. Les dialogues sont dans `voix.py`, la musique et les bruitages dans `bande.py`. Le son du dessin animé vient de `bande-dessin.py`.

Moteur 3D : [three.js](https://threejs.org) (licence MIT). Voix de synthèse : [Supertonic 3](https://github.com/supertone-inc/supertonic), lue avec [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx).

## Modifier « Une seconde »

Les sources sont dans `une-seconde-source/`. `decoupe.py` sépare un personnage de son décor, `voix.py` enregistre la narration, `bande.py` compose le son et `python3 assemble.py` recrée `une-seconde.html`.

Illustrations créées avec un outil d'IA, narration en voix de synthèse. Polices Archivo et IBM Plex Mono (licence OFL).
