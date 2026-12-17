# Projet Ocrelia : tout comprendre, de A à Z

*Guide interne pour Felipe, Alex et Enzo. Il n'est pas à rendre. État au 7 décembre 2026.*

Ce guide se lit dans l'ordre. Il part de zéro : d'abord **ce qu'on nous demande**, puis **l'histoire de l'entreprise**, puis **comment marche son informatique aujourd'hui**, puis **chaque problème expliqué**, puis **la méthode du cours**, puis **notre raisonnement pas à pas**, et enfin **ce qu'on a produit et comment le présenter**. Chaque fois qu'un chiffre apparaît, on dit d'où il vient et comment il a été calculé. À la fin, tu dois être capable de refaire le raisonnement seul, au tableau, sans regarder les slides.

---

## Sommaire

- **Partie 1 · Le projet lui-même**
    - 1. Qu'est-ce qu'on nous demande, au fond ?
    - 2. Les quatre fichiers à rendre et les règles du jeu
    - 3. Comment on est noté
- **Partie 2 · L'histoire d'Ocrelia**
    - 4. L'entreprise, le rachat et le plan 2030
    - 5. Les personnages, ce que chacun veut, et leurs désaccords
- **Partie 3 · Comment marche l'informatique aujourd'hui**
    - 6. Une journée dans le SI d'Ocrelia, racontée par les flux
    - 7. Le SI de Valdorée, et pourquoi il pose problème
- **Partie 4 · Les problèmes, un par un**
    - 8. La salle d'Aix : le point dur
    - 9. L'entrepôt qui sature en décembre
    - 10. Comet, le stock à 4 heures et les retraits annulés
    - 11. Les codes produits et les fiches produits
    - 12. Les caisses de Valdorée
    - 13. La facture électronique
    - 14. La fidélité de Valdorée et le RGPD
    - 15. La fraude à l'IBAN
    - 16. L'IA fantôme, les logiciels orphelins et le portefeuille incomplet
- **Partie 5 · La méthode du cours**
    - 17. Les cinq outils obligatoires, expliqués
    - 18. Les quatre critères d'arbitrage
    - 19. Les obligations : comment savoir si une loi s'applique vraiment
    - 20. Les risques, le RPO et le RTO
- **Partie 6 · Notre raisonnement, pas à pas**
    - 21. L'arbitrage, demande par demande
    - 22. Le coût complet, calculé à la main
    - 23. Le calendrier de 2027 et la bascule en quatre lots
    - 24. Les conditions d'architecture
    - 25. La cible 2030 et l'hébergement
    - 26. La feuille de route et les chiffres de réussite
    - 27. La gouvernance
- **Partie 7 · Ce qu'on a produit**
    - 28. Le dossier, slide par slide, avec ce qu'il faut dire à l'oral
    - 29. Les annexes
    - 30. Le classeur, onglet par onglet
    - 31. Le script de rapprochement des produits
    - 32. Le journal des contradictions
- **Partie 8 · Avant le jury**
    - 33. Nos hypothèses et nos points faibles
    - 34. Les questions probables du jury et comment y répondre
    - 35. Ce qu'il reste à faire
    - 36. Glossaire
    - 37. L'antisèche des chiffres

---

# Partie 1 · Le projet lui-même

## 1. Qu'est-ce qu'on nous demande, au fond ?

Ce projet est un **exercice d'urbanisme du système d'information**. Le « système d'information » (SI), c'est l'ensemble des logiciels, des données, des serveurs et des échanges entre eux qui font tourner une entreprise : les caisses, le site web, la comptabilité, l'entrepôt, la paie, etc. « L'urbanisme », c'est l'idée qu'on gère ce SI comme une ville : on ne construit pas un bâtiment n'importe où, on regarde ce qui existe, ce qui tombe en ruine, ce qui gêne la circulation, et on planifie les travaux dans un ordre logique, avec un budget limité.

On joue le rôle de **l'équipe d'urbanisme d'Ocrelia**. Le directeur général nous a écrit une lettre (pièce P1) : huit services lui ont demandé de l'argent pour des projets informatiques en 2027, pour un total de **2 070 k€** (2,07 millions d'euros), mais il n'a que **1 300 k€**. Il ne peut donc pas tout faire. Il nous demande de préparer **la décision** que le comité de direction prendra le **15 décembre 2026** : quels projets on finance, lesquels on reporte, dans quel ordre on fait les choses jusqu'en 2030, et qui est responsable de quoi.

Le cœur de l'exercice est donc **un arbitrage** : choisir, avec des critères, et pouvoir défendre chaque choix avec des preuves tirées des documents. Ce n'est pas un exercice où l'on donne son avis : chaque décision doit reposer sur un fait (un incident chiffré, une loi, une date de fin de contrat, une mesure faite sur des données). C'est pour ça que le sujet insiste : « les entretiens disent ce que les gens pensent ; les données se calculent ». Quelqu'un qui affirme « nos fiches sont prêtes » n'est pas une preuve ; une mesure qui montre que 38 % des fiches sont refusées, si.

Il y a en plus **une difficulté cachée** : Ocrelia vient de racheter une autre enseigne, Valdorée, qui a ses propres logiciels. L'intégration de Valdorée est déjà décidée et payée à part, mais elle conditionne tout le reste : on ne peut pas planifier 2027 sans tenir compte du fait que huit magasins doivent changer de logiciels cette année-là. Et le DG a fixé une date pour ça (tous les magasins le même jour, le 1er septembre 2027) qui, on le découvre en croisant les pièces, est **impossible**. Le sujet est construit pour qu'on le découvre et qu'on propose autre chose.

## 2. Les quatre fichiers à rendre et les règles du jeu

On doit déposer quatre fichiers dans le Drive du groupe :

1. **Le dossier** : une quinzaine de slides en PDF, couverture comprise. C'est ce que lirait le comité de direction. Il contient notre recommandation et les preuves principales. La deuxième slide (juste après la couverture) doit être **la décision** : ce qu'on finance et pour combien, ce qu'on reporte et jusqu'à quand, le risque qui reste, ce qu'on demande au comité de voter.
2. **Les annexes** : au maximum six (A1 à A6), en PDF. Elles contiennent les preuves détaillées (tableaux complets, calculs, calendrier fin). **La dernière doit être la liste des sources.**
3. **Le classeur** : un fichier Excel (ou Google Sheets partagé en mode Éditeur) avec **un onglet par calcul et de vraies formules**, pour que l'enseignant puisse vérifier nos chiffres. Il doit contenir **le journal des contradictions** (on y revient en partie 32).
4. **La notice** : une page qui dit ce que contient chaque fichier.

Les noms sont imposés : « Ocrelia – Nom1 – Nom2 – Nom3 – dossier », puis « – annexes », etc.

Le sujet impose aussi **quatre règles** pour toutes les slides. On perd des points si on ne les respecte pas :

- **Règle 1 : une idée par slide, et le titre est une phrase qui dit cette idée.** Pas « Les risques », mais « Cinq risques sont critiques, dont la salle d'Aix ». Si on lit tous les titres à la suite, on doit comprendre toute la recommandation. C'est ce qu'on a fait (voir partie 28).
- **Règle 2 : chaque chiffre dit d'où il vient**, en bas de la slide (la pièce, ou l'onglet du classeur). Un fait réel (par exemple une loi) doit citer une source officielle et la date à laquelle on l'a consultée. On a le droit de faire une hypothèse si on la dit et qu'on la justifie, mais **on n'a jamais le droit d'inventer un fait**.
- **Règle 3 : on peut recadrer une demande ou en proposer une nouvelle**, à condition de la chiffrer à partir des pièces. Et attention : **l'enveloppe de 1,3 M€ ne paie que la construction** (le « build »). Un abonnement ou une maintenance annuelle ne se paie pas sur l'enveloppe, même la première année : ça va dans le budget de fonctionnement (le « run »).
- **Règle 4 : le coût complet se calcule sur 4 ans, de 2027 à 2030.** On additionne la construction, puis le fonctionnement **au mois près** à partir de la mise en service, et on retire ce que le projet permet d'arrêter de payer. On détaille ce calcul en partie 22.

Le fichier QUESTIONS.md du sujet donne des précisions que l'enseignant a ajoutées après des questions d'étudiants. Les plus importantes pour nous :

- **Les ventes perdues (P7) ne sont pas des pertes de bénéfice.** Si un incident a fait perdre 100 k€ de ventes, ça ne veut pas dire que l'entreprise a perdu 100 k€ d'argent (elle aurait aussi dû payer la marchandise). On n'a donc pas le droit de dire « ce projet coûte 200 k€ mais évite 400 k€ de pertes, donc il est rentable ». Les ventes perdues servent uniquement **à comparer un risque à un autre** (la saturation de l'entrepôt fait perdre plus de ventes que les pannes du site web, par exemple). Pareil pour les « 6 M€ de ventes » promis par Maisonia : ce sont des ventes espérées, pas un gain.
- **Une maintenance payée en une fois** compte comme du fonctionnement l'année où on la paie.
- **Un projet mis en service en plusieurs étapes** : on compte le fonctionnement à partir du **milieu** de la période de mise en service.
- **Un abonnement SaaS payé pendant la construction** compte comme fonctionnement dès le premier mois payé.
- **Les magasins Valdorée ne sont pas livrés par l'entrepôt de Salon** : leurs fournisseurs les livrent directement. Conséquence importante : la saturation de l'entrepôt ne touche pas Valdorée.
- **Dans P10, la colonne « fournisseur » de Valdorée est en fait la marque.**
- **On peut proposer un projet qui n'est pas dans les huit demandes**, s'il est chiffré à partir des pièces. Il se paie alors sur l'enveloppe. C'est ce qu'on a fait avec le nouveau logiciel d'entrepôt (WMS 8).

## 3. Comment on est noté

La note est sur 20, répartie sur **sept parties qui suivent les sept questions du comité** (voir ci-dessous). **L'arbitrage (question 4) est la partie qui pèse le plus.**

Pour chaque décision, le correcteur regarde quatre choses : **le choix** lui-même, **le critère du cours** qui le justifie, **la preuve** tirée des pièces, et **la cohérence** avec le reste du dossier. Par exemple, si on dit qu'un projet est prioritaire à cause d'un risque, ce risque doit apparaître dans la matrice des risques ; si on reporte un projet, il doit réapparaître dans la feuille de route.

Une **erreur de fond**, c'est-à-dire une décision que les pièces ou la loi contredisent, **plafonne** les points de la partie concernée. Exemple typique : financer D5 « parce que NIS2 l'impose », alors que NIS2 ne s'applique pas à Ocrelia. On perd aussi des points pour un chiffre sans source, un fait inventé, une slide qui défend deux idées, une slide incompréhensible sans l'annexe, un dossier beaucoup plus long que quinze slides, ou plus de six annexes. La mise en forme, elle, n'est pas notée.

Les **sept questions du comité** forment le plan obligatoire de notre réflexion :

