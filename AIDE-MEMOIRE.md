# Projet Ocrelia · L'aide-mémoire

*Les notions du cours dont le projet a besoin, en une page par partie. Tout ici vient du cours (le CM est indiqué). **Le CM5 se fait pendant le projet** : ses notions (les parties 1 à 5) sont résumées ici dès maintenant, pour que vous puissiez démarrer. Pour le détail, reprenez les slides.*

## 0. La carte du SI (CM2, CM3)

- **La carte** montre les logiciels (des boîtes) et les flux entre eux (des flèches). Chaque flèche dit **ce qui passe** (les prix, les commandes, le stock…) et **comment** : un fichier la nuit, un appel d'API, un message EDI, une ressaisie à la main.
- **Le tableau des flux** l'accompagne : pour chaque flux, d'où il part, où il arrive, ce qui passe, comment, et à quel rythme.
- On range les logiciels **par zones**, celles du plan d'urbanisme (le POS, plan d'occupation des sols, CM2), et on montre **où ils tournent** quand cela compte.
- **Le point dur** est l'endroit de la carte où un seul problème en arrête beaucoup d'autres : on le montre sur la carte.

## 0 bis. Les cinq ruptures du SI, et ce qui les répare (CM1, CM2, CM4)

Une rupture, c'est un endroit où l'information ne passe pas, ou passe mal, d'un logiciel à l'autre. Une carte dont chaque flux est typé (le § 0) les fait voir.

| La rupture (CM1) | Ce que c'est | Ce qui la répare (les bonnes pratiques du CM2, les réparations du CM4) |
|---|---|---|
| **Des applications** | une mise à jour faite dans un logiciel n'est pas répercutée dans les autres : l'information n'arrive jamais | celui qui sait prévient les autres (un appel, un message sur un canal) ; un seul maître pour chaque information (bonne pratique 3) |
| **Des identifications** | une même chose a plusieurs identifiants | un seul identifiant, partagé par tous, qui ne dit rien et ne change jamais (bonne pratique 4). Porter deux identifiants n'est qu'une transition |
| **De la chaîne informatique** | un humain recopie d'un logiciel à l'autre : il sert de câble | supprimer la recopie par un échange entre logiciels. Un robot qui recopie à sa place dépanne, il ne répare pas |
| **Temporelle** | l'information arrive, mais trop tard : des heures, voire des jours | un message à chaque événement, sur un canal qui garde les messages ; on accepte un court décalage (la cohérence à terme). Envoyer le même fichier plus souvent réduit le retard, il ne le supprime pas |
| **Géographique** | les données sont dispersées entre des sites ou des pays, chacun avec son propre SI | une seule référence pour tout le groupe, où le site ou le pays est un champ ; un seul maître (bonne pratique 3) |

- **Les ruptures se combinent** : un même échange peut en réparer deux (un message qui supprime une recopie répare aussi le retard).
- **Une rupture n'est pas un critère d'arbitrage** : elle montre ce qu'une demande corrige, ou ce qu'aucune demande ne corrige.

## 1. Qu'avons-nous ? Le patrimoine (CM5, partie I)

- **Le portefeuille d'applications** (en anglais *APM*) : pour chaque logiciel, ce qu'il apporte, en quel état il est, ce qu'il coûte, et qui en répond.
- **La grille TIME** pose deux questions, les mêmes pour chaque logiciel :
  - **la valeur** : ce qu'il fait sert-il ce que l'entreprise veut devenir ? Ce n'est pas « est-il utile ? » : la paie est indispensable, mais elle ne fait pas gagner un client.
  - **l'état** : le logiciel tient-il la route ? Est-il maintenu, fiable, capable de suivre ce qu'on lui demandera ?

| | État mauvais | État bon |
|---|---|---|
| **Valeur haute** | **Migrer** (*Migrate*) : on le remplace, ou on le refait | **Investir** (*Invest*) : on le développe |
| **Valeur faible** | **Éliminer** (*Eliminate*) : on l'éteint | **Tolérer** (*Tolerate*) : on le garde, sans y dépenser |

