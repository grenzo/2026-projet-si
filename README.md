# Projet · Ocrelia : le dossier du comité de direction

**Urbanisation et gouvernance des SI · Polytech Marseille**

| | |
|---|---|
| **Le travail** | En groupe de 3 de préférence (de 2 si besoin), le même groupe du début à la fin. Le sujet et la notation sont les mêmes pour tous. |
| **Le temps** | Quatre heures en séance pour démarrer, puis la suite hors séance. |
| **Les cours utiles** | Le **CM1** (les cinq ruptures du SI), le **CM2** (les bonnes pratiques qui les réparent), le **CM3** (la carte) et le **CM4** (les échanges et les données), dès le départ. Le **CM5** (le patrimoine, le cloud, les risques et la loi, qui décide, la trajectoire) se fait pendant le projet. Pour démarrer, [l'aide-mémoire](AIDE-MEMOIRE.md) suffit : il résume dès maintenant tout ce dont le projet a besoin, CM5 compris. |
| **Le rendu** | Un **dossier de décision d'une quinzaine de slides**, que vous construisez vous-mêmes, ses annexes (6 au plus), votre classeur de calcul et une notice d'une page, déposés dans le dossier Drive de votre groupe. Voir [le rendu](#le-rendu). |
| **La date limite** | Elle est donnée par l'enseignant. Un jury suit le rendu : des questions y sont posées à chacun. |


*Entreprise, personnes, logiciels et documents fictifs. Les faits réels (une loi, une norme) sont signalés comme tels.*

**Par où commencer**
1. **Avant la séance de quatre heures** : ce README en entier, puis [l'aide-mémoire](AIDE-MEMOIRE.md), environ 40 minutes. La séance sert à lire les pièces.
2. **Au début de la séance** : vos documents partagés (l'encadré ci-dessous).
3. **Pendant la séance** : [la lettre du directeur général (P1)](pieces/P1-lettre-de-mission.pdf), puis les autres pièces, en vous les répartissant ([comment lire les pièces](LIRE-LES-PIECES.md)). C'est l'étape 1.
4. **Ensuite, hors séance** : [les étapes conseillées](#les-étapes-conseillées-pour-arriver-au-bout) 2 à 8, pour répondre aux sept questions [du rendu](#le-rendu).
5. **Avant de déposer** : [la liste « Avant de rendre »](#avant-de-rendre).

> **Vos documents partagés**, nommés « Ocrelia – Nom1 – Nom2 (– Nom3) », et partagés tout de suite, en Éditeur, avec vos coéquipiers et avec l'enseignant :
> - vos slides, dans l'outil de votre choix (Google Slides, PowerPoint…) ; [un thème aux couleurs d'Ocrelia](rendu/theme-ocrelia.pptx) est fourni, si vous le voulez ;
> - votre classeur de calcul ;
> - dans ce classeur, un onglet **journal des contradictions** : le fait, la pièce qui le dit, la pièce qui dit autre chose, ce qu'il faut vérifier, et ce que vous avez tranché, et pourquoi.

---

## La situation

**Ocrelia** est une enseigne de bricolage et de jardin du Sud-Est : 25 magasins de Nîmes à Toulon, un entrepôt à Salon-de-Provence, un site de vente en ligne. Le 2 mars 2026, elle a racheté **les Jardins Valdorée**, 8 magasins du Vaucluse et de la Drôme, qui ont leurs propres logiciels. Ensemble, les deux enseignes comptent 33 magasins et 1 450 salariés.

Pour 2027, huit demandes de projets sont arrivées à la DSI : elles coûtent **2,07 M€**. Le comité de direction n'a que **1,3 M€**. Il se réunit le 15 décembre 2026 pour choisir, et pour fixer la route du SI jusqu'en 2030.

**L'intégration de Valdorée** dans l'ERP d'Ocrelia n'est pas l'une des huit demandes : elle est décidée et financée à part (P1, P6). Vous dites comment et quand la faire, et vos dates en tiennent compte.

**Votre rôle** : vous êtes l'équipe d'urbanisme du SI d'Ocrelia. Le directeur général vous demande de préparer la décision du comité. Sa lettre de mission est la pièce P1 : lisez-la en premier.

---

## Le dossier : les dix pièces

*Toutes les pièces sont dans ce dépôt. Lisez-les toutes : chacune apporte quelque chose qu'on ne trouve pas ailleurs, et certaines se contredisent. Quand deux pièces se contredisent, c'est à vous de trancher, en disant pourquoi.*

**Ce que disent les pièces, et ce qu'il faut en faire.** Les fiches de demande (P5) et les entretiens (P4) disent ce que **pensent et veulent** les personnes : leurs dépendances, leurs dates, leurs certitudes sont à vérifier dans les autres pièces. Les données (P2, P6, P7, P10) se calculent. Une affirmation qui ne s'appuie que sur la parole de celui qui demande ne suffit pas.

**Les montants** sont hors taxes (HT), sauf quand la pièce écrit TTC.

| Pièce | Ce que c'est | Le fichier |
|---|---|---|
| **P1** | La lettre de mission du directeur général | [PDF](pieces/P1-lettre-de-mission.pdf) |
| **P2** | Le portefeuille d'applications, tel que la DSI le tient | [classeur](donnees/Ocrelia-portefeuille.xlsx) · [CSV](donnees/portefeuille.csv) |
| **P3** | La carte du SI, dessinée au tableau par le DSI | [photo](pieces/P3-carte-au-tableau.jpg) |
| **P4** | Six comptes rendus d'entretien (le DSI, la directrice financière, le directeur des magasins, la directrice e-commerce, le responsable de l'entrepôt, la responsable de l'intégration de Valdorée) | [PDF](pieces/P4-comptes-rendus-entretiens.pdf) |
| **P5** | Les huit fiches de demande, avec l'avis de la DSI | [PDF](pieces/P5-fiches-de-demande.pdf) |
| **P6** | Le budget du SI : 2026, et l'enveloppe 2027 | [classeur](donnees/Ocrelia-budget-SI.xlsx) |
| **P7** | Les incidents d'une année (octobre 2025 à septembre 2026), environ 1 200 lignes | [classeur](donnees/Ocrelia-incidents-2025-2026.xlsx) · [CSV](donnees/incidents-2025-2026.csv) |
| **P8** | Trois e-mails : de la place de marché Maisonia ; à la comptabilité fournisseurs ; de la directrice financière | [P8-a](pieces/P8a-mail-maisonia.png) · [P8-b](pieces/P8b-mail-coordonnees-bancaires.png) · [P8-c](pieces/P8c-mail-facture-electronique.png) |
| **P9** | Une lettre de l'éditeur des caisses de Valdorée, scannée | [PDF](pieces/P9-lettre-editeur-caisses-scan.pdf) |
| **P10** | Deux extraits de 500 produits, un par enseigne | [Ocrelia](donnees/produits-ocrelia-extrait.csv) · [Valdorée](donnees/produits-valdoree-extrait.csv) |

**Comment lire les pièces** : ouvrir les CSV, les colonnes de P2, P6, P7 et P10, ce que veut dire une case vide : [la page LIRE-LES-PIECES](LIRE-LES-PIECES.md).

---

## Le rendu

**Vous préparez un dossier de décision**, que le directeur général lit en dix minutes avant le comité du 15 décembre. Ce n'est pas le compte rendu de votre travail : c'est **votre recommandation, et ses preuves**.

| Ce que vous rendez | Ce que c'est | La taille | Qui le lit |
|---|---|---|---|
| **Le dossier** | votre recommandation | une quinzaine de slides, couverture comprise, en PDF ; les intercalaires ne sont pas nécessaires | le comité, et d'abord le directeur général |
| **Les annexes** | les preuves : les tableaux complets, les calculs détaillés, le calendrier fin ; la dernière est la liste des sources | 6 au plus, numérotées de A1 à A6, en PDF : dans un seul fichier, ou une annexe par fichier. C'est un maximum, pas un objectif | le correcteur et le jury, pour vérifier |
| **Le classeur** | vos calculs, un onglet par calcul, et le journal des contradictions (voir [le classeur de calcul](#le-classeur-de-calcul)) | un fichier .xlsx, ou le lien de votre Google Sheets, partagé en Éditeur avec l'enseignant | le correcteur |
| **La notice du dépôt** | ce que contient chaque fichier déposé : le dossier, chaque annexe, le classeur et ses onglets, un script s'il y en a un | une page, en PDF | le correcteur, en premier |

Le dossier se lit seul : on ne doit jamais avoir besoin d'une annexe pour comprendre une slide. Une annexe ne sert qu'à prouver ; le dossier la cite par son numéro (« voir A3 »), et elle peut être un tableau de votre classeur, collé tel quel. Un outil obligatoire (voir plus bas) laissé en annexe ne compte qu'à moitié.

**Le dépôt** : tous ces fichiers vont dans le dossier Drive de votre groupe, indiqué par l'enseignant. Nommez-les « Ocrelia – Nom1 – Nom2 (– Nom3) », suivi de ce qu'ils sont : « – dossier » ; « – annexes » si elles sont dans un seul fichier, ou « – A1 », « – A2 »… ; « – classeur » ; « – notice ». Un script, s'il y en a un, se dépose avec le classeur, et la notice dit ce qu'il calcule.

**La forme est libre** : l'outil, l'ordre de vos slides, le nombre de slides par sujet, vos titres. C'est à vous de construire le fil de votre recommandation. Le thème d'Ocrelia ne contient aucune consigne : seulement des couleurs, une couverture, une slide de contenu avec un pied pour les sources, un intercalaire et une slide pour la liste des sources.

### Ce que le comité doit trouver dans votre dossier, à coup sûr

Le comité se pose **sept questions** : les cinq de la lettre du directeur général (P1), plus la décision à voter et le SI visé. Votre dossier répond à chacune ; l'ordre et la manière sont à vous. La colonne du milieu dit ce qui doit être **dans le dossier**, la dernière ce qui peut aller en annexe ou dans le classeur.

| La question du comité | Dans le dossier, à coup sûr | En annexe ou dans le classeur |
|---|---|---|
| 1. **Que devons-nous décider le 15 décembre ?** | **La décision demandée, sur la première slide après la couverture** : ce qu'on finance en 2027, et pour combien ; ce qu'on reporte ou refuse, et jusqu'à quand ; le risque qui reste ; ce qu'on demande au comité de voter. Elle se suffit à elle-même : le directeur général ne lira peut-être qu'elle. | |
| 2. **Qu'avons-nous, et que vaut-il ?** | La **carte de l'existant**, Valdorée compris : les logiciels, les flux, la nature de chaque flux (un fichier la nuit, une API, l'EDI, une ressaisie), et le point dur. **Les ruptures que la carte révèle** (les cinq ruptures du CM1 sont dans l'aide-mémoire ; montrez celles que vous y voyez), montrées sur elle. La **grille TIME** de tous les logiciels. Au moins **trois indicateurs** calculés à partir des pièces, et ce que chacun dit. Un indicateur est un chiffre qui dit quelque chose parce qu'on le compare : une part, un taux, un total rapporté à autre chose (le budget, un seuil, l'année d'avant). | La raison de chaque case TIME ; le calcul des indicateurs |
| 3. **Qu'est-ce qui nous oblige, et qu'est-ce qui peut nous arrêter ?** | Les **obligations** qui s'appliquent à Ocrelia (d'où elles viennent, depuis quand, ce qu'elles imposent, si Ocrelia est en règle), et celles qu'on vous oppose à tort. Les **risques principaux**, classés en gravité et en vraisemblance, chacun appuyé sur un fait. Pour les logiciels les plus critiques, le **RPO et le RTO** que vous proposez. | Le détail des incidents ; les références des textes officiels, dans la liste des sources (on ne colle pas les textes) |
| 4. **Que finance-t-on en 2027, et pourquoi ?** | **Le tableau des demandes passées aux quatre critères**, dans l'ordre du cours, qui est un ordre de priorité (voir l'aide-mémoire) : l'obligation, le risque, les dépendances, la valeur au coût complet ; et pour chacune, la rupture qu'elle corrige, s'il y en a une. **L'arbitrage** : la liste retenue, le total de la construction (au plus 1,3 M€), le critère qui a fait entrer chaque demande, ce que l'ensemble ajoute au fonctionnement chaque année, ce qui est reporté, et le point faible assumé. **Des dates qui tiennent** en 2027, intégration de Valdorée comprise. | Le coût complet sur quatre ans, demande par demande ; le calendrier détaillé de 2027 |
| 5. **Vers quel SI allons-nous, et à quelles conditions nos projets réussiront-ils ?** | Ce que le SI doit permettre en 2030 (les objectifs de P1) ; **la carte cible** ; pour au moins trois logiciels de la cible, où les faire tourner (chez nous, chez un hébergeur, en SaaS), et pourquoi. **Ce qu'il faut dans le SI pour qu'une demande réussisse** (ses conditions d'architecture), pour au moins deux demandes qui touchent aux données ou aux échanges, dont une que vous reportez. | Les mesures faites sur les pièces (par exemple sur P10) |
| 6. **Dans quel ordre jusqu'en 2030, et comment saurons-nous que nous avançons ?** | **La feuille de route 2027-2030** : chaque projet à sa place, intégration de Valdorée comprise, avec le critère qui l'y a mis, et des années 2028 à 2030 qui tiennent dans l'argent prévu (P6). Pour chaque projet de 2027, **un chiffre** qui dira s'il a tenu sa promesse. | |
| 7. **Qui décide, et qui répond ?** | Les **décisions qui ne coûtent rien**, chacune appuyée sur une pièce : un responsable à nommer, une règle à écrire, un comité à saisir. | |

**Cinq outils de l'urbaniste sont donc obligatoires**, dans le dossier : la carte de l'existant, la grille TIME, le tableau des demandes aux quatre critères, la carte cible et la feuille de route. Le reste se montre comme vous le voulez : un tableau, un schéma, une frise, une phrase.

**Ce qu'on ne vous demande pas** : décrire le cours, ou chaque logiciel ; la technique de chaque projet ; refaire tout le SI.

**Les conditions d'architecture, comment s'y prendre.** Pour chaque demande, demandez-vous ce dont elle a besoin dans le SI, et ce qui lui manque aujourd'hui : quelles données, venues d'où ; quels échanges ; ce qui doit exister avant elle. *Un exemple, sur TechnoFlow (CM4)* : pour voir dans le nouveau CRM le statut des commandes, il faut que l'expédition soit publiée à partir du logiciel qui la connaît (le SCM), qu'un canal garde les messages, et que les trois logiciels connaissent le même numéro de commande. Ce numéro n'existe qu'avec le nouveau CRM : le projet ne peut pas démarrer avant lui.

### La slide de décision : à quoi elle ressemble

C'est la slide de la question 1, **la plus importante du dossier** : le directeur général ne lira peut-être qu'elle. Voici à quoi elle peut ressembler, sur un exemple inventé (une école d'ingénieurs, sans rapport avec Ocrelia). Son titre dit la décision en une phrase ; ses quatre blocs répondent aux quatre choses qu'on y attend ; son pied cite ses sources. Écrivez la vôtre en dernier (étape 7).

![Exemple inventé d'une slide de décision. Titre : « Financer le nouveau logiciel de scolarité et la reprise des notes (640 k€), et reporter le portail des stages à 2029 ». Quatre blocs : ce que nous finançons en 2027 ; ce que nous reportons ; le risque qui reste ; ce que nous vous demandons de voter. En pied, les sources.](rendu/exemple-slide-decision.png)

**Quatre règles pour toutes les slides** :
1. **Une idée par slide**, dite dans le titre, sous forme de phrase. Une idée peut porter plusieurs éléments qui la servent : par exemple, les risques principaux et le RPO et le RTO qu'ils demandent. Sur le cas TechnoFlow du cours, on écrirait : « La seule copie de l'ERP est dans la même salle que lui », et pas « Les risques ».
2. **Chaque chiffre dit d'où il vient**, en pied de slide : la pièce, et la ligne, l'onglet ou la page (« P7, colonne logiciel, somme de la colonne ventes_perdues_estimees_eur »). Un chiffre que vous calculez cite la pièce de départ et l'onglet de votre classeur, ou le script, qui le calcule. Un fait réel (une loi, une date officielle) cite sa source extérieure et la date à laquelle vous l'avez consultée : on le juge tel qu'il est au jour de votre rendu. Un chiffre sans source ne compte pas. **Une hypothèse est permise**, si vous la dites et la justifiez (une date de mise en service, un découpage) ; **un fait inventé ne l'est pas** (un chiffre, un événement, une déclaration).
3. **Vous pouvez recadrer une demande**, ou en proposer une autre, à condition de la chiffrer à partir des pièces. Un chiffre donné dans un entretien est une source, citée comme telle. Ce qu'aucune pièce ne chiffre ne se finance pas : vous pouvez le recommander pour plus tard, en disant ce qu'il faudrait chiffrer. **L'enveloppe de 1,3 M€ ne paie que la construction** : un abonnement ou une maintenance va au budget de fonctionnement, même la première année.
4. **Le coût complet se compte sur quatre ans**, de 2027 à 2030 : la construction, puis le fonctionnement **au mois près**, à partir de la mise en service, moins ce que le projet permet d'éteindre. Une maintenance payée une fois est du fonctionnement, comptée l'année où elle est payée.
   *Exemple (inventé)* : un projet coûte 100 k€ à construire, puis 24 k€ par an ; il est mis en service le 1<sup>er</sup> octobre 2027 et permet d'éteindre un logiciel qui coûtait 12 k€ par an. En 2027 : 100 + 3 mois × (24 − 12) / 12 = 103 k€, dont 100 k€ sur l'enveloppe de 2027. De 2028 à 2030 : 3 × 12 = 36 k€. **Coût complet sur quatre ans : 139 k€.**

Les annexes suivent les mêmes règles ; elles peuvent en plus porter un grand tableau de référence.

**Des idées d'annexes**, à choisir selon votre dossier : elles prouvent, elles n'expliquent pas.

| L'annexe possible | Son but |
|---|---|
| La grille TIME détaillée | prouver la grille du dossier |
| Le calcul des indicateurs | prouver chaque chiffre du diagnostic |
| Les incidents par logiciel, par mois et par gravité | prouver le classement des risques |
| Le coût complet sur quatre ans, demande par demande | prouver le total de l'arbitrage |
| Le calendrier de 2027, semaine par semaine | prouver que les dates tiennent |
| Les mesures faites sur les pièces | prouver ce qu'il faut dans le SI pour une demande |
| Le journal des contradictions tranchées | montrer comment vous avez tranché |
| La liste des sources, avec leurs dates de consultation | obligatoire, en dernier |

### Le classeur de calcul

**Pourquoi un classeur.** Chaque chiffre que vous calculez doit pouvoir être refait (règle 2) : le classeur en est la preuve. Le correcteur et le jury y suivent un chiffre du dossier jusqu'à sa pièce. Il vous sert aussi : quand un choix change (une date, une demande retenue ou non), les totaux se recalculent, au lieu d'être refaits à la main.

**Ce qu'on y met.** Un onglet par calcul, avec ses formules (pas seulement les valeurs) et la pièce d'où viennent ses données. Par exemple : le portefeuille et la grille TIME, les incidents, les indicateurs, le coût complet sur quatre ans, l'arbitrage et son total, le calendrier de 2027, les mesures faites sur les pièces. Et le journal des contradictions. Sa mise en forme n'est pas notée.

### Les étapes conseillées pour arriver au bout

C'est la démarche d'une équipe d'urbanisme : d'abord comprendre, puis peser, puis recommander. Chaque étape a sa façon de savoir qu'elle est finie. **Arrêtez votre arbitrage au plus tard dix jours avant la date limite** : il restera la cible et la route, les titres, les slides et la relecture, et écrire un dossier qui se lit seul prend plus de temps qu'on ne croit.

| Étape | Ce que vous faites | Elle est finie quand… |
|---|---|---|
| **1. Lire et se raconter** (la séance de quatre heures) | Vous vous répartissez les pièces, chacun en lit une part à fond, puis la raconte aux autres, avec ce qu'elle contredit. Vous tenez le journal des contradictions. Vous esquissez la carte de l'existant. | chaque pièce a été racontée ; le journal a ses premières lignes ; la carte tient sur une feuille |
| **2. Faire l'état des lieux** | D'abord, les objectifs de P1 traduits en ce que le SI doit savoir faire : c'est ce qui donne sa valeur à chaque logiciel. Puis la carte au propre. Le portefeuille dans votre classeur : un inventaire se vérifie, en le croisant avec les autres pièces (la carte, les entretiens, les incidents, le budget). Pour chaque logiciel, sa valeur, son état, sa case TIME et une raison. Les incidents de P7, comptés par logiciel, par mois et par gravité. Trois indicateurs. | chaque logiciel a sa case et sa raison ; chaque chiffre a son onglet |
| **3. Trouver ce qui s'impose** | Les obligations : les lois, les règlements, les contrats ; pour un fait réel, la référence du texte officiel, et la date à laquelle vous l'avez consulté. Les risques, classés à partir des faits, incidents compris. Le RPO et le RTO des logiciels critiques. | chaque obligation a sa source ; chaque risque s'appuie sur un fait |
| **4. Peser les demandes** | Une ligne par demande, une colonne par critère. Chaque affirmation d'une fiche se vérifie dans une autre pièce : une dépendance, une date, une obligation. Les mesures sur les pièces, qui vérifient ce qu'affirme une fiche. Par exemple, sur P10 : combien de produits des deux enseignes se reconnaissent sans effort, combien non, et, sur un échantillon d'une cinquantaine de ces derniers, si l'on peut faire mieux. Le coût complet sur quatre ans. Vous pouvez recadrer une demande, ou en ajouter une. Et l'inverse : une rupture de votre carte qu'aucune demande ne corrige est un projet à proposer, ou un risque à assumer. | chaque case du tableau cite une pièce |
| **5. Arbitrer, puis vérifier** | Vous choisissez dans 1,3 M€. Puis vous vérifiez : le total ; le fonctionnement ajouté ; le calendrier de 2027 (ce qui doit être fini avant, les dates qu'on ne peut pas déplacer, l'intégration de Valdorée) ; les conditions d'architecture de vos demandes qui touchent aux données ou aux échanges (au moins deux, dont une reportée). | celui qui n'a pas fait le calcul refait, à partir des pièces, le total, le fonctionnement ajouté et le calendrier, et trouve la même chose |
| **6. Dessiner la cible et la route** | La carte cible, et où faire tourner ce qui change. La feuille de route 2027-2030, dans l'argent prévu pour 2028 à 2030. Un chiffre de réussite pour chaque projet de 2027. Les décisions qui ne coûtent rien : qui répond, quelles règles. | chaque projet a sa place, son année et son chiffre, et chaque année tient dans son budget |
| **7. Écrire les titres, puis les slides** | D'abord les **titres de toutes vos slides**, rien d'autre : lus à la suite, ils doivent raconter votre recommandation. Puis le contenu de chaque slide, ses sources, les annexes et la notice du dépôt. **La décision demandée s'écrit en dernier.** | quelqu'un qui ne lit que vos titres sait ce que vous recommandez, et pourquoi |
| **8. Relire comme le comité** | Lisez seulement la slide de décision : sait-on quoi voter ? Suivez chaque chiffre jusqu'à sa pièce ou son onglet. Puis chacun présente aux autres une partie qu'il n'a pas faite : c'est la répétition du jury. | la liste « Avant de rendre » est cochée |

### Avant de rendre

- ☐ Le dossier : une quinzaine de slides, couverture comprise, en PDF. Les annexes : 6 au plus, numérotées, la liste des sources en dernier.
- ☐ La notice du dépôt dit ce que contient chaque fichier.
- ☐ Tout est dans le dossier Drive du groupe, avec des noms de fichiers clairs.
- ☐ La décision demandée est la première slide après la couverture, et elle se suffit.
- ☐ Les sept questions du comité ont leur réponse dans le dossier.
- ☐ Les cinq outils sont dans le dossier : la carte de l'existant, la grille TIME, le tableau des demandes aux quatre critères, la carte cible, la feuille de route.
- ☐ Les conditions d'architecture portent sur au moins deux demandes, dont une reportée.
- ☐ La feuille de route tient dans l'argent prévu pour 2028 à 2030.
- ☐ Chaque fait réel cite sa source officielle et sa date de consultation.
- ☐ La construction de 2027 fait au plus 1,3 M€, et le fonctionnement ajouté est chiffré à part.
- ☐ Chaque titre est une phrase, et chaque slide porte une seule idée.
- ☐ Chaque chiffre dit d'où il vient.
- ☐ Le classeur est joint, avec le journal des contradictions, et chaque chiffre calculé y a son onglet.

---

## Les quatre heures en séance

**La séance, c'est l'étape 1.** Vous avez tout le dossier dès la première minute, et l'enseignant passe dans chaque groupe. Lire toutes les pièces prend environ quatre heures par personne : ne lisez donc pas tout chacun, répartissez-vous les pièces et racontez-les-vous.

**À la fin de la séance, visez** : chaque pièce lue par l'un de vous et racontée aux autres ; le journal des contradictions commencé ; la carte de l'existant esquissée. Les étapes 2 à 8 se font ensuite, hors séance.

**Avant le jury, chacun lit tout le dossier** : au jury, chacun répond sur tout.

---

## La notation (sur 20)

**Ce qu'on regarde** : vos réponses aux sept questions du comité, chacune sur ce que [le tableau du rendu](#ce-que-le-comité-doit-trouver-dans-votre-dossier-à-coup-sûr) demande « à coup sûr ». Les sept parties de la note les suivent :
1. **la décision demandée et le fil**, avec le journal des contradictions et des titres qui, lus à la suite, racontent votre recommandation ;
2. **le diagnostic** ;
3. **les obligations et les risques** ;
4. **l'arbitrage**, la partie qui pèse le plus ;
5. **la cible et les conditions d'architecture** ;
6. **la feuille de route et le suivi** ;
7. **la gouvernance**.

**La mise en forme n'est pas notée** : ni les couleurs, ni la mise en page. On note le fond, et la justification de chaque réponse.

**Pour chaque décision, on regarde quatre choses** : le choix ; le critère du cours qui le justifie ; la preuve tirée des pièces ; la cohérence avec le reste du dossier. Deux groupes peuvent choisir différemment et avoir tous deux une bonne note.

**Une erreur de fond** est une décision que les pièces ou la loi contredisent. **Elle plafonne les points de ce qu'elle touche**, quelle que soit la qualité de la forme : une belle slide ne rattrape pas une décision fausse.

**Ce qui fait perdre des points** : un chiffre sans source ; un fait du cas qu'aucune pièce ne donne (un fait réel, sourcé et daté, est bienvenu) ; une slide qui défend deux conclusions ; une slide qu'on ne comprend qu'avec une annexe ; un dossier nettement plus long qu'une quinzaine de slides ; plus de 6 annexes (on ne lit que les 6 premières).

---

## Les questions

Une question sur le sujet ? Posez-la à l'enseignant. La réponse, si elle sert à tous, est ajoutée dans [la page des questions](QUESTIONS.md), la même pour tous les groupes.