1. **Que devons-nous décider le 15 décembre ?** → la slide de décision.
2. **Qu'avons-nous, et que vaut-il ?** → la carte de l'existant (avec Valdorée, les flux et le point dur), les ruptures, la grille TIME de tous les logiciels, au moins trois indicateurs.
3. **Qu'est-ce qui nous oblige, et qu'est-ce qui peut nous arrêter ?** → les obligations (et celles qu'on nous oppose à tort), les risques classés, le RPO et le RTO des logiciels critiques.
4. **Que finance-t-on en 2027, et pourquoi ?** → le tableau des demandes aux quatre critères, l'arbitrage, des dates qui tiennent.
5. **Vers quel SI allons-nous ?** → la carte cible, l'hébergement d'au moins trois logiciels, les conditions d'architecture d'au moins deux demandes (dont une reportée).
6. **Dans quel ordre jusqu'en 2030 ?** → la feuille de route, et un chiffre de réussite par projet de 2027.
7. **Qui décide, et qui répond ?** → des décisions qui ne coûtent rien (un responsable, une règle, un comité).

Les **cinq outils obligatoires** (carte de l'existant, grille TIME, tableau aux quatre critères, carte cible, feuille de route) doivent être **dans le dossier** : s'ils ne sont qu'en annexe, ils ne comptent qu'à moitié. Les nôtres sont tous dans le dossier.

---

# Partie 2 · L'histoire d'Ocrelia

## 4. L'entreprise, le rachat et le plan 2030

**Ocrelia** est une enseigne de bricolage et de jardin du sud-est de la France : **25 magasins** entre Nîmes et Toulon, **un entrepôt à Salon-de-Provence** qui approvisionne les magasins et prépare les commandes du site web, et **un site de vente en ligne**. Le siège et la salle des serveurs sont à **Aix-en-Provence**. Chiffre d'affaires 2025 : **290 M€**.

Le **2 mars 2026**, Ocrelia a racheté **les Jardins Valdorée** : **8 magasins** dans le Vaucluse et la Drôme (Carpentras, Cavaillon, Orange, Apt, Pertuis, Montélimar, Nyons…), **sans entrepôt** (les fournisseurs livrent directement les magasins), pour **64 M€** de chiffre d'affaires. Depuis le 1er juillet 2026, c'est juridiquement une seule société. L'ensemble fait **33 magasins, 1 450 salariés et 354 M€** de chiffre d'affaires.

Ce chiffre de 1 450 salariés a une conséquence juridique majeure : Ocrelia est une **ETI** (entreprise de taille intermédiaire, entre 250 et 4 999 salariés selon le décret 2008-1354). On verra en partie 13 que ça change la date à laquelle la facture électronique devient obligatoire.

Le DG a fixé un plan, **« Ocrelia 2030 »**, avec quatre objectifs. Ils sont essentiels, parce que c'est par rapport à eux qu'on juge la « valeur » d'un logiciel dans la grille TIME :

1. **Intégrer Valdorée en 18 mois** : les mêmes logiciels, les mêmes prix et une seule carte de fidélité dans les 33 magasins. Comme le rachat date de mars 2026, 18 mois mènent à **septembre 2027**.
2. **Passer de 11 % à 20 % de ventes en ligne.** C'est pour ça que la place de marché Maisonia (D1) tient à cœur au DG.
3. **Faire passer les ventes aux artisans de 14 % à 20 % du chiffre d'affaires.** Les artisans (plombiers, électriciens…) achètent avec un compte pro, géré par le logiciel Artidoc.
4. **Atteindre 40 magasins en 2030**, donc en ouvrir sept de plus.

L'intégration de Valdorée a déjà un budget : **450 k€**, payés à part (hors des 1,3 M€). Elle consiste à faire passer les huit magasins de l'ERP de Valdorée (Kestria) à celui d'Ocrelia (Norvane), et le DG a décidé que **les huit magasins basculeraient ensemble le 1er septembre 2027**. On n'a pas à arbitrer ce projet, mais on doit en tenir compte. Or on découvre que les 450 k€ **ne couvrent ni la correspondance des codes produits, ni le remplacement des caisses** (P6 et entretien de Claire Dumas), alors que sans ces deux choses, la bascule est impossible. C'est le nœud du sujet.

**Le budget** (P6) : le fonctionnement de la DSI coûte **4 900 k€ par an** en 2026. C'est le « run » : 1 550 k€ de personnel pour 19 personnes, 1 610 k€ de licences, 490 k€ de prestataires, 860 k€ d'infrastructure et 390 k€ de télécoms. L'enveloppe de construction est de **1 300 k€ en 2027**, puis **environ 1 400 k€ par an à partir de 2028**.

## 5. Les personnages, ce que chacun veut, et leurs désaccords

Le sujet est écrit comme une petite pièce de théâtre : chaque personnage défend son projet, souvent en exagérant. Il faut savoir qui dit quoi, parce que le jury peut demander « qu'est-ce que vous répondez à X ? ».

- **Bernard Castel, directeur général.** Il a écrit la lettre de mission (P1) et veut une décision « défendable devant le conseil d'administration ». Il tient à Maisonia et veut que les huit magasins Valdorée basculent le même jour. **Notre position** : on garde sa date du 1er septembre pour le premier lot, mais on lui montre que tout faire le même jour est impossible, et on reporte Maisonia d'un an, preuves à l'appui.
- **Karim Benali, DSI** (directeur des systèmes d'information). Il a dessiné la carte au tableau (P3). Il demande le second site (D5) et affirme « NIS2, c'est la loi, on n'a plus le choix ». C'est lui qui révèle la coupure de courant du 16 décembre 2025, que les bandes de sauvegarde sont dans le coffre de l'accueil du même bâtiment et que Comet n'a qu'un seul développeur. C'est aussi lui qui a obtenu le devis Opaline pour les caisses Valdorée (230 k€, deux magasins à la fois). **Notre position** : il a raison sur le fond (le second site est nécessaire), mais tort sur la raison (ce n'est pas la loi qui l'impose, c'est le risque).
- **Sophie Marchetti, DAF** (directrice administrative et financière). Elle porte la facture électronique (D4) et croyait avoir jusqu'en 2027. Elle signale 6 200 factures par mois envoyées en PDF aux artisans, et que les IBAN des fournisseurs sont modifiés « sur demande écrite ». Elle se plaint que chaque projet ajoute du fonctionnement. **Notre position** : elle est en retard d'un an sur la loi, ce qui fait de D4 la priorité absolue ; on lui répond sur le fonctionnement par un chiffre (+3,9 % seulement).
- **Jean-Marc Roux, directeur des magasins.** Il demande Talvo 5 pour les caisses Valdorée (D3), « pour ne pas changer les habitudes des équipes », et l'application mobile des vendeurs (D7). Il dit « si les caisses tombent, on ferme » et que la pointe des magasins est en avril-mai (le jardin). Il signale qu'un logiciel de planning (Horalys) est payé avec la carte bancaire d'un directeur parti, et que des vendeurs utilisent une IA gratuite avec des données de clients. **Notre position** : on lui préfère Opaline, moins chère et déjà dans les 25 autres magasins.
- **Laura Vidal, directrice e-commerce.** Elle porte Maisonia (D1) : « 6 M€ de ventes », « nos fiches sont prêtes ». Elle reconnaît que 2,5 % des commandes à retirer en magasin sont annulées et que Comet est tombé 5 heures le jour du Black Friday (140 k€). **Notre position** : ses propres chiffres et ceux de Maisonia montrent que ses fiches ne sont pas prêtes ; on reporte D1.
- **Samir Haddad, responsable de l'entrepôt.** Il explique que le WMS (logiciel d'entrepôt) sature au-delà de 9 000 lignes par jour alors qu'il en faut 12 000 en décembre, et que les intérimaires ne suffisent pas. Il a une offre pour la version 8 en SaaS. Il dit « sur Maisonia, en décembre, je ne tiens pas ». **Notre position** : il a raison, et personne n'avait fait de demande pour lui. On ajoute le WMS 8 nous-mêmes.
- **Claire Dumas, ex-DSI de Valdorée, responsable de l'intégration.** C'est la pièce maîtresse (entretien 6). Elle révèle :
    - que Kestria tourne sur un serveur dans la réserve de Carpentras, avec une copie sur un disque USB ;
    - que Talvo 3 n'a pas de mode hors ligne et ne parle qu'à Kestria ;
    - que 9 000 produits ont deux codes et que 15 % n'ont pas d'EAN ;
    - que « sans correspondance des codes, pas de bascule » ;
    - que le DPO a rendu un avis sur les contacts de fidélité ;
    - que les 450 k€ ne couvrent ni les codes ni les caisses.
- **Thierry Fabre, directeur de l'offre** : il porte le référentiel produits (D2, le PIM).
- **Olivier Garnier, directeur marketing** : il porte l'assistant d'IA (D6) et la fusion des fichiers de fidélité (D8), en écrivant « données personnelles : sans objet », ce qui est faux.
- Et des rôles secondaires : **Nathalie Ferrand** (DRH, responsable de la paie Mirelis), **Émilie Garcia** (comptabilité fournisseurs, c'est elle qui change les IBAN), **Julien Pons** (le seul développeur de Comet), **Inès Morel** (la stagiaire qui a rédigé les entretiens).

**Les grands désaccords** à avoir en tête :

- Le DG veut basculer les huit magasins le même jour ; l'éditeur des caisses ne peut en équiper que deux à la fois.
- Laura dit que les fiches sont prêtes ; Maisonia en refuse 38 %.
- Karim dit que NIS2 l'oblige ; NIS2 n'est pas en vigueur en France et ne vise pas le commerce de détail non alimentaire.
- Sophie croyait avoir jusqu'en 2027 ; pour une ETI, c'était le 1er septembre 2026.
- Jean-Marc veut Talvo 5 ; il est plus cher, et personne n'a chiffré son raccordement à l'ERP.
- Olivier dit que la fusion des fichiers ne touche pas aux données personnelles ; le DPO dit le contraire.

---

# Partie 3 · Comment marche l'informatique aujourd'hui

## 6. Une journée dans le SI d'Ocrelia, racontée par les flux

Pour comprendre la carte, le plus simple est de suivre ce qui se passe concrètement. Chaque « flux » est un échange d'information entre deux logiciels, et sa nature compte :

- un **fichier envoyé la nuit** : l'information a jusqu'à 24 heures de retard ;
- un **fichier toutes les 4 heures** ;
- un **appel d'API** : l'information passe immédiatement ;
- un **échange EDI** : un format standard avec les fournisseurs ;
- une **ressaisie manuelle** : quelqu'un recopie, avec des erreurs.

**Au cœur : l'ERP Norvane.** C'est le logiciel central d'Ocrelia. Il gère les achats, les stocks, les prix et les commandes aux fournisseurs. Il tourne dans la salle des serveurs du siège, à Aix, et presque tout passe par lui.

**Les fiches produits.** Avant même de vendre, il faut décrire les produits : nom, description, photos, poids, caractéristiques. Chez Ocrelia, ces fiches sont dans **14 fichiers Excel**, un par chef de produit, rangés dans un dossier partagé. Chaque nuit, elles sont chargées dans l'ERP et vers le site web. L'ERP Norvane, lui, « ne gère pas les fiches produits riches » (P2) : il connaît le code, le prix et le stock, mais pas la description détaillée ni les photos. C'est le problème que veut régler le PIM (D2).

**Un client achète en magasin.** Il passe en caisse. Les caisses d'Ocrelia sont gérées par **Opaline** (210 caisses), avec un serveur dans chaque magasin et un serveur central au siège, à Aix. Le paiement par carte passe par le prestataire **Paylia**. Si la ligne internet du magasin coupe, Opaline continue de vendre **jusqu'à 72 heures hors ligne**, et renvoie les ventes quand la ligne revient. Les ventes remontent ensuite à l'ERP, qui baisse le stock. La carte de fidélité est gérée par **Clientys** (380 000 membres, en SaaS).

**Un client commande sur le site.** Le site, c'est **Vendalis** (en SaaS, hébergé en Europe). La commande part dans **Comet**, un logiciel développé en interne qui gère les commandes web. Il réserve le stock et décide si la commande part de l'entrepôt ou si le client la retire en magasin. Pour savoir ce qu'il y a en magasin, Comet reçoit **le stock des magasins toutes les 4 heures** par fichier. Entre deux fichiers, un produit peut avoir été vendu en caisse : le site dit « en stock », le client vient le retirer, et le produit n'est plus là. C'est la cause des **2,5 % de commandes à retirer annulées**.

**L'entrepôt prépare les commandes.** Les commandes à livrer et le réapprovisionnement des magasins sont préparés à l'entrepôt de Salon, piloté par **Stockalis WMS 6**. Point capital : **le WMS tourne à Aix, pas à Salon**. La carte au tableau écrit « WMS entrepôt Salon », mais P2 et les entretiens montrent qu'il est dans la salle d'Aix. Le WMS découpe le travail en **« lignes »** (un produit d'une commande à aller prendre dans un rayonnage) et lance des **« vagues »** de préparation. Au-delà de 9 000 lignes par jour, il sature.

**Ocrelia commande à ses fournisseurs.** L'ERP génère les commandes, envoyées par **Transeo** en EDI (échange de données informatisé) à 40 fournisseurs. Les messages échangés sont les « ORDERS » (commandes) et les « DESADV » (avis d'expédition). Certains DESADV sont ressaisis à la main.

**Les artisans.** Ils ont un compte pro dans **Artidoc** (devis, facture mensuelle). Aujourd'hui, Artidoc envoie **6 200 factures par mois en PDF**, ce qui n'est plus légal (voir partie 13).

**La comptabilité et la paie.** **Écritura** (SaaS en France) tient la comptabilité ; elle reçoit déjà les factures des fournisseurs par une plateforme agréée. **Mirelis** (SaaS en France) gère la paie et les RH, avec un module de planning.

**Le pilotage.** Chaque lundi, la direction regarde des tableaux de bord produits par un **« cube »**, une base de données de pilotage qui tourne à Aix. Il n'a plus de responsable depuis 2023, ne contient pas Valdorée, et n'apparaît même pas dans le portefeuille de la DSI.

**Ce qu'il faut retenir de cette visite :** six logiciels tournent dans la même salle à Aix (l'ERP, Comet, le WMS, Artidoc, le cube et le serveur central des caisses). La seule copie de sauvegarde est sur des bandes rangées dans le coffre de l'accueil, **dans le même bâtiment**. Si cette salle s'arrête, l'entrepôt, le web et les comptes pros s'arrêtent avec elle. C'est ce qu'on appelle **le point dur**.

## 7. Le SI de Valdorée, et pourquoi il pose problème

Sur la carte de Karim, Valdorée est un nuage avec « ?? ». C'est à nous de le compléter grâce à l'entretien de Claire Dumas (P4 E6).

- **L'ERP de Valdorée, Kestria**, tourne sur un serveur posé dans la réserve du magasin de Carpentras. Sa copie de sauvegarde est sur **un disque USB**. En juin 2026, une journée entière de saisie a été perdue.
- **Les caisses de Valdorée, Talvo Caisse 3** (46 caisses), n'ont **pas de mode hors ligne**, et chaque magasin n'a qu'une seule ligne internet. Quand elle coupe, les caissiers notent les ventes sur un carnet papier et des clients partent. Résultat (P7) : **8 coupures, 74 000 € de ventes perdues**. Chez Ocrelia, sur la même période, 70 coupures ont coûté **0 €** grâce au mode hors ligne d'Opaline. C'est une comparaison très parlante.
- **Talvo 3 ne parle qu'à Kestria.** Le jour où un magasin quitte Kestria pour Norvane, ses caisses Talvo 3 ne peuvent donc plus fonctionner. **Basculer un magasin vers l'ERP d'Ocrelia oblige à changer ses caisses le même jour.**
- **Talvo 3 n'est plus maintenu après le 31 décembre 2027** (lettre de Talvo, P9). Or le contrat avec Paylia, le prestataire de paiement par carte, impose des caisses maintenues, pour respecter la norme de sécurité des cartes bancaires PCI DSS. Après cette date, Valdorée serait hors contrat.
- **La fidélité de Valdorée** tient dans un tableur et un outil d'e-mailing (Courriela), sur un poste du marketing, sans sauvegarde : **95 000 contacts**, dont environ 30 % sont aussi clients chez Ocrelia.
- **Les commandes aux fournisseurs** partent par e-mail, et les ventes arrivent en comptabilité par un **export mensuel retouché à la main**.
- **Le planning des vendeurs** est fait dans **Horalys**, un logiciel payé par la carte bancaire d'un ancien directeur.
- **Les produits** : environ **9 000 produits** sont vendus par les deux enseignes, mais **sous deux codes différents**. Et **15 % des produits Valdorée n'ont pas d'EAN** (le numéro du code-barres, qui permettrait de faire la correspondance automatiquement).

**Pourquoi c'est un problème pour la bascule :** pour qu'un magasin Valdorée passe sur Norvane, chacun de ses produits doit exister dans Norvane avec le bon code Ocrelia. Sinon, en caisse, le produit scanné n'est pas reconnu. C'est pour ça que Claire dit : **« sans correspondance des codes, pas de bascule »**. Et ce travail n'est pas dans les 450 k€ de l'intégration.

---

# Partie 4 · Les problèmes, un par un

Pour chaque problème, on explique ce qui se passe, la preuve, ce que ça coûte et ce qu'on propose.

## 8. La salle d'Aix : le point dur

**Ce qui se passe.** Six logiciels critiques tournent dans une seule salle, au siège d'Aix. La sauvegarde est sur des bandes rangées dans le coffre de l'accueil, au même endroit. Il n'existe aucun autre site capable de redémarrer le SI.

**La preuve.** Le **16 décembre 2025**, une coupure de courant a arrêté la salle pendant **6 heures** (P4 E1). Dans le fichier des incidents (P7), on retrouve ce jour-là cinq logiciels arrêtés 360 minutes, pour **210 000 € de ventes perdues** : 95 k€ pour Comet, 85 k€ pour le WMS et 30 k€ pour Artidoc. C'est **22,5 % de toutes les ventes perdues de l'année** en un seul incident, en pleine période de Noël.

**Pourquoi c'est grave.** Si, au lieu d'une coupure de courant, c'était un incendie ou une inondation, on perdrait aussi la sauvegarde, puisqu'elle est dans le même bâtiment. Le cours cite l'incendie du datacenter d'OVHcloud à Strasbourg en 2021 : des clients qui avaient leur sauvegarde sur le même site ont tout perdu. « Une copie au même endroit n'est pas une copie. »

**Ce qu'on propose.** Financer **D5, le second site** : une copie continue des serveurs chez un hébergeur à Marseille, capable de redémarrer en 4 heures (le RTO) en perdant au plus 15 minutes de données (le RPO). Gratuitement, on demande aussi de **sortir les bandes du siège chaque semaine** dès janvier. Enfin, on demande d'**ajouter le serveur central des caisses à D5** : la fiche D5 l'a oublié, alors qu'il est dans la même salle.

## 9. L'entrepôt qui sature en décembre

**Ce qui se passe.** Le WMS 6 sait gérer environ **9 000 lignes par jour**. En décembre, il en faut **12 000** (Noël, plus le Black Friday fin novembre). Au-delà de 9 000, il ralentit puis s'arrête : les vagues de préparation ne partent plus, les commandes ne sont pas préparées, et les clients sont livrés en retard ou annulent.

**La preuve.** Dans P7, on a filtré les incidents dont la description parle de saturation du WMS : **11 arrêts entre le 24 novembre et le 22 décembre 2025, pour 431 000 € de ventes perdues**. Au total, le WMS représente **516 000 €**, soit **55,2 % de toutes les ventes perdues de l'année**. C'est de loin le premier problème chiffré.

**Pourquoi les solutions simples ne marchent pas.** Samir a essayé les intérimaires : **60 k€ par saison pour monter à 10 500 lignes**, ce qui reste en dessous des 12 000. Et le WMS 6 n'est plus maintenu après **fin 2028** : il faudra le remplacer de toute façon.

**Ce qui aggrave la situation.** Le WMS est dans la salle d'Aix, donc dans le point dur. Et Maisonia ajouterait des commandes en décembre : « sur Maisonia, en décembre, je ne tiens pas » (Samir).

**Ce qu'on propose.** **Passer au WMS 8, en SaaS**, selon l'offre décrite par Samir (P4 E5) :

- environ **200 k€ de mise en place**, puis **190 k€ par an** d'abonnement, au lieu de 150 k€ pour le WMS 6 ;
- il tient **20 000 lignes par jour** ;
- il se met en place en **6 mois**, et l'éditeur refuse de le faire en novembre ou en décembre ;
- il **publie le stock par API à chaque mouvement**, ce qui sera nécessaire pour Maisonia.

**Ce projet n'est dans aucune des huit demandes** : personne ne l'avait demandé. Le sujet nous autorise à l'ajouter, puisqu'il est chiffré à partir d'une pièce. C'est un des points forts de notre dossier : on a trouvé le plus gros risque dans les données, et pas dans les demandes.

## 10. Comet, le stock à 4 heures et les retraits annulés

**Ce qui se passe.** Comet gère les commandes web. Il a été développé en interne, et **un seul développeur le connaît : Julien Pons**. S'il part, plus personne ne sait le réparer. Comet sature aux pics d'activité (Black Friday) et ne reçoit le stock des magasins que **toutes les 4 heures**.

**Les preuves.** Comet représente **274 206 € de ventes perdues** sur l'année (29,4 % du total), dont **140 000 €** pour la panne du Black Friday 2025 (5 heures). Et **2,5 % des commandes à retirer en magasin sont annulées**, parce que le produit affiché « en stock » n'était plus en rayon (P4 E4, et 51 incidents dans P7).

**C'est une « rupture temporelle »** au sens du cours : l'information arrive trop tard. Envoyer le fichier plus souvent (toutes les heures au lieu de toutes les 4 heures) réduirait le retard, sans le supprimer. La vraie solution, c'est que chaque mouvement de stock (une vente en caisse, une préparation à l'entrepôt) envoie immédiatement un message.

**Ce qu'on propose.** En 2027, une décision gratuite : **un binôme pour Comet**, c'est-à-dire un deuxième développeur qui apprend avec Julien. La **refonte de Comet** est nécessaire, mais **aucune pièce ne la chiffre** : on ne peut donc pas la financer (règle 3). On recommande de la chiffrer en 2027 pour la faire en 2028. Pour la partie entrepôt, le WMS 8 apporte déjà le stock par API.

## 11. Les codes produits et les fiches produits

C'est le problème le plus technique, et celui qui conditionne à la fois l'intégration de Valdorée et Maisonia.

**Le problème des codes.** Un même produit, par exemple une perceuse d'une certaine marque, a un code chez Ocrelia et un autre chez Valdorée. Pour basculer Valdorée sur Norvane, il faut établir la correspondance pour chaque produit : soit « le code Valdorée X correspond au code Ocrelia Y », soit « ce produit n'existe pas chez Ocrelia, il faut le créer ». Le moyen le plus simple est l'**EAN** (le code-barres, censé être unique au monde) : si les deux ont le même EAN, c'est le même produit. Mais 15 % des produits Valdorée n'ont pas d'EAN, et certains EAN sont faux.

**Ce qu'on a mesuré.** On a écrit un script (partie 31) qui compare les 500 produits de l'extrait Valdorée (P10) aux 500 produits de l'extrait Ocrelia. Résultat :

- **180 produits (36 %) sont reconnus de façon sûre** : même EAN et même description.
- **2 produits ont un EAN faux** : même EAN, mais pas le même produit (un panneau stratifié face à un aggloméré, une ampoule face à une vis). Une personne doit vérifier.
- **34 produits (6,8 %) sont reconnus de façon probable** sans EAN commun : la marque, le type et les dimensions sont identiques, et il n'y a qu'un seul candidat. On les a relus à la main : ils sont justes.
- **284 produits (56,8 %) n'ont pas d'équivalent** chez Ocrelia : il faudra les créer.
- **82 produits (16,4 %) n'ont pas d'EAN**.

En extrapolant aux 21 000 produits de Valdorée, **43,2 % sont communs, soit environ 9 070 produits**, ce qui confirme le chiffre de Claire (environ 9 000). Mais **seuls 36 % se reconnaissent par l'EAN** : les autres demandent une règle écrite et une vérification humaine. La correspondance ne se fera donc pas toute seule, et il faut un vrai projet.

**Le problème des fiches.** Pour vendre sur Maisonia, une fiche produit doit respecter des règles : un EAN valide, une description d'au moins 50 caractères, une photo et un poids. Laura dit « nos fiches sont prêtes ». Or Maisonia a testé 1 200 fiches (P8-a) et en a **refusé 456, soit 38 %** : 112 pour l'EAN, 198 pour une description trop courte, 87 pour la photo et 59 pour le poids. Maisonia n'accepte d'ouvrir qu'avec **moins de 5 % de refus**.

On a refait la mesure avec les mêmes règles sur l'extrait Ocrelia de P10 : **191 fiches sur 500, soit 38,2 %**, auraient au moins un motif de refus. Par motif principal : 83 descriptions trop courtes, 47 EAN manquants, 36 fiches sans photo et 25 sans poids. Notre mesure retombe presque exactement sur le test réel de Maisonia, ce qui la rend crédible.

**Ce qu'on propose.** Financer **D2, le PIM** (référentiel produits) : un logiciel qui devient la source unique des fiches produits, à la place des 14 Excel. Mais le PIM dure 9 mois : commencé en janvier, il finirait en octobre, **trop tard pour la bascule du 1er septembre**. On le **découpe donc en deux phases** :

- la **phase 1**, la reprise des données et la correspondance des codes Valdorée, finie **au 30 juin 2027**, pour que les codes soient chargés dans Norvane avant le premier lot ;
- la **phase 2**, les fiches complètes, les photos et le flux vers le site, finie **au 1er octobre**.

## 12. Les caisses de Valdorée

**Le problème.** Il faut remplacer Talvo 3, pour trois raisons qui se cumulent :

- il n'est plus maintenu après le 31/12/2027, ce qui mettrait Valdorée hors du contrat Paylia (**obligation contractuelle**) ;
- il ne parle qu'à Kestria, donc il bloque la bascule vers Norvane (**dépendance**) ;
- il n'a pas de mode hors ligne, ce qui a coûté 74 k€ de ventes (**risque**).

**Les deux solutions possibles :**

- **Talvo 5** (la demande D3 de Jean-Marc et l'offre de P9) : **310 k€**, puis **75 k€ par an**. Avantage : les équipes connaissent l'éditeur. Inconvénients : il faut un **connecteur entre Talvo 5 et Norvane, que personne n'a chiffré** (Claire le dit, P4 E6), et ce serait un logiciel de caisse différent du reste de l'enseigne.
- **Opaline** (l'alternative citée dans D3 et le devis de Karim, P4 E1) : **230 k€**, puis **60 k€ par an**, qui remplacent les 70 k€ par an de Talvo 3. C'est déjà le logiciel des 25 magasins Ocrelia : il est déjà relié à Norvane et a le mode hors ligne. Contrainte : l'éditeur équipe **deux magasins à la fois**, avec **4 semaines par lot**.

**Ce qu'on choisit : Opaline.** Sur 4 ans, elle coûte **197,5 k€, contre 326,25 k€** pour Talvo 5 (calcul en partie 22), soit 128,75 k€ de moins. Elle respecte l'objectif « les mêmes logiciels » du plan 2030. Et on ne finance pas une solution dont une partie (le connecteur) n'est pas chiffrée. L'argument de Jean-Marc (« on change déjà tout aux équipes ») est réel. Mais les équipes devront de toute façon apprendre l'ERP d'Ocrelia, et l'offre comprend deux semaines d'accompagnement par lot.

**La conséquence majeure** : Opaline équipe deux magasins à la fois, et changer de caisses est obligatoire pour basculer un magasin. **Les huit magasins ne peuvent donc pas basculer le même jour** : il faut **quatre lots de deux magasins**. C'est la contradiction centrale du sujet (partie 23).

## 13. La facture électronique

**Ce que dit la loi.** La France impose progressivement deux choses : émettre les factures entre entreprises au format électronique structuré, via une **plateforme agréée** (et non plus en PDF par e-mail), et déclarer les ventes aux particuliers (l'**« e-reporting »**). Le calendrier dépend de la taille de l'entreprise :

- les grandes entreprises et les **ETI** doivent émettre **depuis le 1er septembre 2026** ;
- les PME et les microentreprises, à partir du **1er septembre 2027**.

Sources officielles : CGI art. 289 bis, ordonnance 2021-1190, loi de finances 2024, et les pages d'entreprendre.service-public.gouv.fr, economie.gouv.fr et impots.gouv.fr, consultées le 07/12/2026.

**Pourquoi Ocrelia est en retard.** Avec 1 450 salariés, Ocrelia est une ETI : l'obligation s'applique donc à elle **depuis le 1er septembre 2026**. Sophie croyait avoir jusqu'en 2027 parce qu'elle a lu la date des PME (P4 E2). Aujourd'hui, Artidoc envoie toujours **6 200 factures par mois en PDF** aux artisans, ce qui n'est pas conforme, et Sophie le reconnaît dans son e-mail (P8-c). De plus, **8 % des numéros SIREN** des artisans dans Artidoc sont invalides : la plateforme rejettera ces factures.

**Ce qu'on propose.** **D4 en priorité absolue**, parce que c'est une obligation légale **pour laquelle on est déjà en retard** : **140 k€**, 3 mois, mise en service le **1er avril 2027**. Avec un prérequis gratuit : la DAF fait corriger les SIREN invalides en janvier-février.

## 14. La fidélité de Valdorée et le RGPD

**Ce qui se passe.** Le marketing veut fusionner les 95 000 contacts de Valdorée dans Clientys, pour avoir une seule carte de fidélité (D8, 90 k€). La fiche indique « données personnelles : sans objet ».

**Pourquoi c'est faux.** Les 95 000 personnes ont accepté de recevoir des offres **de Valdorée**, pas d'Ocrelia. Le DPO (délégué à la protection des données) l'a écrit (P4 E6). Pour leur envoyer des e-mails publicitaires d'Ocrelia, il faut d'abord **les informer** du changement et **leur laisser le droit de refuser**. C'est ce qu'imposent le RGPD (règlement européen 2016/679) et l'article L34-5 du Code des postes et des communications électroniques, qui encadre la prospection par e-mail. P7 montre en plus des désinscriptions ignorées.

**Point de méthode important** : le RGPD **n'impose aucun projet**. Il dit **comment** faire un projet, avec quelles précautions. Il ne faut donc pas dire « D8 est obligatoire à cause du RGPD » : au contraire, le RGPD est une raison d'**attendre** avant de faire D8.

**Ce qu'on propose.** **Reporter D8 au premier trimestre 2028**, pour trois raisons :

- en 2027, gratuitement, le marketing et le DPO informent les contacts et leur laissent le droit de refuser ;
- la remise fidélité ne passe pas sur les caisses Talvo (P7) : il faut d'abord les caisses Opaline ;
- D8 ne tient de toute façon plus dans l'enveloppe une fois les obligations, les risques et les dépendances financés (1 250 + 90 = 1 340 k€, au-dessus des 1 300 k€).

## 15. La fraude à l'IBAN

**Ce qui se passe.** Un e-mail (P8-b) demande à la comptabilité de changer l'IBAN du fournisseur « Bois du Calavon », juste avant le paiement d'une facture de **48 600 € TTC**, avec une pression sur le délai (« confirmez avant vendredi »).

**Le détail qui trahit la fraude.** L'e-mail vient de **`boisducalavon-fr.com`**, alors que le site du vrai fournisseur est **`boisducalavon.fr`**. C'est une **fraude au faux fournisseur** classique : l'escroc crée un nom de domaine qui ressemble au vrai, demande de changer l'IBAN et encaisse le paiement suivant. Or chez Ocrelia, les IBAN sont modifiés « sur simple demande écrite du fournisseur » (P4 E2).

**Ce qu'on propose**, gratuitement et dès le 15 décembre :

- bloquer cette demande ;
- à l'avenir, n'accepter aucun changement d'IBAN sur un simple e-mail : **contre-appel au numéro déjà connu** du fournisseur (pas celui qui figure dans l'e-mail), saisie par la comptabilité, puis **validation par la DAF**.

C'est l'idée du cours sur les **champs sensibles** : on écrit qui peut modifier la donnée, sur quelle preuve, et qui valide.

## 16. L'IA fantôme, les logiciels orphelins et le portefeuille incomplet

**L'IA fantôme.** Des vendeurs du rayon cuisine utilisent une **IA gratuite** sur internet, en y mettant des plans et des données de clients (P4 E3). Ces données partent chez un tiers, sans contrat, ce qui est contraire au RGPD. **Décision gratuite** : interdire de mettre des données de clients dans une IA gratuite, et faire passer tout usage d'IA par le comité d'architecture.

**Les logiciels orphelins.** Le **cube** n'a plus de responsable depuis 2023, et **Horalys** est payé par la carte d'un ancien directeur. Si quelque chose casse, personne n'en répond. **Décision gratuite** : nommer un responsable (la DAF pour le cube, la DRH pour Horalys, en attendant que le planning de Valdorée passe dans Mirelis) et un binôme sur Comet.

**Le portefeuille incomplet.** P2 est censé lister tous les logiciels, mais le cube, Horalys et l'IA gratuite n'y sont pas, et la numérotation saute la ligne L14. Surtout, la somme des coûts du portefeuille fait **1 998 k€**, alors que la comptabilité paie **2 100 k€** de licences et de prestataires (1 610 + 490, P6). **102 k€, soit 4,9 %, ne sont rattachés à aucun logiciel connu** : ce sont probablement des logiciels achetés directement par des services. Karim le reconnaît : « ce qu'un service a mis en place lui-même, je ne le vois pas toujours ». **Décision gratuite** : tout logiciel payé doit passer au portefeuille de la DSI, et la DSI et la DAF expliquent les 102 k€ au premier trimestre 2027.

---

# Partie 5 · La méthode du cours

## 17. Les cinq outils obligatoires, expliqués

### La carte de l'existant

C'est un schéma du SI actuel : des boîtes pour les logiciels et des flèches pour les flux. Chaque flèche doit dire **sa nature** (fichier de nuit, fichier toutes les 4 heures, API, EDI, ressaisie). Le sujet exige qu'elle montre Valdorée, les flux typés et **le point dur**, et qu'on y place les **ruptures**.

Les **cinq ruptures** du cours (CM1) sont les cinq façons dont l'information se perd ou se dégrade dans un SI :

1. **Rupture d'applications** : une modification faite dans un logiciel n'est pas répercutée dans un autre. Chez Ocrelia : les fiches produits dans 14 Excel, chargées la nuit ; les prix différents entre le site et le magasin (P7) ; le cube qui ignore Valdorée.
2. **Rupture d'identification** : la même chose a plusieurs identifiants. Chez Ocrelia : les 9 000 produits sous deux codes, et deux fichiers clients sans numéro commun.
3. **Rupture de chaîne informatique** : un humain doit recopier. Chez Ocrelia : l'export de Kestria retouché à la main, les commandes de Valdorée par e-mail, les factures en PDF, les DESADV ressaisis.
4. **Rupture temporelle** : l'information arrive trop tard. Chez Ocrelia : le stock des magasins toutes les 4 heures.
5. **Rupture géographique** : les données sont dispersées entre plusieurs sites. Chez Ocrelia : Valdorée a son propre SI à Carpentras.

Attention : une rupture **n'est pas un critère d'arbitrage**. Elle sert à montrer ce qu'un projet corrige. Le PIM, par exemple, corrige les ruptures ① et ②.

### La grille TIME

Pour chaque logiciel, on pose deux questions.

- **Quelle est sa valeur ?** Autrement dit : sert-il ce que l'entreprise veut devenir, c'est-à-dire les quatre objectifs du plan 2030 ? Ce n'est **pas** « est-il utile ? », car presque tout est utile.
- **Quel est son état ?** Est-il maintenu, fiable, capable de tenir la charge ?

Le croisement des deux donne quatre cases :

- **Investir** (valeur haute, bon état) : on le garde et on le développe.
    - **Norvane** : le socle de l'intégration.
    - **Opaline** : les caisses, avec le mode hors ligne.
    - **Vendalis** : le web, pour l'objectif de 20 % de ventes en ligne.
    - **Clientys** : la carte de fidélité unique.
    - **Transeo** : les échanges avec les fournisseurs.
- **Migrer** (valeur haute, mauvais état) : il sert les objectifs, mais doit être remplacé ou refait.
    - **Comet** : un seul développeur, et il sature.
    - **WMS 6** : il sature, et sa maintenance finit en 2028.
    - **Artidoc** : les artisans sont un objectif, mais il est hors la loi, a 8 % de SIREN invalides et une satisfaction de 2,9.
    - **Les fiches Excel** : indispensables au web, mais refusées à 38 %.
    - **Le cube** : le pilotage est nécessaire, mais il n'a pas de responsable et ignore Valdorée.
- **Tolérer** (valeur faible, bon état) : il marche, on ne dépense pas plus. **Paylia** (indispensable, mais il ne différencie pas Ocrelia), **Écritura** et **Mirelis**.
- **Éliminer** (valeur faible, mauvais état) : on l'arrête. **Kestria** et **Talvo 3**, qui disparaissent avec l'intégration ; **le fichier fidélité de Valdorée** ; **Horalys** ; **l'IA gratuite**.

Un piège classique : **la paie (Mirelis) est en « valeur faible »**. Ça surprend, puisqu'elle est indispensable. Mais elle ne fait gagner aucun client et ne sert aucun des quatre objectifs : c'est exactement l'exemple du cours. Si le jury pose la question, c'est la réponse à donner.

### Le tableau des demandes aux quatre critères

Il compte une ligne par demande, une colonne par critère (obligation, risque, dépendances, valeur au coût complet), et une colonne pour la décision. On le détaille en partie 21.

### La carte cible

C'est le même genre de schéma que la carte de l'existant, mais pour le SI qu'on veut en 2030 (partie 25).

### La feuille de route

C'est un tableau ou un diagramme qui place les projets de 2027 à 2030, dans le budget de chaque année, avec le critère de chaque projet (partie 26).

## 18. Les quatre critères d'arbitrage

C'est **la** notion la plus importante du cours pour ce projet (CM5). On examine chaque demande avec quatre critères, **dans cet ordre de priorité** :

1. **L'obligation** : une loi ou un contrat impose-t-il le projet ? Si oui, on n'a pas le choix, et il passe devant tout le reste. Il faut vérifier que le texte s'applique vraiment à l'entreprise, et depuis quand.
2. **Le risque** : le projet réduit-il un risque grave et prouvé, qui pourrait arrêter l'activité ? Il faut une preuve : un incident, un chiffre.
3. **Les dépendances** : le projet est-il nécessaire pour qu'un autre projet, ou une décision déjà prise comme l'intégration, puisse réussir ? Ou, à l'inverse, dépend-il de choses qui ne sont pas prêtes ?
4. **La valeur au coût complet** : qu'est-ce que le projet rapporte, par rapport à ce qu'il coûte sur 4 ans ? Ce critère ne sert qu'**à départager** les projets qui n'ont ni obligation, ni risque, ni dépendance.

**Comment ça s'applique** : pour chaque demande, on regarde les critères dans l'ordre, et **le premier « oui » donne la raison du choix**. Un projet obligatoire passe avant un projet qui réduit un risque. Celui-ci passe avant un projet dont dépend autre chose, qui passe lui-même avant un projet qui a seulement de la valeur.

**La phrase du cours à retenir** : « le projet le plus stratégique n'est pas toujours le premier ». Maisonia est le projet le plus stratégique (l'objectif de 20 % de ventes en ligne), mais il **dépend** de choses qui ne sont pas prêtes : les fiches, le stock en temps réel, l'entrepôt. Le faire en premier, ce serait échouer. On le fait donc après ce dont il dépend.

## 19. Les obligations : comment savoir si une loi s'applique vraiment

Il y a trois sortes de textes :

- **Un règlement européen** s'applique directement, tel quel, dans tous les pays de l'Union. Exemple : le **RGPD**.
- **Une directive européenne** fixe des objectifs, mais chaque pays doit **la transposer** dans sa propre loi. Tant que ce n'est pas fait, elle ne s'impose pas directement aux entreprises. Exemple : **NIS2**.
- **Un contrat** impose aussi des obligations, qui engagent l'entreprise. Exemple : le contrat **Paylia**, qui exige des caisses maintenues.

**Le cas NIS2 en détail**, parce que c'est le piège principal. NIS2 (directive UE 2022/2555) impose des mesures de cybersécurité à certaines entreprises. Karim dit qu'elle oblige Ocrelia à avoir un plan de reprise (D5). C'est faux, pour deux raisons :

1. **Elle n'est pas transposée en France** au 7 décembre 2026. Le projet de loi « résilience » qui la transpose est toujours en discussion au Parlement. Nos sources indiquent une adoption en première lecture à l'Assemblée le 17/11/2026, sans promulgation ; **c'est à revérifier** (voir partie 35).
2. **Même transposée, elle ne viserait pas Ocrelia.** Ses annexes I et II listent des secteurs : énergie, transports, banque, santé, eau, numérique, administration, poste, déchets, chimie, alimentaire, fabrication de certains produits industriels… **Le commerce de détail non alimentaire n'y figure pas.**

Ce deuxième argument est le plus solide : même si la loi était votée demain, il resterait vrai. **Conclusion** : D5 ne se justifie pas par une obligation, mais par le **risque** (210 k€ perdus en 6 heures, aucune copie hors du bâtiment). Le sujet demande explicitement de montrer les obligations « qu'on nous oppose à tort » : NIS2 en est l'exemple parfait.

**Les autres obligations qu'on nous oppose à tort** :

- « on a jusqu'en 2027 pour la facture électronique » : c'est faux pour une ETI ;
- « il faut Talvo 5 » : l'obligation est d'avoir *des caisses maintenues*, pas d'avoir *Talvo*.

## 20. Les risques, le RPO et le RTO

**Classer un risque.** On lui donne une note de **gravité**, de 1 à 4 (ce que ça coûte si ça arrive), et une note de **vraisemblance**, de 1 à 4 (la probabilité que ça arrive). Leur produit, de 1 à 16, classe les risques. Chaque note doit s'appuyer sur un fait. Voici nos neuf risques, du plus au moins critique :

- **R9, bascule de Valdorée en un jour** : 4 × 4 = **16**. Ce n'est pas faisable (Opaline équipe deux magasins à la fois). Traitement : quatre lots.
- **R1, saturation du WMS en décembre 2027** : 3 × 4 = **12**. C'est arrivé 11 fois en 2025, et la charge ne baissera pas. Traitement : le WMS 8.
- **R2, arrêt de la salle d'Aix** : 4 × 3 = **12**. C'est arrivé le 16/12/2025. Traitement : D5.
- **R4, fraude à l'IBAN** : 3 × 4 = **12**. Une tentative est en cours (P8-b). Traitement : contre-appel et double validation.
- **R5, facture électronique hors la loi** : 3 × 4 = **12**. On est déjà hors la loi. Traitement : D4.
- **R8, IA fantôme et RGPD** : 3 × 3 = 9. Traitement : interdiction, et information des contacts de Valdorée.
- **R3, Talvo 3 hors du contrat Paylia** : 4 × 2 = 8. Traitement : Opaline, avec la maintenance étendue de Talvo 3 en option.
- **R6, départ du seul développeur de Comet** : 3 × 2 = 6. Traitement : un binôme.
- **R7, perte de données de Kestria** : 2 × 3 = 6. Traitement : une copie hors du magasin chaque nuit.

**Le RPO et le RTO.** Quand un logiciel tombe en panne, deux questions se posent :

- **Combien de données accepte-t-on de perdre ?** C'est le **RPO** (Recovery Point Objective). Un RPO de 15 minutes veut dire qu'on a une copie vieille de 15 minutes au plus : en cas de panne, on perd au maximum les 15 dernières minutes de saisie. Aujourd'hui, avec des bandes copiées la nuit, on pourrait perdre jusqu'à 24 heures.
- **Combien de temps accepte-t-on d'attendre avant le redémarrage ?** C'est le **RTO** (Recovery Time Objective). Un RTO de 4 heures veut dire que le logiciel doit redémarrer en moins de 4 heures.

Il ne faut pas confondre le **PRA** et le **PCA** :

- le **PRA** (plan de reprise d'activité) dit comment redémarrer le SI après la panne ;
- le **PCA** (plan de continuité d'activité) dit comment continuer à travailler pendant la panne. Le mode hors ligne des caisses Opaline en est un exemple : les magasins continuent de vendre.

Ces chiffres se fixent **avec les métiers**, pas par la DSI seule. Nos propositions :

- **15 minutes et 4 heures** pour le serveur central des caisses (les magasins vendent hors ligne entre-temps), pour l'ERP et pour le WMS 8 ;
- **15 minutes et 2 heures** pour Comet en novembre-décembre (le Black Friday a montré qu'une panne de 5 heures coûte 140 k€) et pour le site Vendalis.

---

# Partie 6 · Notre raisonnement, pas à pas

## 21. L'arbitrage, demande par demande

On a 1 300 k€. On passe les huit demandes, plus notre projet ajouté, aux quatre critères dans l'ordre, et on remplit l'enveloppe en commençant par les obligations.

### Étape 1 : les obligations

**D4, facture électronique (140 k€).** C'est une obligation légale, en vigueur depuis le 1er septembre 2026 pour Ocrelia, et on est en retard. Elle passe en premier. **Retenue.** *Il reste 1 160 k€.*

**D3, caisses de Valdorée.** C'est une obligation contractuelle (Paylia exige des caisses maintenues, et Talvo 3 s'arrête au 31/12/2027). C'est aussi une dépendance de la bascule, puisque Talvo 3 ne parle qu'à Kestria. La demande porte sur Talvo 5 à 310 k€. Mais l'alternative Opaline, à 230 k€, est moins chère sur 4 ans, déjà reliée à Norvane, et ce sera la même caisse dans tout le réseau. On **recadre** donc la demande : **Opaline, 230 k€. Retenue.** *Il reste 930 k€.*

### Étape 2 : les risques

**D5, second site (260 k€).** Ce n'est pas une obligation, puisque NIS2 ne s'applique pas. Mais c'est un risque grave et prouvé : 210 k€ perdus en 6 heures, et une sauvegarde dans le même bâtiment. **Retenue.** *Il reste 670 k€.*

**WMS 8 (200 k€), notre projet ajouté.** C'est le premier risque en ventes perdues (431 k€ en un mois de saturation, 55 % des pertes de l'année), et il se reproduira en décembre 2027 si on ne fait rien. Les intérimaires ne suffisent pas. Il sert en plus plusieurs dépendances : il sort l'entrepôt du point dur d'Aix, il publie le stock par API (condition de Maisonia et de D7), et le WMS 6 n'est plus maintenu après 2028. **Retenu.** *Il reste 470 k€.*

### Étape 3 : les dépendances

**D2, PIM (420 k€).** Sans correspondance des codes, la bascule de Valdorée est impossible, et ce travail n'est pas dans les 450 k€. Le PIM est aussi une condition de Maisonia (38 % de refus) et de l'assistant d'IA, qui a besoin de fiches complètes. On le recadre en deux phases pour tenir la date du 1er septembre. **Retenu.** *Il reste 50 k€.*

### Étape 4 : ce qui ne rentre pas, et pourquoi

Il reste 50 k€, et aucune autre demande ne tient dans cette somme. Mais surtout, chacune a une bonne raison d'attendre :

- **D1, Maisonia (380 k€).** Sa fiche dit « aucune dépendance », mais c'est faux. Pour ouvrir, Maisonia exige (P8-a), sous peine de suspension :
    - moins de 5 % de fiches refusées, alors qu'on est à 38 % ;
    - un stock mis à jour au moins toutes les 15 minutes, alors qu'on est à 4 heures ;
    - moins de 2 % d'annulations, alors qu'on est à 2,5 %.

    De plus, l'entrepôt ne tiendrait pas en décembre. Ouvrir en 2027, ce serait se faire suspendre en un mois. Les 6 M€ sont des ventes promises, non vérifiées, et le sujet interdit de les traiter comme un gain. **Reportée en 2028**, une fois le PIM et le WMS 8 en place, pour être en ligne avant Noël 2028.
- **D8, fusion de la fidélité (90 k€).** Il faut d'abord informer les contacts et leur laisser le droit de refuser (RGPD, CPCE L34-5), puis attendre les caisses Opaline. Et 1 250 + 90 = 1 340 k€ dépasse l'enveloppe. **Reportée au premier trimestre 2028.**
- **D7, application des vendeurs (290 k€).** Elle a besoin du stock des magasins en temps réel, ce que Comet ne sait pas fournir sans refonte. **Reportée en 2029.**
- **D6, assistant d'IA (180 k€).** Il n'a que de la valeur (20 % d'appels en moins), sans obligation ni risque, et il dépend de fiches complètes (le PIM) et d'une règle sur l'IA. **Reporté en 2029.**
- **Talvo 5** : **refusé**, remplacé par Opaline.

### Le résultat

- **Construction 2027 : 140 + 230 + 260 + 200 + 420 = 1 250 k€** sur 1 300 k€, avec **50 k€ de réserve** non engagée pour les aléas de la reprise des données.
- **Répartition par critère** : deux obligations (D4, Opaline), deux risques (D5, WMS 8) et une dépendance (PIM).
- **Fonctionnement ajouté.** Chaque projet ajoute un abonnement ou une maintenance, moins ce qu'il permet d'arrêter :
    - D4 : +35 k€ par an ;
    - Opaline : +60 k€, mais elle éteint Talvo 3 à 70 k€, soit −10 k€ ;
    - D5 : +55 k€ ;
    - WMS 8 : +190 k€, mais il éteint le WMS 6 à 150 k€, soit +40 k€ ;
    - PIM : +70 k€.

    **Total : +190 k€ par an à partir de 2028**, soit **3,9 % du run de 4 900 k€**. En 2027, comme les projets ne tournent qu'une partie de l'année, c'est **+85,4 k€**. C'est notre réponse à la DAF, qui craint que le fonctionnement explose.
- **Notre point faible assumé** :
    - Maisonia attend un an, alors que le DG y tient ;
    - la carte de fidélité unique arrive au premier trimestre 2028, six mois après l'objectif des 18 mois ;
    - Comet reste fragile jusqu'à une refonte qui n'est pas chiffrée.

    Le sujet demande de dire le point faible : un dossier qui n'en a pas n'est pas crédible.

## 22. Le coût complet, calculé à la main

**La formule (règle 4)**, année par année, de 2027 à 2030 :

> coût de l'année = construction (l'année où on la paie) + (nombre de mois en service dans l'année) × (fonctionnement annuel − ce qu'on éteint) ÷ 12

On additionne ensuite les quatre années.

**L'exemple du sujet, pour vérifier qu'on a compris.** Un projet coûte 100 k€ à construire et 24 k€ par an de fonctionnement. Il éteint un logiciel à 12 k€ par an et il est mis en service le 1er octobre 2027.

- 2027 : 100 + 3 mois × (24 − 12) ÷ 12 = 100 + 3 = **103**
- 2028, 2029 et 2030 : 12 mois × 12 ÷ 12 = **12** chaque année
- Total : 103 + 36 = **139 k€**. Le classeur retrouve ce résultat, ce qui prouve que nos formules sont justes.

**Nos calculs, à savoir refaire :**

**D4** (en service le 1er avril 2027, donc 9 mois en 2027) :

- 2027 : 140 + 9 × 35 ÷ 12 = 140 + 26,25 = 166,25
- 2028 à 2030 : 35 × 3 = 105
- **Total : 271,25 k€**

**Opaline.** Elle est mise en service par lots, du 1er septembre au 24 novembre. On compte à partir du milieu de la période, soit mi-octobre, arrondi au 1er octobre : cela fait 3 mois en 2027. Elle éteint Talvo 3, à 70 k€ par an.

- 2027 : 230 + 3 × (60 − 70) ÷ 12 = 230 − 2,5 = 227,5
- 2028 à 2030 : (60 − 70) × 3 = −30
- **Total : 197,5 k€.** Le fonctionnement est négatif parce qu'Opaline coûte moins cher par an que Talvo 3.

**Talvo 5**, avec les mêmes dates, pour comparer :

- 2027 : 310 + 3 × (75 − 70) ÷ 12 = 311,25
- 2028 à 2030 : 5 × 3 = 15
- **Total : 326,25 k€.** L'écart avec Opaline est de **128,75 k€**, sans même compter le connecteur non chiffré.

**D5** (en service le 1er juillet, donc 6 mois) : 260 + 6 × 55 ÷ 12 = 287,5 en 2027, puis 55 × 3 = 165. **Total : 452,5 k€.**

**WMS 8** (en service le 1er août, donc 5 mois ; il éteint le WMS 6 à 150 k€) : 200 + 5 × 40 ÷ 12 = 216,67 en 2027, puis 40 × 3 = 120. **Total : 336,67 k€.**

**PIM** (en service complet le 1er octobre, donc 3 mois) : 420 + 3 × 70 ÷ 12 = 437,5 en 2027, puis 70 × 3 = 210. **Total : 647,5 k€.**

**Total de la sélection sur 4 ans : 1 905,4 k€.**

Pour les projets reportés, on fait le même calcul avec leurs dates :

- **D1** (construit en 2028, en service le 1er octobre 2028) : 380 + 3 × 60 ÷ 12 = 395 en 2028, puis 60 en 2029 et 60 en 2030, soit **515 k€** ;
- **D8** (en service le 1er mars 2028 ; il éteint le fichier de Valdorée, à 8 k€) : **95,67 k€** ;
- **D7** (en 2029) : **350 k€** ;
- **D6** (en 2029) : **259,17 k€**.

**Pourquoi c'est important** : le coût complet montre qu'un projet peu cher à construire peut coûter cher à faire tourner, et inversement. C'est ce qui permet de comparer honnêtement Opaline et Talvo 5.

## 23. Le calendrier de 2027 et la bascule en quatre lots

### Les contraintes qu'on ne peut pas déplacer

- **Le 1er septembre 2027** : la date voulue par le DG. On la garde pour le premier lot.
- **Le 31 décembre 2027** : la fin de la maintenance de Talvo 3. Toutes les bascules doivent être finies avant.
- **Opaline équipe deux magasins à la fois, 4 semaines par lot** : 2 semaines de pose avant la bascule, la bascule elle-même, puis 2 semaines d'accompagnement. L'éditeur ne commence le lot suivant qu'après.
- **Avril-mai** : la pointe des magasins (le jardin). On évite d'y toucher aux magasins.
- **Novembre-décembre** : le pic du web et de l'entrepôt. On ne touche pas au WMS, et on évite les changements sur le web.
- **Le 30 juin 2027** : la date limite pour commander la maintenance étendue de Talvo 3 (45 k€, valable jusqu'au 30 juin 2028). C'est notre roue de secours.

### Le calcul qui montre que « tout le même jour » est impossible

Huit magasins, équipés deux par deux, cela fait **quatre lots**. Chaque lot occupe l'éditeur 4 semaines, il faut donc **16 semaines** au minimum. En partant du 1er septembre, on finit début décembre. Et puisqu'un magasin ne peut pas basculer sur Norvane sans changer ses caisses le même jour (Talvo 3 ne parle qu'à Kestria), les bascules suivent forcément le rythme des caisses.

### Le plan

- **Janvier-février** : la DAF corrige les SIREN invalides.
- **Janvier-mars** : D4, en service le **1er avril**.
- **Janvier-juin** : D5, en service le **1er juillet**, puis un test du plan de reprise mi-septembre, avant le pic.
- **Janvier-juin** : la phase 1 du PIM, avec les codes prêts le **30 juin**.
- **15 juin : le jalon de décision.** Si les codes ne sont pas prêts, on commande la maintenance étendue de Talvo 3 avant le 30 juin. Elle nous laisse jusqu'en juin 2028 sans être hors du contrat Paylia.
- **Juillet-septembre** : la phase 2 du PIM, en service complet le **1er octobre**.
- **Février-juillet** : le WMS 8, en service le **1er août**, puis une stabilisation d'août à octobre, avant le pic de décembre.
- **Les bascules de Valdorée :**
    - **Lot 1** (Carpentras et un autre magasin) : pose à partir du 18 août, **bascule le 1er septembre**, accompagnement jusqu'au 14 septembre.
    - **Lot 2** : pose à partir du 15 septembre, **bascule le 29 septembre**.
    - **Lot 3** : pose à partir du 13 octobre, **bascule le 27 octobre**.
    - **Lot 4** : pose à partir du 10 novembre, **bascule le 24 novembre**, accompagnement jusqu'au **7 décembre**.
- **À partir du 8 décembre** : Kestria et Talvo 3 sont éteints, avec **trois semaines de marge** avant le 31 décembre.

**Pourquoi Carpentras d'abord** : c'est là que se trouvent Kestria et Claire Dumas. Le premier lot sert de pilote, ce que Claire souhaitait, et cela rassure Sophie. C'est l'application de la méthode du **figuier étrangleur** du cours : on remplace progressivement, l'ancien système tourne jusqu'au bout, et l'entreprise fonctionne normalement entre deux étapes (on parle d'**états stables**).

## 24. Les conditions d'architecture

Le sujet demande, pour au moins deux demandes qui touchent aux données ou aux échanges (dont une reportée), de dire **ce qui doit être vrai dans le SI pour que la demande réussisse**. On a choisi D2 (retenue) et D1 (reportée).

### D2, le PIM

- **Un seul identifiant produit : le code Ocrelia.** Le code Valdorée n'est gardé que pendant la transition, comme correspondance. C'est un principe du cours : un identifiant unique, qui ne change jamais.
- **Une correspondance des codes mesurée et outillée** : 36 % par l'EAN, 6,8 % par une règle écrite (même marque, même type, mêmes dimensions), 2 EAN faux vérifiés par une personne, et 56,8 % de produits à créer.
- **Les EAN manquants complétés** auprès des marques (16,4 % des produits Valdorée).
- **Un seul maître par donnée** : le PIM est le maître des fiches (descriptions, photos, caractéristiques), l'ERP celui des prix et du stock. Personne ne modifie une donnée ailleurs que chez son maître.
- **Des flux partant du PIM** vers le site, vers l'ERP et plus tard vers Maisonia, à la place des 14 Excel chargés la nuit.

### D1, Maisonia (reportée)

- **Des fiches à moins de 5 % de refus**, contre 38,2 % aujourd'hui, ce qui suppose le PIM.
- **Un stock publié au moins toutes les 15 minutes.** Le WMS 8 publie son stock par API à chaque mouvement. Les caisses publient le stock des magasins sur **un canal de messages qui garde les messages**, au lieu du fichier toutes les 4 heures : si le destinataire est indisponible, le message attend au lieu d'être perdu.
- **Moins de 2 % d'annulations** (2,5 % aujourd'hui), ce qui découle du stock en temps réel.
- **Une passerelle d'API** pour échanger avec Maisonia, et un Comet (ou son remplaçant) capable de traiter des commandes venues d'un tiers.
- **Un entrepôt qui tient le pic** : 20 000 lignes par jour avec le WMS 8.
- **Le respect du RGPD** : ne garder des clients de Maisonia que ce qui est nécessaire (le nom et l'adresse de livraison). C'est le principe de **minimisation**.

## 25. La cible 2030 et l'hébergement

**La carte cible**, c'est le SI qu'on veut en 2030. Elle est rangée en zones :

- **Vendre** : Opaline dans les 33 magasins (puis 40), Vendalis, Maisonia (2028), l'application des vendeurs et l'assistant d'IA (2029).
- **Échanger (au centre)** : **une passerelle d'API et un canal de messages**, avec un **format pivot**, c'est-à-dire un format commun que tous les logiciels comprennent, au lieu d'un format différent pour chaque paire de logiciels. Ils transportent le stock à chaque mouvement, les commandes et leur statut, un seul code produit et un seul numéro de client.
- **Servir** : un gestionnaire de commandes (Comet refondu), le WMS 8, Transeo étendu à Valdorée, Artidoc branché sur la plateforme de facturation.
- **Référentiels et gestion** : le PIM (maître des fiches), Norvane (maître des prix et du stock), Clientys (maître du client, avec une seule carte), Écritura avec la plateforme, Mirelis (paie et planning des 33 magasins).
- **Éteints** : Kestria, Talvo 3, le WMS 6, les 14 Excel, le fichier fidélité de Valdorée avec Courriela, et Horalys.

**Où faire tourner les logiciels** (le sujet en demande au moins trois). D'abord, un petit rappel :

- **IaaS** : on loue des serveurs et on installe tout soi-même ;
- **PaaS** : on loue une plateforme sur laquelle on déploie son application ;
- **SaaS** : on loue le logiciel tout prêt, sur internet.

Plus on va vers le SaaS, moins on a de choses à gérer, mais plus on dépend de l'éditeur. Deux questions sont à toujours poser : la **réversibilité** (peut-on récupérer ses données et partir ?) et l'endroit où sont les données (le **Cloud Act** américain permet aux autorités américaines d'accéder aux données d'un fournisseur américain, même hébergées en Europe). Nos choix :

- **WMS 8 → SaaS.** C'est la seule version proposée par l'éditeur ; elle tient la charge et sort l'entrepôt du point dur d'Aix. Il faut écrire la réversibilité, le RPO et le RTO dans le contrat **avant** de signer, et vérifier où sont les données (P4 ne le dit pas).
- **PIM → SaaS.** C'est ce que demande D2. C'est un logiciel standard, qui ne contient pas de données personnelles. Il faut vérifier qu'il est hébergé en Europe.
- **ERP Norvane → il reste chez nous, avec une copie continue chez un hébergeur à Marseille (D5).** C'est le socle des 33 magasins : le migrer serait un risque énorme en pleine intégration, et D5 suffit à le protéger.
- **Comet refondu → chez l'hébergeur de D5**, pour tenir le pic (à chiffrer).

## 26. La feuille de route et les chiffres de réussite

**La feuille de route 2027-2030** (montants de construction) :

- **2027 : 1 250 / 1 300 k€.** D4, Opaline, D5, WMS 8 et PIM (plus l'intégration, hors enveloppe).
- **2028 : 470 / 1 400 k€.** D8 (90 k€) et D1 (380 k€), plus la refonte de Comet, à chiffrer.
- **2029 : 470 / 1 400 k€.** D7 (290 k€) et D6 (180 k€).
- **2030 : 0 / 1 400 k€.** Le remplacement d'Artidoc, un nouveau cube et les caisses des sept nouveaux magasins, tous à chiffrer.

**Pourquoi il reste autant d'argent en 2028-2030 ?** Parce que des projets nécessaires (la refonte de Comet, le remplacement d'Artidoc, un nouveau cube, les caisses des nouveaux magasins) **ne sont chiffrés dans aucune pièce**. La règle 3 interdit d'inventer un chiffre. On les place donc dans la feuille de route en disant qu'il faut les chiffrer, et l'argent restant leur est réservé. C'est un choix honnête : si le jury le questionne, c'est la réponse à donner.

L'ordre suit les **dépendances** : chaque projet vient après celui dont il a besoin.

- Le PIM et le WMS 8 (2027) précèdent Maisonia (2028).
- Opaline et l'information des contacts (2027) précèdent la fusion de la fidélité (2028).
- La refonte de Comet (2028) précède l'application des vendeurs (2029).
- Le PIM précède l'assistant d'IA (2029).

**Un chiffre de réussite par projet de 2027.** Le sujet demande, pour chaque projet, un chiffre qui dira s'il a tenu sa promesse. Ce n'est pas « le projet est livré », c'est **le bénéfice mesuré** :

- **D4** : aujourd'hui, 0 % de factures par la plateforme et 8 % de SIREN invalides. Cible : **100 % par la plateforme et moins de 1 % de rejets dès avril 2027**.
- **Opaline** : aujourd'hui, 74 k€ de ventes perdues au carnet papier. Cible : **0 € perdu en 2028, et les huit magasins sur Opaline au 7 décembre 2027**.
- **D5** : aujourd'hui, 6 heures d'arrêt et jusqu'à 24 heures de données perdues. Cible : **4 heures d'arrêt et 15 minutes de perte au plus, prouvées au test de septembre 2027**.
- **WMS 8** : aujourd'hui, 11 arrêts et 431 k€ en novembre-décembre 2025. Cible : **0 arrêt à 12 000 lignes par jour en décembre 2027**.
- **PIM** : aujourd'hui, 36 % de produits reconnus et 38 % de fiches refusées. Cible : **100 % des codes au 30 juin 2027, et moins de 5 % de refus au quatrième trimestre**.

**Le suivi** : chaque trimestre, le comité stratégique regarde trois chiffres par projet. **Le jalon** : est-on à l'heure ? **Le budget** : reste-t-on dans le coût ? **Le bénéfice** : le chiffre de réussite bouge-t-il ? Comme le dit le cours, « seul le bénéfice dit si le projet sert ».

## 27. La gouvernance

**La distinction du cours (norme ISO 38500)** : la direction **gouverne** (elle évalue les options, décide, et surveille les résultats), et la DSI **gère** (elle planifie, construit et fait tourner). La gouvernance, c'est donc : qui décide, selon quelles règles, et qui est responsable de chaque logiciel.

**Les trois comités du cours** :

- **Le comité stratégique** décide quels projets on fait, avec quel argent. C'est celui du 15 décembre.
- **Le comité d'architecture** décide selon quelles règles on construit : un maître par donnée, un code produit unique, le format pivot… Il délivre le « permis de construire » d'un projet. Il n'existe pas chez Ocrelia, et on propose de le créer.
- **Le comité des changements** décide si l'on peut mettre une modification en service, et quand. Par exemple : pas de changement sur le web en novembre-décembre.

**Les sept décisions qui ne coûtent rien** (question 7), chacune appuyée sur une pièce :

1. **IBAN** : plus aucun changement sur simple e-mail ; contre-appel au numéro connu, saisie par la comptabilité, validation par la DAF ; blocage immédiat de la demande Bois du Calavon. *Qui : la DAF. Quand : le 15 décembre. Pièces : P8-b, P4 E2.*
2. **IA** : interdiction de mettre des données de clients dans une IA gratuite ; tout usage d'IA passe par le comité d'architecture. *Qui : le DG, sur avis du DPO. Quand : le 15 décembre. Pièce : P4 E3.*
3. **Comité d'architecture** : il est créé en janvier, fixe un maître par donnée et un code produit unique, et donne le permis de construire de D1. *Qui : le DG, avec la DSI comme secrétaire. Pièces : P5 D2, P4 E6.*
4. **Contacts de Valdorée** : les informer et leur laisser le droit de refuser, en gardant le choix le plus restrictif en cas de doublon. *Qui : le marketing, avec le DPO. Quand : T1 à T3 2027. Pièces : P4 E6, P7.*
5. **Sauvegardes** : sortir les bandes du siège chaque semaine, et le disque de Carpentras chaque nuit. *Qui : la DSI. Quand : janvier. Pièces : P4 E1, E6.*
6. **Responsables** : la DAF pour le cube, la DRH pour Horalys (dont le planning passera dans Mirelis), un binôme pour Comet. *Pièces : P4, P2.*
7. **Portefeuille** : tout logiciel payé passe au portefeuille de la DSI, et la DSI et la DAF expliquent les 102 k€ non tracés. *Quand : T1 2027. Pièces : P2, P6.*

**Qui répond de chaque logiciel** : son responsable métier, nommé dans P2. Il en manquait deux (le cube et Horalys), et on les nomme. Les nouveaux logiciels ont aussi le leur : le PIM revient au directeur de l'offre, et le WMS 8 au responsable de l'entrepôt.

---

# Partie 7 · Ce qu'on a produit

Tous les fichiers sont dans `rendu/livrables/`. Les versions PowerPoint (.pptx) sont modifiables ; ce sont les PDF qu'il faut déposer.

## 28. Le dossier, slide par slide, avec ce qu'il faut dire à l'oral

Les titres, lus à la suite, racontent toute la recommandation (règle 1). Pour chaque slide : ce qu'elle montre, et ce qu'il faut dire en 30 secondes.

**Slide 1 · Couverture.** Le titre, l'équipe et la date du comité.

**Slide 2 · « Financer cinq projets pour 1 250 k€ en 2027 (deux obligations, deux risques et le référentiel produits), et reporter Maisonia à 2028 ».** C'est la slide de décision, en quatre blocs : ce qu'on finance, ce qu'on reporte, le risque qui reste et ce qu'on vote.

> *À dire :* « Nous vous demandons de voter cinq projets pour 1 250 k€. La facture électronique et les caisses Opaline, parce qu'on y est obligés. Le second site et le nouveau logiciel d'entrepôt, parce que ce sont nos deux plus gros risques. Le référentiel produits, parce que la bascule de Valdorée en dépend. Nous reportons Maisonia à 2028, parce qu'aujourd'hui elle nous suspendrait. Et nous vous demandons de basculer Valdorée en quatre lots plutôt qu'en un jour. »

**Slide 3 · « Une seule salle à Aix fait tourner six logiciels, et cinq ruptures retardent ou cassent l'information ».** C'est la carte de l'existant : Valdorée, les flux typés, la salle d'Aix encadrée comme point dur, et les cinq ruptures numérotées de ① à ⑤.

> *À dire :* « Tout passe par l'ERP, à Aix, dans la même salle que l'entrepôt, les commandes web et les comptes pros. La sauvegarde est dans le même bâtiment. Valdorée vit à part, à Carpentras. Les cinq pastilles montrent où l'information se perd : les 14 Excel, les deux codes produits, les ressaisies, le stock à 4 heures, et Valdorée à part. »

**Slide 4 · « Cinq logiciels qui font vendre sont à migrer ».** C'est la grille TIME.

> *À dire :* « Le WMS, Comet, Artidoc, les fiches et le cube servent nos objectifs, mais ils sont en mauvais état : c'est là qu'il faut agir. Kestria et Talvo 3 disparaissent avec l'intégration. »

**Slide 5 · « 85 % des ventes perdues de l'année tombent en novembre et décembre, à cause du WMS et de Comet ».** Elle présente quatre indicateurs :

- 84,6 % des pertes tombent en novembre-décembre ;
- la coupure du 16 décembre a coûté 210 k€ ;
- une coupure réseau coûte 9 250 € chez Valdorée, contre 0 € chez Ocrelia ;
- 38,2 % des fiches sont refusées.

> *À dire :* « Tout se joue au pic de fin d'année, et deux logiciels font l'essentiel des pertes. »

**Slide 6 · « La facture électronique nous oblige depuis le 1er septembre 2026 ; NIS2, elle, ne nous oblige pas ».** Les obligations (source, date, conformité), et celles qu'on nous oppose à tort.

> *À dire :* « Nous sommes une ETI, donc déjà en retard sur la facture électronique. NIS2 est une directive non transposée, et notre secteur n'est pas visé. »

**Slide 7 · « Cinq risques sont critiques… ».** La matrice gravité × vraisemblance, de R1 à R9, avec le RPO et le RTO des logiciels critiques.

**Slide 8 · « Passées aux quatre critères dans l'ordre, cinq demandes entrent en 2027 ».** Le tableau des demandes aux quatre critères.

> *À dire :* « On regarde d'abord l'obligation, puis le risque, puis les dépendances, et la valeur seulement pour départager. Le premier critère rempli donne la raison. »

**Slide 9 · « La sélection tient dans l'enveloppe, avec 50 k€ de réserve, et n'ajoute que 3,9 % au fonctionnement ».** L'arbitrage chiffré, les reports avec leur raison et leur date, et le point faible.

**Slide 10 · « Les dates de 2027 tiennent si Valdorée bascule en quatre lots ».** Le diagramme de Gantt de 2027.

> *À dire :* « Opaline équipe deux magasins à la fois, et un magasin ne peut pas changer d'ERP sans changer de caisses. Il faut donc quatre lots, du 1er septembre au 24 novembre, finis le 7 décembre, avant la fin de Talvo 3. Si les codes sont en retard, le jalon du 15 juin déclenche la maintenance étendue de Talvo 3. »

**Slide 11 · « Maisonia, que nous reportons, ne réussira qu'avec un seul code produit, des fiches complètes et un stock publié à chaque mouvement ».** Les conditions d'architecture de D2 et de D1, avec les graphiques de nos mesures sur P10.

**Slide 12 · « En 2030, chaque donnée a un seul maître… ».** La carte cible et le choix d'hébergement.

**Slide 13 · « De 2027 à 2030, chaque projet suit le précédent dont il dépend… ».** La feuille de route.

**Slide 14 · « Chaque projet de 2027 a un chiffre qui dira s'il a tenu sa promesse ».** Les chiffres de réussite et le suivi trimestriel.

**Slide 15 · « Sept décisions qui ne coûtent rien ferment des risques dès le 15 décembre ».** La gouvernance.

**Pour la soutenance** : on peut se répartir les slides en trois blocs, le **diagnostic** (slides 2 à 7), l'**arbitrage** (slides 8 à 10) et la **cible** (slides 11 à 15). Mais le sujet prévoit que chacun soit capable de présenter une partie qu'il n'a pas faite : chacun doit donc connaître tout le dossier.

## 29. Les annexes

C'est un seul fichier PDF de 24 pages, avec une page de garde par annexe :

- **A1 · La grille TIME détaillée et les flux.** Les 18 logiciels avec la raison de leur case (valeur et état), et le tableau des 22 flux (source, destination, nature, fréquence).
- **A2 · Les incidents.** Les ventes perdues par logiciel et par mois, la liste des arrêts de gravité 1, et le calcul de chaque indicateur.
- **A3 · Le coût complet et l'arbitrage.** Le calcul année par année de chaque projet, l'arbitrage et la feuille de route chiffrée.
- **A4 · Le calendrier 2027, semaine par semaine.**
- **A5 · Les produits et les contradictions.** Le rapprochement P10, la qualité des fiches, les 36 cas relus à la main, et le journal des contradictions.
- **A6 · Les sources.** Les pièces, les textes officiels avec leur date de consultation, le classeur et les scripts.

## 30. Le classeur, onglet par onglet

Le classeur contient 16 onglets, et toutes les formules ont été recalculées par Excel. Ce que fait chaque onglet :

- **LISEZMOI** : le mode d'emploi du classeur.
- **P2_TIME** : le portefeuille de P2 complété (le cube, Horalys et l'IA ajoutés), avec la valeur, l'état et la case TIME de chaque logiciel, et le calcul de l'écart de 102 k€ avec la comptabilité.
- **P7_INCIDENTS** : les 1 216 incidents bruts, avec des colonnes ajoutées (le mois, et des repères comme « saturation WMS », « coupure du 16/12 » ou « réseau magasin »).
- **INCIDENTS_SYNTHESE** : les totaux par logiciel et par mois, calculés par des formules SOMME.SI sur l'onglet précédent.
- **INDICATEURS** : le calcul de chaque indicateur, avec sa comparaison.
- **P10_RAPPRO** : le résultat du script de rapprochement, produit par produit, avec le niveau (sûr, conflit, probable, aucun) et l'extrapolation à 21 000 produits.
- **P10_QUALITE** : le contrôle des 500 fiches Ocrelia selon les règles de Maisonia.
- **OBLIGATIONS** : chaque obligation, sa source, sa date, et si l'on est en règle.
- **RISQUES** : les neuf risques, avec la gravité, la vraisemblance, le produit des deux et le traitement.
- **DEMANDES_4_CRITERES** : le tableau aux quatre critères.
- **COUT_COMPLET** : le calcul du coût complet. **Si l'on change une date de mise en service (colonne G) ou un montant, tout se recalcule** : les années, le total, l'arbitrage et la feuille de route. On y trouve aussi le contrôle sur l'exemple du sujet (139 k€).
- **ARBITRAGE** : la sélection. **Si l'on remplace un « 1 » par un « 0 » dans la colonne « retenu »**, le total et le contrôle « OK / DÉPASSEMENT » se mettent à jour.
- **CALENDRIER_2027** : les tâches et leurs dates.
- **FEUILLE_DE_ROUTE** : la construction et le fonctionnement par année, de 2027 à 2030.
- **GOUVERNANCE** : les sept décisions gratuites et les responsables.
- **JOURNAL_CONTRADICTIONS** : voir partie 32.

## 31. Le script de rapprochement des produits

`rendu/scripts/rapprochement_produits.py` est le seul script qui produit un résultat de fond : les autres ne font que fabriquer les fichiers. Il se lance avec `python rapprochement_produits.py <dossier des données> <fichier de sortie.csv>`.

**Comment il marche, pour chaque produit Valdorée :**

1. Il cherche dans l'extrait Ocrelia un produit qui a **le même EAN**.
2. S'il en trouve un, il compare les descriptions. Pour cela, il réduit chaque désignation à une **« clé »** : la marque, le type de produit, les nombres (dimensions, puissance, contenance) et les variantes (couleur, finition). Comme les désignations Valdorée sont abrégées et en majuscules, on les normalise d'abord : on retire les accents, on développe les abréviations et on met tout en minuscules.
    - Si les clés sont compatibles → **niveau 1, « sûr »**.
    - Si elles sont incompatibles → **niveau 2, « conflit »** : l'EAN est faux d'un côté, et une personne doit vérifier.
3. Sans EAN commun, il cherche les produits Ocrelia de **même marque, même type et mêmes nombres**.
    - Un seul candidat → **niveau 3, « probable »**.
    - Plusieurs candidats → **niveau 4, « ambigu »** (aucun cas dans l'extrait).
    - Aucun candidat → **niveau 5, « aucun »** : le produit est à créer.

On a ensuite **relu à la main les 36 cas** des niveaux 2 et 3 : les 34 cas probables sont justes, et les 2 conflits sont bien des EAN faux. C'est l'application de l'idée de **la fiche d'or** du cours : une règle écrite pour les cas simples, et une vérification humaine pour les cas douteux.

Les autres scripts (`build_classeur.py`, `build_dossier.py`, `build_annexes.py`, `build_notice.py`, `pptx_outils.py`, `export_pdf.ps1`) reconstruisent tous les fichiers à partir des pièces. **Pour une petite correction, il est plus simple de modifier directement le .pptx dans PowerPoint, puis de faire Fichier → Exporter → PDF.**

## 32. Le journal des contradictions

Le sujet demande de tenir un journal des contradictions entre les pièces, et il est noté. Une contradiction, c'est quand deux pièces disent des choses incompatibles. Pour chacune, on écrit le fait, ce qui le contredit, et ce qu'on a tranché (avec la raison). Voici nos quinze contradictions :

1. **« Les huit magasins basculent le même jour »** (P1, P6), **contre** « Opaline équipe deux magasins à la fois » (P4 E1, P5 D3), avec Talvo 3 qui ne parle qu'à Kestria. → **Quatre lots.**
2. **« Nos fiches sont prêtes »** (Laura, P4 E4), **contre** 38 % de refus chez Maisonia (P8-a) et 38,2 % dans notre mesure. → **La mesure l'emporte sur la parole. Le PIM d'abord.**
3. **« D1 n'a aucune dépendance »** (P5), **contre** la fiche elle-même, qui cite Comet et le WMS, et un stock à 4 heures quand 15 minutes sont exigées. → **D1 en 2028.**
4. **« NIS2 nous oblige »** (Karim), **contre** une directive non transposée et un secteur non visé. → **D5 justifié par le risque.**
5. **« On a jusqu'en 2027 »** (Sophie), **contre** le 1er septembre 2026 pour les ETI (P8-c et sources officielles). → **D4 en premier.**
6. **Talvo 5 « sans former, aucune dépendance »** (D3), **contre** un connecteur vers Norvane non chiffré (P4 E6) et Opaline à 230 k€. → **Opaline.**
7. **D8 : données personnelles « sans objet »**, **contre** l'avis du DPO (P4 E6). → **D8 après l'information des contacts.**
8. **D2 « à faire avant l'intégration », mais en 9 mois à partir de janvier**, **contre** une bascule le 1er septembre et des codes absents des 450 k€. → **PIM en deux phases.**
9. **« 9 000 produits communs, 15 % sans EAN »** (Claire), **contre** notre mesure : 9 070 et 16,4 %, mais seulement 36 % reconnus par l'EAN. → **Chiffre confirmé, mais la correspondance demande une règle écrite et une relecture humaine.**
10. **« Le portefeuille liste les logiciels »** (P2), **contre** l'absence du cube, d'Horalys et de l'IA, le trou à la ligne L14 et les 102 k€ d'écart. → **Trois lignes ajoutées et une nouvelle règle.**
11. **« 6 M€ de ventes »** (Laura), **contre** l'absence de toute vérification et un entrepôt qui ne tient pas. → **Ce sont des ventes promises, pas un gain.**
12. **IBAN changé « sur demande écrite »** (Sophie), **contre** un faux nom de domaine (P8-b). → **Fraude probable, et nouvelle procédure.**
13. **« WMS entrepôt Salon »** (P3), **contre** un WMS qui tourne à Aix (P2, P4 E1, E5). → **Le WMS est dans le point dur.**
14. **D5 copie les serveurs listés dans la fiche**, **contre** le serveur central des caisses, oublié alors qu'il est dans la même salle. → **L'ajouter à D5.**
15. **« Une seule carte en 18 mois »** (P1), **contre** D8, qui doit attendre le RGPD et l'enveloppe. → **Point faible assumé : premier trimestre 2028.**

---

# Partie 8 · Avant le jury

## 33. Nos hypothèses et nos points faibles

**Les hypothèses** (permises par la règle 2, à condition de les dire) :

1. Les projets commencent en janvier et durent ce que dit leur fiche P5. Le WMS 8 va de février à juillet, pour ne jamais toucher novembre-décembre.
2. Opaline est comptée à partir du milieu de la période des quatre lots, le 1er octobre (règle de QUESTIONS.md).
3. L'abonnement du WMS 8 est compté à partir de la mise en service. P4 ne dit pas s'il est payé pendant les six mois de mise en place. S'il l'était, il faudrait ajouter environ 6 × 190 ÷ 12 = 95 k€ de fonctionnement en 2027, sans rien changer à l'enveloppe, puisque c'est du fonctionnement.
4. Le PIM peut être découpé en deux phases sans surcoût.
5. Les coûts de 2028-2029 reprennent ceux des fiches P5.
6. Le WMS 6 et Talvo 3 sont arrêtés dès que leur remplaçant est en service.

**Les points faibles qu'un jury peut attaquer, et quoi répondre :**

- **« Le WMS 8 n'est pas une des huit demandes. »** → Le sujet l'autorise, à condition de chiffrer le projet à partir des pièces, ce qui est fait (P4 E5). Et c'est le premier risque en ventes perdues.
- **« La DSI a 19 personnes, et vous lancez cinq projets en plus de l'intégration. »** → D4 est court (3 mois), le WMS 8 et le PIM sont en SaaS (l'éditeur fait une grande partie du travail), D5 est porté par l'hébergeur et Opaline par son éditeur. Mais c'est une vraie tension, à suivre au comité.
- **« La quatrième bascule est le 24 novembre, juste avant le Black Friday. »** → Les magasins Valdorée ne sont pas livrés par l'entrepôt, et leur pointe est en avril-mai, pas en novembre. Le gel concerne surtout le web et l'entrepôt. Si on veut quand même l'éviter, la maintenance étendue de Talvo 3 (jalon du 15 juin) permet de repousser le lot 4 en janvier 2028.
- **« Vous n'avez relu que 36 produits, pas une cinquantaine. »** → On a relu tous les cas qui ne reposent pas sur un EAN identique, c'est-à-dire ceux qui posaient vraiment question. On peut compléter avec une quinzaine de produits « aucun » (voir partie 35).
- **« Le statut de NIS2 est incertain. »** → Notre conclusion tient de toute façon grâce au second argument : le secteur n'est pas visé.
- **« Comet reste fragile. »** → Oui, et on le dit : un binôme gratuit en 2027, et une refonte à chiffrer pour 2028.

## 34. Les questions probables du jury et comment y répondre

**« Pourquoi ne pas faire Maisonia, alors que le DG y tient et que c'est le plus stratégique ? »**

> Parce qu'aujourd'hui, Maisonia nous suspendrait. 38 % de nos fiches sont refusées, pour 5 % admis. Notre stock est mis à jour toutes les 4 heures, alors que Maisonia exige 15 minutes. Nous annulons déjà 2,5 % des retraits, pour 2 % tolérés. Et l'entrepôt sature en décembre. Ce sont des dépendances (critère 3), qui passent avant la valeur (critère 4). Les 6 M€ sont des ventes promises, pas un gain. Nous la faisons en 2028, une fois le PIM et le WMS 8 en place, pour être en ligne avant Noël 2028.

**« Pourquoi financer D5 si NIS2 ne s'applique pas ? »**

> Pour le risque, pas pour la loi. Une coupure de 6 heures a coûté 210 k€ de ventes, soit 22,5 % de l'année, et la seule copie est dans le même bâtiment.

**« Pourquoi NIS2 ne s'applique-t-elle pas ? »**

> C'est une directive : elle doit être transposée, et au jour du rendu la loi française n'est pas en vigueur. Et le commerce de détail non alimentaire ne figure pas dans les secteurs de ses annexes I et II.

**« Pourquoi Opaline et pas Talvo 5, que les équipes connaissent ? »**

> Elle coûte 128,75 k€ de moins sur 4 ans, et le connecteur de Talvo 5 vers notre ERP n'est pas chiffré. On aura les mêmes caisses dans les 33 magasins, comme le veut le plan 2030. Et elle a un mode hors ligne : Valdorée a perdu 74 k€ en 8 coupures, Ocrelia 0 € en 70. Les équipes changent d'ERP de toute façon, et l'offre comprend deux semaines d'accompagnement par lot.

**« Vous allez contre la date du DG ? »**

> Nous gardons sa date pour le premier lot. Mais basculer les huit magasins le même jour est impossible : l'éditeur des caisses n'en équipe que deux à la fois, et sans nouvelles caisses, un magasin ne peut pas passer sur l'ERP d'Ocrelia. Quatre lots finissent le 7 décembre, avant la fin de Talvo 3.

**« Et si c'est en retard ? »**

> Un jalon est prévu le 15 juin : si les codes ne sont pas prêts, on commande la maintenance étendue de Talvo 3 (45 k€, à commander avant le 30 juin), qui nous couvre jusqu'au 30 juin 2028. On reste ainsi dans le contrat Paylia.

**« Pourquoi D8 est-elle reportée, alors qu'elle ne coûte que 90 k€ ? »**

> Elle ne tient plus dans l'enveloppe (1 250 + 90 = 1 340 k€). Et surtout, elle ne peut pas légalement se faire avant d'avoir informé les 95 000 contacts et de leur avoir laissé le droit de refuser. On lance cette information en 2027, gratuitement.

**« Pourquoi pas des intérimaires pour l'entrepôt ? »**

> Ils coûtent 60 k€ par saison pour atteindre 10 500 lignes, alors qu'il en faut 12 000. Et ça ne règle ni la fin de maintenance de 2028, ni le WMS dans le point dur d'Aix, ni le stock par API dont Maisonia aura besoin.

**« Quelle est la différence entre le RPO et le RTO ? »**

> Le RPO, c'est ce qu'on accepte de perdre (15 minutes de saisie). Le RTO, c'est le temps avant le redémarrage (4 heures).

**« Qu'est-ce que le point dur ? »**

> L'endroit où une seule panne en arrête beaucoup d'autres : la salle d'Aix, qui porte six logiciels, dont le WMS de l'entrepôt de Salon.

**« Pourquoi Mirelis est-il en valeur faible ? »**

> Il est indispensable, mais il ne sert aucun des quatre objectifs du plan 2030 : il ne fait pas gagner de client. C'est l'exemple de la paie dans le cours.

**« Comment avez-vous mesuré la correspondance des codes ? »**

> Un script compare les 500 produits de Valdorée à l'extrait d'Ocrelia. Il trouve 36 % de produits avec le même EAN et la même description, 2 EAN faux (même EAN, autre produit), 6,8 % de produits de même marque, même type et mêmes dimensions sans EAN commun, et 56,8 % sans équivalent. Nous avons relu à la main les 36 cas douteux. L'extrapolation donne environ 9 000 produits communs, comme le dit Claire.

**« Que fait le PIM que l'ERP ne fait pas ? »**

> P2 dit que Norvane ne gère pas les fiches produits riches. Le PIM devient le maître des fiches, et l'ERP reste le maître des prix et du stock : un seul maître par donnée.

**« Que faites-vous des 50 k€ restants ? »**

> C'est une réserve non engagée pour les aléas de la reprise des données. Elle ne suffit à aucune autre demande.

**« Que fait-on du mail de Bois du Calavon ? »**

> On ne change rien. Le domaine est faux (`-fr.com`). On contre-appelle le fournisseur au numéro déjà connu, et désormais tout changement d'IBAN est vérifié et validé par la DAF.

**« Qu'est-ce qu'une rupture temporelle, et comment la réparer ? »**

> L'information arrive trop tard, comme le stock des magasins, qui arrive dans Comet toutes les 4 heures. On la répare en envoyant un message à chaque mouvement, sur un canal qui garde les messages. Envoyer le fichier plus souvent réduit le retard, mais ne le supprime pas.

**« Pourquoi ne pas utiliser les ventes perdues pour calculer un retour sur investissement ? »**

> Parce que ce sont des ventes, pas des marges : le sujet interdit de les comparer à un coût comme s'il s'agissait d'un bénéfice. On s'en sert seulement pour classer les risques entre eux.

**« Pourquoi le fonctionnement d'Opaline est-il négatif ? »**

> Parce qu'elle coûte 60 k€ par an et qu'elle permet d'arrêter Talvo 3, qui coûte 70 k€ par an. On économise donc 10 k€ par an.

## 35. Ce qu'il reste à faire

1. **Vérifier le statut de NIS2 en France** (assemblee-nationale.fr, senat.fr, Légifrance). Si la loi a été promulguée, il faut corriger les slides 6 et 8, en gardant l'argument du secteur non visé. Vérifier aussi les annexes I et II de la directive sur EUR-Lex.
2. **Mettre les noms de famille** dans les noms de fichiers et sur la couverture, si l'enseignant les attend (« Ocrelia – Nom1 – Nom2 – Nom3 – … »).
3. **Trouver la règle sur l'usage de l'IA.** QUESTIONS.md dit qu'elle est « en tête du sujet », mais elle n'apparaît pas dans notre copie du README. Il faut la demander à l'enseignant et la respecter, par exemple en déclarant l'usage de l'IA si c'est demandé.
4. **Déposer dans le Drive** le dossier (PDF), les annexes (PDF), le classeur (.xlsx) et la notice (PDF), plus `rapprochement_produits.py`. **Partager le classeur en mode Éditeur** avec l'enseignant.
5. **Chacun relit tout le dossier**, puis on fait une répétition où chacun présente une partie qu'il n'a pas faite.
6. *(Facultatif)* Relire une quinzaine de produits « aucun » de P10, pour porter l'échantillon relu à une cinquantaine.
7. Cocher la liste « Avant de rendre » du README.

## 36. Glossaire

- **API** : une interface qui permet à un logiciel d'interroger un autre logiciel immédiatement.
- **Build / run** : construire du neuf / faire tourner l'existant. « Le build d'aujourd'hui est le run de demain » : chaque projet ajoute un coût annuel.
- **Canal de messages** : un système qui transporte des messages entre logiciels et les garde tant qu'ils ne sont pas reçus.
- **Cloud Act** : une loi américaine qui permet aux autorités américaines d'accéder aux données détenues par une entreprise américaine, même hébergées hors des États-Unis.
- **Cube** : une base de données de pilotage, qui produit des tableaux de bord.
- **DESADV / ORDERS** : des messages EDI (avis d'expédition / commande).
- **DPO** : le délégué à la protection des données.
- **EAN** : le numéro du code-barres d'un produit.
- **EDI** : l'échange de données informatisé, avec des formats standard.
- **ERP** : un progiciel de gestion intégré (achats, stocks, prix, comptabilité…).
- **ETI** : une entreprise de taille intermédiaire (250 à 4 999 salariés).
- **Fiche d'or** : la meilleure valeur de chaque champ, choisie selon une règle écrite.
- **Figuier étrangleur** : une méthode qui remplace un système progressivement, morceau par morceau.
- **Format pivot** : un format d'échange commun à tous les logiciels.
- **IaaS / PaaS / SaaS** : louer des serveurs / une plateforme / un logiciel tout prêt.
- **Ligne / vague** : à l'entrepôt, un produit à préparer / un lot de commandes lancé en même temps.
- **OMS** : un logiciel de gestion des commandes (le rôle de Comet).
- **PCI DSS** : la norme de sécurité des données de cartes bancaires.
- **PIM** : un référentiel des informations produits.
- **Point dur** : l'endroit où une panne en arrête beaucoup d'autres.
- **PRA / PCA** : le plan de reprise d'activité / le plan de continuité d'activité.
- **Réversibilité** : la capacité à récupérer ses données et à quitter un fournisseur.
- **RGPD** : le règlement européen sur la protection des données personnelles.
- **RPO / RTO** : la perte de données / le temps d'arrêt qu'on accepte.
- **SIREN** : le numéro d'identification d'une entreprise.
- **TIME** : Tolérer, Investir, Migrer, Éliminer.
- **WMS** : un logiciel de gestion d'entrepôt.

## 37. L'antisèche des chiffres

**L'entreprise et le budget**

- **33 magasins, 1 450 salariés, 354 M€** de chiffre d'affaires, donc une ETI (P1).
- **2 070 k€** de demandes, **1 300 k€** d'enveloppe en 2027, **1 400 k€** par an ensuite (P1, P6).
- **450 k€** pour l'intégration, hors enveloppe (P1, P6) ; **4 900 k€** de run en 2026 (P6).

**Notre sélection**

- **1 250 k€** de construction : D4 140, Opaline 230, D5 260, WMS 8 200, PIM 420.
- **+85 k€** de fonctionnement en 2027, puis **+190 k€** par an, soit **3,9 %** du run.
- **1 905 k€** de coût complet pour la sélection sur 4 ans.

**Les incidents (P7)**

- **934 206 €** de ventes perdues sur l'année, dont **84,6 %** en novembre-décembre.
- **WMS : 516 k€** (55,2 %), dont **431 k€** de saturation en 11 arrêts.
- **Comet : 274 k€**, dont **140 k€** pour le Black Friday.
- **210 k€** pour la coupure du 16/12/2025 (22,5 %).
- **74 k€** pour 8 coupures chez Valdorée, **0 €** pour 70 coupures chez Ocrelia.

**L'entrepôt (P4 E5)**

- **9 000** lignes possibles par jour avec le WMS 6, **12 000** nécessaires en décembre, **20 000** avec le WMS 8, **10 500** avec les intérimaires (60 k€).

**Maisonia (P8-a, P4 E4)**

- **38 %** de fiches refusées (456 sur 1 200) ; **38,2 %** dans notre mesure ; seuil de **5 %**.
- Stock à **4 h**, pour **15 min** exigées ; **2,5 %** d'annulations, pour **2 %** tolérés.

**Les produits (P10)**

- **36 %** reconnus par l'EAN, **6,8 %** probables, **2** EAN faux, **56,8 %** à créer.
- **43,2 %** communs, soit **environ 9 070** sur 21 000 ; **16,4 %** sans EAN.

**Les obligations et les risques**

- **6 200** factures par mois en PDF et **8 %** de SIREN invalides (P4 E2, P8-c).
- **95 000** contacts de fidélité chez Valdorée, dont **30 %** aussi clients d'Ocrelia (P4 E6).
- **102 k€** (4,9 %) non tracés par le portefeuille (P2, P6).
- **48 600 €** en jeu dans la tentative de fraude à l'IBAN (P8-b).

**Les caisses et le calendrier**

- Opaline **197,5 k€**, contre Talvo 5 **326,25 k€** sur 4 ans.
- Talvo 3 n'est plus maintenu après le **31/12/2027** ; la maintenance étendue coûte **45 k€** et doit être commandée avant le **30/06/2027**.
- Les quatre bascules : **1/9, 29/9, 27/10, 24/11**, avec une fin le **7/12**.
- La facture électronique est obligatoire depuis le **1/9/2026** pour les ETI.