- **La dette technique** : ce que coûte, à chaque changement suivant, un raccourci qu'on n'a jamais repris. Elle fait partie de l'état.

## 2. Où le faire tourner ? Le cloud (CM5, partie II)

- **IaaS** : on loue des machines. **PaaS** : on loue une plateforme pour y faire tourner son code. **SaaS** : on loue le logiciel tout fait.
- **Avant de signer, trois questions** :
  - **l'argent** : on compare des **coûts complets**, sur toute la vie du logiciel ; ce qu'on payait une fois se paie chaque année ;
  - **la sortie** : la réversibilité s'écrit avant d'entrer (récupérer ses données, sous quel format, en combien de temps) ;
  - **la loi** : où sont les données, et quelle loi peut les atteindre (le Cloud Act pour un fournisseur américain).
- **Une copie au même endroit n'est pas une copie** : l'incendie d'OVHcloud (mars 2021).

## 3. Qu'est-ce qui peut casser ? Les risques et la loi (CM5, partie III)

- **Un risque**, c'est un événement redouté, mesuré deux fois : sa **gravité** (ce qu'il arrêterait) et sa **vraisemblance** (la chance qu'il arrive).
- **Le plan de reprise (PRA)** se règle avec deux chiffres :
  - le **RPO**, ce qu'on accepte de perdre : tout ce qui a été saisi depuis la dernière copie ;
  - le **RTO**, le temps qu'on accepte d'attendre avant que le logiciel redémarre.
- Ces chiffres se fixent avec ceux qui ont besoin du logiciel, pas par la DSI seule.
- **Le plan de continuité (PCA)** fait tourner l'activité pendant la panne (par exemple, sur papier).
- **Un fournisseur aussi peut tomber** : la panne CrowdStrike (juillet 2024). On prévoit de repartir sans lui.
- **La loi** :
  - **un règlement européen** s'applique tel quel, dans tous les pays, à la date prévue (le RGPD) ;
  - **une directive européenne** doit d'abord être transposée dans la loi de chaque pays (NIS2) ;
  - **un contrat** aussi impose des obligations ; ce n'est pas une loi, mais on ne le discute pas non plus.

## 4. Qui décide, avec quel argent ? (CM5, partie IV)

- **Gouverner et gérer** (ISO/IEC 38500) :
  - **la direction gouverne** : elle évalue les demandes, dirige (fixe les priorités et les règles), surveille les résultats ;
  - **la DSI gère** : elle planifie, construit, fait tourner.
- **Trois comités** :

| Le comité | Sa question |
|---|---|
| Le comité stratégique | Quels projets, avec quel argent ? |
| Le comité d'architecture | Selon quelles règles construit-on ? Il délivre le **permis de construire** : il vérifie qu'un projet suit les règles du plan d'urbanisme, ou il accorde une dérogation écrite, avec une date de retour. |
| Le comité des changements | Peut-on mettre ceci en service, et quand ? |

- **L'IA fantôme** : un usage de l'IA qui n'est passé par aucun comité. Le risque : des données de l'entreprise et de ses clients partent chez un tiers.
- **Le budget** :
  - le **run** fait tourner l'existant ;
  - le **build** construit le neuf ;
  - le build d'aujourd'hui est le run de demain ;
  - on juge un projet sur son **coût complet** (le TCO) : le construire, le faire tourner chaque année, puis en sortir.
- **Les quatre critères, dans l'ordre**, qui est un ordre de priorité : une obligation passe avant un risque, un risque avant une dépendance, une dépendance avant la valeur :
  1. **l'obligation** : une loi, un contrat, une date qu'on ne peut pas déplacer. Une obligation impose **le projet** à l'entreprise : vérifiez à qui le texte s'applique, et depuis quand. Une règle qui dit seulement **comment** faire un projet (protéger des données, par exemple) n'oblige pas à le faire ;
  2. **le risque** : sans ce projet, qu'est-ce qui peut arrêter l'entreprise ?
  3. **les dépendances** : quel projet doit venir avant un autre ?
  4. **la valeur, au coût complet** : que rapporte-t-il à la stratégie, pour combien en tout ?

  Le projet le plus stratégique n'est pas toujours le premier.

## 5. Dans quel ordre ? La trajectoire (CM5, partie V)

- **La trajectoire** va de l'existant à la cible par des **états stables** : entre deux étapes, l'entreprise tourne.
- **Le schéma directeur** écrit la trajectoire pour 3 à 5 ans. Ses six rubriques :
  1. les objectifs ;
  2. l'existant ;
  3. la cible ;
  4. les risques et les obligations ;
  5. la gouvernance et le budget ;
  6. la trajectoire et son suivi.
- **Le figuier étrangleur** (Martin Fowler, 2004) : on remplace un logiciel peu à peu, derrière un aiguillage qui envoie chaque demande vers l'ancien ou vers le nouveau. L'ancien tourne jusqu'au bout : on ne coupe jamais tout d'un coup.
- **La feuille de route** : chaque projet à sa place, et le critère qui l'y a mis.
- **Surveiller**, avec trois chiffres :
  - **le jalon** : est-on à l'heure ?
  - **le budget** : combien a-t-on dépensé ?
  - **le bénéfice** : ce qu'on avait promis arrive-t-il ?

  Seul le bénéfice dit si le projet sert.

## 6. Relier les logiciels (CM4)

- **Cinq façons de relier deux logiciels** :
  - recopier ;
  - un fichier ;
  - lire la base de l'autre ;
  - un appel ;
  - un message.

  Recopier et lire la base de l'autre sont à éviter.
- **Un appel** attend la réponse : il lui faut un **délai d'attente maximal**, et un message clair quand l'autre ne répond pas.
- **La passerelle d'API** est la porte d'entrée, unique et gardée, devant un logiciel.
- **Un message** peut avoir plusieurs abonnés :
  - **l'ordre** compte (la date du fait, pas celle de l'envoi) ;
  - **la cohérence à terme** : les copies finissent par dire la même chose, mais pas au même instant.
