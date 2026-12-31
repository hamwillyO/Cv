# Les métiers de l'informatique, en suivant un message

Trois pages web qui racontent la même histoire de trois façons :

- `film-3d.html` : un film d'animation 3D de deux minutes et quart, avec dialogues, musique et sous-titres.
- `dessin-anime.html` : la version dessinée, en huit séquences, racontée par Ahmed avec musique et bruitages.
- `index.html` : six démonstrations à manipuler, une par métier.

Aucun suivi, aucun cookie, aucun chargement extérieur. Ouvrez les fichiers dans un navigateur, ou publiez-les avec GitHub Pages.

## Modifier le film

Les sources sont dans `film-3d-source/`. `npm install` puis `npm run build` recrée `film-3d.html`. Les dialogues sont dans `voix.py`, la musique et les bruitages dans `bande.py`. Le son du dessin animé vient de `bande-dessin.py`.

Moteur 3D : [three.js](https://threejs.org) (licence MIT). Voix de synthèse : [Supertonic 3](https://github.com/supertone-inc/supertonic), lue avec [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx).
