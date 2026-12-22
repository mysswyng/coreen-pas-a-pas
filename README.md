# 한국어 노트 · Coréen pas à pas

Appli web gratuite d'aide à l'apprentissage du coréen pour francophones débutants (niveaux 1 et 2).

**Utiliser l'appli :** https://mysswyng.github.io/coreen-pas-a-pas/

Installable sur téléphone et ordinateur, utilisable hors ligne après une première ouverture.

## Pourquoi cette appli ?

J'apprends le coréen depuis plusieurs années. J'ai suivi trois parcours : l'Institut du Roi Sejong, des cours particuliers sur Preply, et aujourd'hui DD Coréen. Chacun m'a apporté quelque chose de différent : une méthode, un regard, des points de grammaire que les autres n'avaient pas abordés.

Je ne parle pas encore couramment, loin de là. Mais je travaille mon coréen tous les jours : je remplis des calepins, je prends des notes, je cherche des moyens mnémotechniques pour retenir.

Au fil des années, j'ai réuni des dizaines de fiches. En changeant de professeur, on revoit certaines notions, on en découvre d'autres, et je ne me souviens pas toujours de ce que j'ai déjà vu, ni de la fiche où je l'avais noté.

J'ai donc créé cette appli pour tout réunir au même endroit : la grammaire, le vocabulaire, l'alphabet, les nombres, la conjugaison. Elle tient dans le téléphone, fonctionne hors ligne, et on retrouve une tournure, un verbe ou un mot en quelques secondes.

L'onglet Voyage propose des phrases simples pour se débrouiller en Corée, et quelques conseils tirés de mon expérience. Les Coréens sont touchés quand on fait l'effort de parler leur langue ; s'ils passent à l'anglais pour nous aider, ce n'est pas un échec : on continue, et on progresse.

Une appli faite par une apprenante, pour les apprenants. Elle ne remplace pas un professeur : elle sert de mémoire, toujours à portée de main. Les contenus sont vérifiés, et l'appli s'enrichit au fil des cours.

## Comment l'appli a été faite

Un travail à deux, piloté par une humaine. L'idée est la mienne, et j'ai apporté mes fiches, mes notes et mes supports. Une IA (Claude) a codé l'application et m'a aidée à mettre les fiches en forme. J'ai ensuite tout relu, corrigé et retravaillé : je challenge l'IA et je valide chaque changement. Une IA ne fait pas tout : le regard humain reste indispensable pour vérifier que tout est juste.

Orthographe, syntaxe et sens sont contrôlés avec des dictionnaires et des ressources publiques (dont le dictionnaire Naver). Une erreur ? Merci de la signaler.

Merci à celles et ceux qui m'ont appris le coréen : DD Coréen, ma professeure sur Preply et l'Institut du Roi Sejong. Chaque professeur explique à sa manière ; ces fiches sont ma façon de comprendre, avec mes mots. Les éventuelles erreurs sont les miennes.

## Ce qu'on y trouve

| Onglet | Contenu |
|---|---|
| Alphabet | voyelles, consonnes, ordre des traits, syllabes, batchim, espaces dans la phrase, intonation |
| Grammaire | 87 fiches du cours + 4 fiches « mécanique des mots » + 1 fiche « petits mots faciles à confondre », exemples à écouter, fiches à imprimer |
| Conjugaison | temps, irréguliers, mémo « Transformer un verbe » |
| Lexique | environ 1 200 mots classés par thème, voix de synthèse et lien vers le dictionnaire Naver |
| Repères | nombres, heure, dates, questions, classificateurs, météo, positions |
| Cartes mémoire | répétition espacée, prononciation au micro |
| Quiz | 10 questions par thème |
| Voyage | phrases de survie, mode « montrer », astuces pratiques |

## Fichiers
- `index.html` : l'appli
- `data.json` : fiches de grammaire, lexique, conjugaison
- `transformer.html` : mémo « Transformer un verbe »
- `manifest.webmanifest`, `sw.js`, `icon-*.png` : installation et hors-ligne
- `outils/` : mise à jour à partir des fiches (`extract.py` → `highlight.py` → `corrections.py`)

## Droits d'auteur

© 2026 Gaëtane Tricot — Tous droits réservés.

Le contenu (fiches, lexique, textes, exemples) et le code de cette application sont protégés par le droit d'auteur. Vous pouvez utiliser l'appli librement pour apprendre. Toute reproduction, copie, modification ou réutilisation, même partielle, est interdite sans autorisation écrite. Voir le fichier `LICENCE`.