- **Au-delà de quelques logiciels**, on passe par **un point central**, avec **un format pivot** : chaque logiciel traduit vers un modèle commun une fois, au lieu de traduire vers chacun des autres. Sans point central, n logiciels donnent n × (n − 1) / 2 liaisons.
- **La saga** : quand une étape échoue, on annule les précédentes, une par une (réserver → rendre ; encaisser → rembourser), et on prévient.
- **L'EDI** : des messages normalisés entre entreprises (ORDERS, la commande ; DESADV, l'avis d'expédition).
- **La facture électronique** : par une plateforme agréée, qui la transmet au client et en informe l'État.

## 7. Le maître des données (CM4)

- **Trois sortes de données** :
  - **les données maîtres**, qui durent et que presque tous les logiciels utilisent : le client, le produit, le fournisseur ;
  - **les données de transaction**, qui naissent, circulent et se closent : la commande, la facture ;
  - **les listes de référence** : les pays, les devises, les unités.
- **Chaque donnée a un seul maître**, par étape et par attribut, et **un propriétaire nommé dans le métier**.
- **Quatre façons de tenir un référentiel**, de la plus légère à la plus lourde :
  - **relier** (un numéro commun, sans toucher aux fiches) ;
  - **consolider** (une copie propre, pour consulter) ;
  - **synchroniser** (on saisit encore des deux côtés, le référentiel aligne) ;
  - **centraliser** (seul le référentiel crée).
- **La fiche d'or** : ce n'est pas la meilleure fiche, c'est la meilleure valeur de chaque champ, par une règle écrite. Un doublon douteux est vérifié par une personne.
- **Le catalogue de données** : pour chaque donnée partagée, son sens, son propriétaire, d'où elle vient.
- **Un champ sensible**, celui dont une erreur coûte cher : le maître dit où on le modifie ; on écrit en plus **qui peut le modifier, sur quelle preuve, et qui valide**.
- **Le RGPD** :
  - ne garder que ce qui sert (la minimisation) ;
  - corriger partout (la rectification) ;
  - savoir où sont les copies.
