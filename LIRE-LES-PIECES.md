# Projet Ocrelia · Comment lire les pièces

*Le sujet est dans [le README](README.md). Cette page dit comment ouvrir les fichiers, et ce que veulent dire leurs colonnes. Elle ne dit pas ce qu'il faut en conclure : c'est votre travail.*

**Pour ouvrir les CSV** (séparateur « ; », encodage UTF-8, décimales à virgule) :
- **Excel** : Données, puis « À partir d'un fichier texte/CSV » ; « Origine du fichier » : 65001 : Unicode (UTF-8) ; « Délimiteur » : point-virgule ;
- **Google Sheets** : d'abord Fichier, Paramètres, « Paramètres régionaux » : France ; puis Fichier, Importer, « Type de séparateur » : personnalisé, « ; ».

P2, P6 et P7 sont aussi fournis en classeurs .xlsx, prêts à ouvrir. Chaque classeur commence par un onglet **A_LIRE**, qui explique chaque colonne.

**Pour lire P2 (le portefeuille)** : c'est le portefeuille tel que la DSI le tient. Une case vide veut dire que la DSI n'a pas l'information.

**Pour lire P6 (le budget)** :
- deux sortes de dépenses : le **fonctionnement** (le *run*), ce que coûte chaque année ce qui tourne déjà ; la **construction** (le *build*), ce que coûte un projet, une fois, pendant qu'on le fait. Un projet terminé ajoute ensuite son abonnement ou sa maintenance au fonctionnement ;
- l'onglet `RUN_2026` donne le fonctionnement de 2026, poste par poste ; `PROJETS_2026`, les projets de l'année, déjà décidés ; `ENVELOPPE_2027`, l'argent prévu pour construire en 2027, puis chaque année à partir de 2028 ;
- **« hors enveloppe »** veut dire « payé par un autre budget » : la ligne ne prend rien sur les 1,3 M€, et elle n'est pas à arbitrer. Lisez la colonne commentaire ;
- d'où viennent les chiffres : `RUN_2026` vient de la comptabilité ; le coût de chaque logiciel, du portefeuille de la DSI (P2). Le lien avec le coût complet est la règle 4 du rendu.

**Pour lire P7 (les incidents)** :
- c'est l'export de l'outil de suivi du support de la DSI. **Un incident** est un problème signalé au support : une panne, une lenteur, une donnée fausse, ou une simple demande. Une ligne par incident ;
- `logiciel` : le logiciel touché, tel que le support le nomme ; « Réseau des magasins (hors portefeuille) » est une coupure de la ligne internet d'un magasin ;
- `site` : le magasin, l'entrepôt, le siège ou le site web ;
- `gravite`, de 1 à 4 : 1, une activité arrêtée ; 2, une activité dégradée ; 3, une gêne ; 4, une demande (pas une panne) ;
- `duree_arret_min` : le temps pendant lequel la fonction n'était plus disponible ;
- `ventes_perdues_estimees_eur` : une estimation du support. Une case vide veut dire « non estimé », un 0 « estimé à zéro » ;
- `resolu_par` : la DSI, l'éditeur du logiciel, un prestataire ou l'opérateur télécom ;
- **une même panne peut faire plusieurs lignes**, une par logiciel touché (par exemple, la coupure du réseau d'un magasin, puis ses caisses) : en additionnant les minutes d'arrêt de toutes les lignes, on compte la même panne plusieurs fois. Les ventes perdues, elles, sont estimées logiciel par logiciel : celles des lignes d'une même panne s'additionnent ;
- les magasins de Valdorée n'y figurent qu'à partir du 2 mars 2026, date du rachat ;
- **on ne lit pas tout** : dans le classeur, filtrez un logiciel ou une période, puis faites un tableau croisé dynamique qui compte les incidents, ou additionne les minutes d'arrêt et les ventes perdues, par logiciel, par mois, par site ou par gravité. Lisez ensuite les descriptions des lignes qui ressortent.

**Pour lire P10 (les produits)** :
- l'extrait de Valdorée, ce sont 500 produits tirés au hasard dans son catalogue (21 000 produits) ;
- l'extrait d'Ocrelia, ce sont les produits d'Ocrelia qui ressemblent à ceux de l'extrait de Valdorée, complétés au hasard jusqu'à 500 (sur 38 000) ;
- les codes EAN sont fictifs.
