"""Construit le dossier de décision (15 slides) sur le thème Ocrelia.

Usage : python build_dossier.py <theme.pptx> <sortie.pptx>
Tous les chiffres viennent du classeur (onglets cités en pied de slide).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx_outils import *  # noqa: E402,F401,F403

THEME, SORTIE = sys.argv[1], sys.argv[2]
prs = nouvelle_presentation(THEME)
CL = "classeur"

# ====================================================================== 1. couverture
s = prs.slides.add_slide(layout(prs, "OCRELIA_COUVERTURE"))
for ph in s.placeholders:
    if ph.placeholder_format.idx == 103:
        ph.text = "Ocrelia · le dossier du comité de direction"
    if ph.placeholder_format.idx == 104:
        ph.text = ("Ce que nous finançons en 2027, et la route du SI jusqu'en 2030\n"
                   "Comité de direction du 15 décembre 2026\n"
                   "L'équipe d'urbanisme du SI : Felipe, Alex, Enzo")

# ====================================================================== 2. décision
s = slide_contenu(prs, "Financer cinq projets pour 1 250 k€ en 2027 (deux obligations, deux risques et le référentiel "
                       "produits), et reporter Maisonia à 2028",
                  "P1 ; P5 (coûts) ; P6 (enveloppe, run 2026) ; P7 et P8-a (faits cités) ; P9 ; classeur, onglets ARBITRAGE, "
                  "COUT_COMPLET, CALENDRIER_2027. Montants HT.", taille_titre=20)
blocs = [
    (0.5, 1.55, "Ce que nous finançons en 2027 : 1 250 k€ sur 1 300 k€", [
        "**Factures électroniques aux artisans : 140 k€.** La loi l'impose depuis le 1/9/2026.",
        "**Caisses Opaline dans les 8 magasins Valdorée : 230 k€**, au lieu de Talvo 5 (310 k€) : le contrat Paylia "
        "exige des caisses maintenues, et Talvo 3 n'est plus maintenu après le 31/12/2027.",
        "**Second site pour les serveurs d'Aix : 260 k€.** La coupure du 16/12/2025 a coûté 210 k€ de ventes.",
        "**WMS 8 en SaaS, ajouté : 200 k€.** La saturation de décembre 2025 a coûté 431 k€ de ventes.",
        "**Référentiel produits (PIM) : 420 k€.** Sans un code par produit, ni bascule de Valdorée ni Maisonia.",
        "Réserve non engagée : 50 k€. Fonctionnement ajouté : **+85 k€ en 2027, puis +190 k€ par an** (+3,9 % du run).",
    ]),
    (6.75, 1.55, "Ce que nous reportons, et jusqu'à quand", [
        "**Maisonia (380 k€) : en 2028, en ligne avant Noël 2028.** Aujourd'hui, 38 % des fiches sont refusées "
        "(5 % admis), le stock est mis à jour toutes les 4 h (15 min exigées) et l'entrepôt sature.",
        "**Fusion des fichiers fidélité (90 k€) : au T1 2028**, après avoir informé les 95 000 clients de Valdorée (RGPD).",
        "**Application des vendeurs (290 k€) et assistant d'IA (180 k€) : en 2029**, une fois le stock en temps réel "
        "et les fiches complètes.",
        "**Talvo 5 : refusé.** Opaline coûte 129 k€ de moins sur 4 ans, et ce sont les mêmes caisses partout.",
    ]),
    (0.5, 4.3, "Le risque qui reste", [
        "**La bascule de Valdorée se fait en 4 lots de 2 magasins, du 1/9 au 24/11/2027**, pas en un seul jour : "
        "l'éditeur des caisses n'équipe que deux magasins à la fois.",
        "Si les codes produits ne sont pas prêts au 15/06/2027, nous commandons la maintenance étendue de Talvo 3 "
        "(45 k€ de fonctionnement), pour rester dans le contrat Paylia.",
        "**La carte de fidélité unique arrive avec six mois de retard** sur l'objectif de 18 mois. Comet reste fragile "
        "jusqu'à sa refonte, qui reste à chiffrer.",
    ]),
    (6.75, 4.3, "Ce que nous vous demandons de voter", [
        "**1.** Les cinq projets : **1 250 k€ de construction** et **+190 k€ par an de fonctionnement**.",
        "**2.** La bascule de Valdorée **en 4 lots**, le premier à la date prévue du 1/9/2027.",
        "**3.** Trois décisions gratuites, à appliquer tout de suite : **plus aucun changement d'IBAN sans contre-appel** "
        "(une tentative est en cours, P8-b) ; **interdire de mettre des données clients dans une IA gratuite** ; "
        "**créer un comité d'architecture**.",
    ]),
]
for x, y, t, items in blocs:
    boite(s, x, y, 6.05, 0.32, t, fond=OCRE, bord=None, couleur=BLANC, taille=11.5, align=PP_ALIGN.LEFT)
    h = 2.6 if y < 3 else 2.5
    fondbloc = boite(s, x, y + 0.32, 6.05, h - 0.32, "", fond=CLAIR, bord=SABLE)
    texte(s, x + 0.05, y + 0.37, 5.95, h - 0.4, items, taille=10.5, puces=True, interligne=2)

# ====================================================================== 3. carte de l'existant
s = slide_contenu(prs, "Une seule salle à Aix fait tourner six logiciels, et cinq ruptures retardent ou cassent "
                       "l'information",
                  "P3 (carte de K. Benali) ; P2 (hébergement, sauvegarde) ; P4 E1, E5, E6 ; P5 D2, D4, D7 ; P7 (16/12/2025). "
                  "Le tableau complet des flux est en A1.", taille_titre=20)
# zones
boite(s, 1.85, 2.38, 5.5, 2.5, "", fond="FDF1EC", bord=ROUGE, epaisseur=2.25, tirets=True)
texte(s, 1.9, 4.55, 5.4, 0.25, "LE POINT DUR · la salle des serveurs du siège, à Aix. La copie est faite sur bandes, dans le même bâtiment.",
      taille=7.5, couleur=ROUGE, gras=True)
boite(s, 1.85, 5.0, 7.3, 1.78, "", fond="EEF3F8", bord=BLEU, epaisseur=1.25, tirets=True)
texte(s, 1.9, 6.5, 7.2, 0.25, "VALDORÉE · 8 magasins, serveur dans la réserve de Carpentras, copie sur un disque USB · "
      "commandes aux fournisseurs par e-mail", taille=7.5, couleur=BLEU, gras=True)
B = {}
B["excel"] = boite(s, 0.3, 1.65, 1.4, 0.5, "Excel ×14", "fiches produits", fond="FDECEA", taille=9)
B["vend"] = boite(s, 2.0, 1.65, 1.6, 0.5, "Site web", "Vendalis · SaaS", taille=9)
B["clie"] = boite(s, 3.9, 1.65, 1.5, 0.5, "Fidélité", "Clientys · SaaS", taille=9)
B["edi"] = boite(s, 5.7, 1.65, 1.6, 0.5, "EDI Transeo", "40 fournisseurs", taille=9)
B["mire"] = boite(s, 7.6, 2.7, 1.5, 0.5, "Paie, RH", "Mirelis · SaaS", taille=9)
B["ecri"] = boite(s, 7.6, 3.95, 1.5, 0.5, "Comptabilité", "Écritura · SaaS", taille=9)
B["come"] = boite(s, 2.0, 2.7, 1.5, 0.5, "Comet", "commandes web · 1 seul dév.", fond="FDECEA", taille=9)
B["wms"] = boite(s, 3.7, 2.7, 1.5, 0.5, "WMS 6", "entrepôt · sature en déc.", fond="FDECEA", taille=9)
B["erp"] = boite(s, 5.4, 2.7, 1.75, 0.5, "ERP Norvane", "achats, stocks, prix", taille=9, epaisseur=2)
B["serv"] = boite(s, 2.0, 4.05, 1.5, 0.45, "Serveur central", "des caisses", taille=9)
B["cube"] = boite(s, 3.7, 4.05, 1.5, 0.45, "Cube", "tableaux du lundi · sans resp.", fond="FDECEA", taille=9)
B["arti"] = boite(s, 5.4, 4.05, 1.75, 0.45, "Artidoc", "comptes pros · factures PDF", fond="FDECEA", taille=9)
B["opal"] = boite(s, 0.3, 3.95, 1.4, 0.55, "Caisses Opaline", "25 magasins · hors ligne 72 h", taille=9)
B["payl"] = boite(s, 0.3, 5.15, 1.4, 0.5, "Paiement", "Paylia", taille=9)
B["talv"] = boite(s, 2.0, 5.3, 1.5, 0.55, "Caisses Talvo 3", "46 caisses · pas de hors ligne", fond="FDECEA", taille=9)
B["kest"] = boite(s, 3.8, 5.3, 1.6, 0.55, "ERP Kestria", "codes produits propres", fond="FDECEA", taille=9)
B["fide"] = boite(s, 5.7, 5.3, 1.6, 0.55, "Fidélité Valdorée", "tableur + Courriela", fond="FDECEA", taille=9)
B["hora"] = boite(s, 7.6, 5.3, 1.4, 0.55, "Planning", "Horalys · hors DSI", fond="FDECEA", taille=9)
N, F, M, E = BLEU, BLEU, ROUGE, VIOLET  # API, fichier, main, EDI
fleche(s, 1.7, 1.9, 2.0, 1.9, F, tirets=True)
fleche(s, 5.6, 2.7, 3.3, 2.15, F, tirets=True, etiquette="catalogue, prix · nuit", dx=0.55, dy=-0.02, largeur_etiquette=1.25)
fleche(s, 2.4, 2.15, 2.4, 2.7, N, etiquette="commandes · API", dx=-0.62, largeur_etiquette=0.9)
fleche(s, 3.6, 1.9, 3.9, 1.9, N)
fleche(s, 3.5, 2.95, 3.7, 2.95, F, tirets=True)
fleche(s, 5.2, 2.95, 5.4, 2.95, F, tirets=True)
texte(s, 3.05, 3.2, 2.4, 0.2, "à préparer · 30 min    stock · nuit", taille=7, couleur=BLEU, align=PP_ALIGN.CENTER)
fleche(s, 2.75, 4.05, 2.75, 3.2, M, epaisseur=2, tirets=True, etiquette="stock magasins · toutes les 4 h", dx=0.05,
       dy=0.05, largeur_etiquette=1.6)
fleche(s, 3.45, 4.05, 5.4, 3.12, F, tirets=True, double=True, etiquette="prix nuit / ventes 1 h", dx=0.55, dy=0.18,
       largeur_etiquette=1.1)
fleche(s, 6.3, 2.15, 6.3, 2.7, E, double=True, etiquette="ORDERS / DESADV · EDI", dx=0.0, dy=0.0, largeur_etiquette=1.25)
fleche(s, 5.8, 3.2, 4.8, 4.05, F, tirets=True)
fleche(s, 6.6, 3.2, 6.6, 4.05, F, tirets=True, etiquette="prix", dx=0.18, largeur_etiquette=0.35)
fleche(s, 7.15, 3.05, 7.6, 4.0, F, tirets=True)
fleche(s, 8.35, 3.2, 8.35, 3.95, F, tirets=True, etiquette="paie · mois", dx=0.0, largeur_etiquette=0.7)
fleche(s, 7.15, 4.25, 7.6, 4.25, F, tirets=True)
fleche(s, 1.7, 4.25, 2.0, 4.25, N, double=True)
fleche(s, 1.0, 4.5, 1.0, 5.15, N, double=True, etiquette="montant / OK", dx=-0.05, largeur_etiquette=0.75)
fleche(s, 2.0, 5.5, 1.7, 5.45, N, double=True)
fleche(s, 3.5, 5.58, 3.8, 5.58, N, double=True)
fleche(s, 5.3, 5.3, 8.1, 4.45, M, epaisseur=2, tirets=True, etiquette="ventes · export mensuel retouché à la main",
       dx=0.75, dy=0.3, largeur_etiquette=2.2)
# ruptures
pastille(s, 1.85, 1.62, 1)
pastille(s, 3.75, 5.25, 2)
pastille(s, 5.45, 5.05, 3)
pastille(s, 2.2, 3.45, 4)
pastille(s, 9.1, 5.05, 5)
pastille(s, 7.35, 4.6, 3)
# légende
x0 = 9.45
boite(s, x0, 1.62, 3.4, 0.28, "Les flux", fond=OCRE, bord=None, couleur=BLANC, taille=10, align=PP_ALIGN.LEFT)
fleche(s, x0 + 0.05, 2.06, x0 + 0.55, 2.06, N)
texte(s, x0 + 0.6, 1.95, 2.8, 0.22, "un appel d'API, en direct", taille=8)
fleche(s, x0 + 0.05, 2.3, x0 + 0.55, 2.3, F, tirets=True)
texte(s, x0 + 0.6, 2.19, 2.8, 0.22, "un fichier : la nuit, ou à heure fixe", taille=8)
fleche(s, x0 + 0.05, 2.54, x0 + 0.55, 2.54, E)
texte(s, x0 + 0.6, 2.43, 2.8, 0.22, "EDI avec les fournisseurs", taille=8)
fleche(s, x0 + 0.05, 2.78, x0 + 0.55, 2.78, M, epaisseur=2, tirets=True)
texte(s, x0 + 0.6, 2.67, 2.8, 0.22, "à la main, ou trop tard", taille=8)
boite(s, x0, 3.0, 3.4, 0.28, "Les cinq ruptures, sur la carte", fond=OCRE, bord=None, couleur=BLANC, taille=10,
      align=PP_ALIGN.LEFT)
rup = [
    "**① Applications.** Les fiches produits passent par 14 fichiers Excel chargés la nuit, et les prix diffèrent "
    "entre le site et le magasin (P7).",
    "**② Identifications.** 9 000 produits existent sous deux codes, et les deux fichiers fidélité n'ont pas de "
    "numéro de client commun (P4 E6, P5 D8).",
    "**③ Chaîne informatique.** Les ventes de Valdorée sont retouchées à la main, ses commandes partent par "
    "e-mail, et les factures des artisans en PDF.",
    "**④ Temporelle.** Le stock des magasins arrive dans Comet toutes les 4 h : 2,5 % des commandes à retirer "
    "sont annulées (P4 E4).",
    "**⑤ Géographique.** Valdorée a son propre SI à Carpentras, avec son ERP, ses caisses et sa fidélité.",
]
texte(s, x0, 3.3, 3.4, 3.5, rup, taille=8, interligne=3)

# ====================================================================== 4. TIME
s = slide_contenu(prs, "Cinq logiciels qui font vendre sont à migrer : Comet, le WMS, Artidoc, les fiches produits "
                       "et le cube",
                  "P2 (état, satisfaction, fin de maintenance) ; P4 ; P7 (incidents, ventes perdues) ; P8-a ; P9 ; "
                  "valeur = ce que le logiciel apporte aux 4 objectifs de P1. Classeur, onglet P2_TIME ; la raison de "
                  "chaque case est en A1.", taille_titre=21)
gx, gy, cw, ch = 1.35, 1.75, 5.6, 2.45
texte(s, 0.35, gy, 0.9, ch, "Valeur haute", taille=11, gras=True, couleur=OCRE, ancre=MSO_ANCHOR.MIDDLE)
texte(s, 0.35, gy + ch + 0.05, 0.9, ch, "Valeur faible", taille=11, gras=True, couleur=OCRE, ancre=MSO_ANCHOR.MIDDLE)
texte(s, gx, 6.65, cw, 0.25, "État mauvais", taille=11, gras=True, couleur=OCRE, align=PP_ALIGN.CENTER)
texte(s, gx + cw + 0.05, 6.65, cw, 0.25, "État bon", taille=11, gras=True, couleur=OCRE, align=PP_ALIGN.CENTER)
cases = [
    (gx, gy, "MIGRER · on le remplace", "FDECEA", [
        "**Comet** : un seul développeur ; le stock arrive toutes les 4 h ; Black Friday : 140 k€ de ventes perdues.",
        "**WMS 6** : sature au-delà de 9 000 lignes par jour, 431 k€ de ventes perdues ; maintenance finie fin 2028.",
        "**Artidoc** : factures en PDF, hors la loi ; 8 % de SIREN invalides ; satisfaction 2,9.",
        "**Fiches produits (Excel ×14)** : satisfaction 1,9 ; 38 % des fiches refusées par Maisonia.",
        "**Cube des tableaux de bord** : sans Valdorée, marges fausses, plus de responsable depuis 2023.",
    ]),
    (gx + cw + 0.05, gy, "INVESTIR · on le développe", "E8F1E8", [
        "**ERP Norvane** : le socle, et l'ERP cible de Valdorée.",
        "**Caisses Opaline** : hors ligne 72 h, 0 € perdu sur 70 coupures ; satisfaction 4,1.",
        "**Site Vendalis** : il porte l'objectif de 20 % de ventes en ligne.",
        "**Clientys** : il deviendra le maître de la carte de fidélité unique.",
        "**EDI Transeo** : à étendre aux fournisseurs de Valdorée.",
    ]),
    (gx, gy + ch + 0.05, "ÉLIMINER · on l'éteint", "EEEEEE", [
        "**ERP Kestria** et **caisses Talvo 3** : remplacés par la bascule (fin 2027).",
        "**Fichier fidélité de Valdorée** : sans sauvegarde, et les désinscriptions ne sont pas prises en compte.",
        "**Horalys** (hors portefeuille) : personne n'en répond ; le planning passe dans Mirelis.",
        "**L'IA gratuite du rayon cuisine** (hors portefeuille) : on y met des données de clients.",
    ]),
    (gx + cw + 0.05, gy + ch + 0.05, "TOLÉRER · on le garde sans y dépenser", "F7F3EE", [
        "**Paiement Paylia** : certifié PCI DSS, satisfaction 4,0.",
        "**Comptabilité Écritura** : reçoit déjà les factures par la plateforme agréée.",
        "**Paie Mirelis** : satisfaction 3,7 ; son module de planning servira aux 33 magasins.",
    ]),
]
for x, y, t, f, items in cases:
    boite(s, x, y, cw, ch, "", fond=f, bord=GRIS)
    texte(s, x + 0.08, y + 0.05, cw - 0.16, 0.3, t, taille=11, gras=True, couleur=OCRE)
    texte(s, x + 0.08, y + 0.38, cw - 0.16, ch - 0.42, items, taille=8.6, puces=True, interligne=1.5)

# ====================================================================== 5. indicateurs
s = slide_contenu(prs, "85 % des ventes perdues de l'année tombent en novembre et décembre, à cause du WMS et de Comet",
                  "P7, 1 216 incidents d'octobre 2025 à septembre 2026, colonne ventes_perdues_estimees_eur (ce sont des ventes, "
                  "pas des marges) ; P8-a ; P10. Classeur, onglets INCIDENTS_SYNTHESE, INDICATEURS, P10_QUALITE ; détail en A2.",
                  taille_titre=21)
tuiles = [
    ("84,6 %", "des 934 k€ de ventes perdues de l'année tombent en novembre et décembre 2025 (790 k€).",
     "Le WMS (431 k€ de saturation) et Comet (140 k€ au Black Friday) font l'essentiel de ces pertes. "
     "La priorité est donc de passer le pic, pas d'ouvrir une nouvelle vitrine."),
    ("210 k€", "de ventes perdues en une seule coupure de courant, le 16/12/2025 : 22,5 % de l'année.",
     "Six heures sans courant ont arrêté l'ERP, Comet, le WMS, Artidoc et le cube : c'est le point dur. "
     "Nous n'avons pas de second site."),
    ("9 250 €", "de ventes perdues à chaque coupure de réseau dans un magasin Valdorée (8 coupures, 74 k€).",
     "Chez Ocrelia, 70 coupures n'ont fait perdre aucune vente : les caisses Opaline encaissent hors ligne. "
     "Les caisses Talvo 3 n'en sont pas capables."),
    ("38,2 %", "des fiches Ocrelia de P10 seraient refusées par Maisonia, qui n'en admet que 5 %.",
     "Notre mesure retrouve le test réel de Maisonia (38 %) : les fiches ne sont pas « prêtes ». "
     "Le PIM doit passer avant Maisonia."),
]
for k, (val, quoi, dit) in enumerate(tuiles):
    x = 0.5 + k * 3.1
    boite(s, x, 1.7, 2.95, 4.95, "", fond=CLAIR, bord=SABLE)
    texte(s, x + 0.1, 1.8, 2.75, 0.8, val, taille=34, gras=True, couleur=OCRE)
    texte(s, x + 0.1, 2.65, 2.75, 1.3, quoi, taille=11, gras=True)
    boite(s, x + 0.1, 4.05, 2.75, 0.02, "", fond=OCRE, bord=None)
    texte(s, x + 0.1, 4.15, 2.75, 1.5, "Ce qu'il dit", taille=9, gras=True, couleur=GRIS)
    texte(s, x + 0.1, 4.4, 2.75, 2.2, dit, taille=10)

# ====================================================================== 6. obligations
s = slide_contenu(prs, "La facture électronique nous oblige depuis le 1er septembre 2026 ; NIS2, elle, ne nous oblige pas",
                  "entreprendre.service-public.gouv.fr et economie.gouv.fr (facture électronique) ; EUR-Lex, directive (UE) 2022/2555 ; "
                  "assemblee-nationale.fr (projet de loi « résilience ») ; EUR-Lex, règlement (UE) 2016/679 ; Légifrance, "
                  "CPCE art. L34-5 et décret 2008-1354 : tous consultés le 07/12/2026. P2 L05, L11 ; P4 E1, E2, E6 ; P8-c ; P9. "
                  "Classeur, onglet OBLIGATIONS.", taille_titre=21)
data = [
    ["Obligation", "D'où elle vient, depuis quand", "Ce qu'elle impose", "Ocrelia est-elle en règle ?"],
    ["**Facture électronique**", "Loi française (CGI art. 289 bis). Depuis le 1/9/2026 pour les grandes entreprises et les ETI. "
     "Ocrelia est une ETI : 1 450 salariés.", "Émettre les factures aux entreprises par une plateforme agréée, et transmettre les données des ventes en caisse.",
     "**NON.** 6 200 factures par mois partent encore en PDF, et 8 % des SIREN sont invalides. → **D4, à financer en premier.**"],
    ["**Caisses maintenues (PCI DSS)**", "Le contrat avec Paylia, en cours.", "Des caisses maintenues, avec leurs correctifs de sécurité.",
     "Oui jusqu'au 31/12/2027. **Non ensuite pour les 46 caisses Talvo 3.** → **Caisses à changer en 2027.**"],
    ["**RGPD et prospection par e-mail**", "Règlement (UE) 2016/679, depuis le 25/5/2018 ; CPCE art. L34-5.",
     "Il dit **comment** mener un projet, sans en imposer aucun : base légale, minimisation, savoir où sont les copies.",
     "**NON sur trois points** : les 95 000 contacts n'ont accepté que Valdorée ; les désinscriptions sont ignorées ; "
     "des données clients partent dans une IA gratuite."],
]
tableau(s, 0.5, 1.6, 12.3, data, [2.1, 3.3, 3.4, 3.5], taille=9, hauteur_ligne=0.62,
        fonds={1: "FDECEA", 3: "FDECEA"})
boite(s, 0.5, 4.3, 12.3, 0.3, "Ce qu'on nous oppose à tort", fond=GRIS, bord=None, couleur=BLANC, taille=11, align=PP_ALIGN.LEFT)
data2 = [
    ["Ce qu'on nous dit", "Pourquoi c'est faux", "Ce que cela change"],
    ["« Avec NIS2, on n'a plus le choix : un plan de reprise, c'est la loi » (P4 E1, P5 D5)",
     "NIS2 est une directive. Au 07/12/2026, la France ne l'a pas encore transposée (la loi « résilience » est toujours au "
     "Parlement). Et le commerce non alimentaire ne figure pas dans ses annexes.",
     "Nous finançons D5 pour le **risque** (la coupure du 16/12/2025), pas pour la loi."],
    ["« Pour émettre, nous avions jusqu'en 2027 » (P4 E2)", "Le 1/9/2027, c'est la date des PME. Pour une ETI, c'était le 1/9/2026.",
     "D4 est **en retard** : il faut la mettre en service au plus vite (le 1/4/2027)."],
    ["« Il faut passer à Talvo 5 » (P5 D3, P9)", "C'est une offre commerciale. Ce qui est obligatoire, c'est d'avoir des caisses maintenues, pas Talvo.",
     "Nous choisissons Opaline : moins cher, et les mêmes caisses dans les 33 magasins."],
]
tableau(s, 0.5, 4.65, 12.3, data2, [3.4, 5.6, 3.3], taille=8.5, hauteur_ligne=0.5)

# ====================================================================== 7. risques
s = slide_contenu(prs, "Cinq risques sont critiques, et les deux qui coûtent le plus de ventes sont la saturation du WMS et l'arrêt de la salle d'Aix",
                  "P7 (24/11-22/12/2025 ; 16/12/2025 ; 17/06/2026) ; P2 L05, L07, L08 ; P4 E1, E3, E5, E6 ; P8-b ; P9. Classeur, onglet "
                  "RISQUES ; incidents par mois et par gravité en A2. RPO et RTO à valider avec chaque responsable métier.",
                  taille_titre=21)
texte(s, 0.5, 1.55, 6.3, 0.3, "Gravité × vraisemblance (de 1 à 4), chaque risque appuyé sur un fait", taille=10, gras=True, couleur=OCRE)
mx, my, cs = 1.2, 1.95, 1.3
for g in range(4):
    for v in range(4):
        crit = (4 - g) * (v + 1)
        f = "F4CCCC" if crit >= 12 else ("FCE5CD" if crit >= 6 else "E8F1E8")
        boite(s, mx + v * cs, my + g * 0.95, cs, 0.95, "", fond=f, bord=BLANC, epaisseur=1.5)
for v in range(4):
    texte(s, mx + v * cs, my + 3.8, cs, 0.22, str(v + 1), taille=9, align=PP_ALIGN.CENTER, couleur=GRIS)
for g in range(4):
    texte(s, mx - 0.3, my + g * 0.95, 0.25, 0.95, str(4 - g), taille=9, couleur=GRIS, ancre=MSO_ANCHOR.MIDDLE)
texte(s, mx, my + 4.0, 4 * cs, 0.22, "vraisemblance →", taille=9, couleur=GRIS, align=PP_ALIGN.CENTER)
texte(s, 0.3, my - 0.25, 0.9, 0.22, "gravité ↑", taille=9, couleur=GRIS)
risques = [  # (g, v, texte)
    (3, 4, "R1 WMS saturé : 431 k€"), (4, 3, "R2 salle d'Aix : 210 k€ en 6 h"), (4, 2, "R3 Talvo 3 hors contrat Paylia"),
    (3, 4, "R4 fraude à l'IBAN : 48,6 k€"), (3, 4, "R5 facture électronique hors la loi"), (3, 2, "R6 Comet : 1 seul dév."),
    (2, 3, "R7 Kestria : 1 jour perdu"), (3, 3, "R8 IA fantôme, RGPD"), (4, 4, "R9 bascule en un seul jour"),
]
pos = {}
for g, v, t in risques:
    k = pos.get((g, v), 0)
    pos[(g, v)] = k + 1
    boite(s, mx + (v - 1) * cs + 0.05, my + (4 - g) * 0.95 + 0.05 + k * 0.29, cs - 0.1, 0.27, t, fond=BLANC, bord=GRIS,
          taille=7, gras=False)
texte(s, 0.5, 6.25, 6.3, 0.55, "Traitements : R1, WMS 8 ; R2, D5 ; R3 et R9, Opaline en 4 lots ; R5, D4 ; R4, R6, R7 et R8, "
      "décisions gratuites (slide 15).", taille=8.5, couleur=GRIS)
texte(s, 7.0, 1.55, 5.8, 0.3, "Le RPO et le RTO que nous proposons pour les logiciels critiques", taille=10, gras=True, couleur=OCRE)
data = [
    ["Logiciel", "RPO", "RTO", "Aujourd'hui", "Pourquoi"],
    ["Caisses (serveur central)", "15 min", "4 h ; vente hors ligne 72 h", "copie de la nuit, même bâtiment", "« si les caisses tombent, on ferme »"],
    ["ERP Norvane", "15 min", "4 h", "jusqu'à 24 h perdues ; 6 h d'arrêt", "prix et stock de 33 magasins"],
    ["Comet", "15 min", "2 h en nov.-déc., 4 h sinon", "copie de la nuit", "Black Friday : 5 h, 140 k€"],
    ["WMS 8 (SaaS)", "15 min", "4 h", "au siège d'Aix", "à écrire dans le contrat"],
    ["Site Vendalis (SaaS)", "15 min", "2 h", "inconnu", "panne du 3/3/2026 : 18 k€"],
]
tableau(s, 7.0, 1.9, 5.8, data, [1.35, 0.55, 1.25, 1.35, 1.3], taille=8, hauteur_ligne=0.55)
texte(s, 7.0, 5.35, 5.8, 1.3, ["D5 tient 15 min et 4 h pour tout ce qui tourne à Aix, à condition d'**y ajouter le serveur central "
      "des caisses**, oublié dans la fiche D5. Le plan de reprise sera testé deux fois par an, la première fois en septembre 2027, avant le pic.",
      "Pour le WMS et Vendalis, qui sont en SaaS, c'est ce que nous exigeons de l'éditeur dans le contrat."], taille=9, interligne=3)

# ====================================================================== 8. quatre critères
s = slide_contenu(prs, "Passées aux quatre critères dans l'ordre, cinq demandes entrent en 2027 : deux obligations, deux "
                       "risques et une dépendance",
                  "P5 (fiches, coûts) ; P2 ; P4 E1, E4, E5, E6 ; P7 ; P8-a ; P9 ; P10. Classeur, onglets DEMANDES_4_CRITERES, "
                  "COUT_COMPLET (coût complet 2027-2030, au mois près) ; détail en A3.", taille_titre=20)
data = [
    ["Demande · construction", "1. Obligation", "2. Risque", "3. Dépendances", "4. Valeur, coût complet sur 4 ans", "Rupture corrigée", "Décision"],
    ["**D4** Factures électroniques · 140 k€", "**OUI** : la loi, depuis le 1/9/2026", "Ocrelia est hors la loi", "SIREN à corriger avant", "être en règle · 271 k€", "chaîne informatique", "**2027 · obligation**"],
    ["**D3 recadrée** Caisses Opaline · 230 k€", "**OUI** : contrat Paylia ; Talvo 3 fini le 31/12/2027", "74 k€ perdus au carnet", "condition de la bascule", "198 k€, contre 326 k€ pour Talvo 5", "applications", "**2027 · obligation**"],
    ["**D5** Second site · 260 k€", "non (NIS2 ne s'applique pas)", "**OUI** : 16/12/2025, 210 k€", "aucune", "RPO 15 min, RTO 4 h · 453 k€", "géographique (une seule salle)", "**2027 · risque**"],
    ["**Ajoutée** WMS 8 SaaS · 200 k€ (P4 E5)", "non", "**OUI** : 431 k€ en déc. 2025", "condition de D1 et de D7", "20 000 lignes par jour · 337 k€", "temporelle (stock par API)", "**2027 · risque**"],
    ["**D2** PIM · 420 k€", "non", "pas de bascule sans les codes", "**OUI** : bascule, D1, D6", "fiches complètes · 648 k€", "identifications", "**2027 · dépendance**"],
    ["**D1** Maisonia · 380 k€", "non", "suspension si plus de 2 % d'annulations", "**attend** le PIM, le WMS 8 et le stock à 15 min", "6 M€ de ventes promises, non vérifiées · 515 k€", "temporelle", "**2028**"],
    ["**D8** Fusion fidélité · 90 k€", "non (le RGPD dit comment)", "écrire sans consentement", "**attend** l'information des clients et Opaline", "95 000 contacts, dont 30 % en double · 96 k€", "identifications", "**T1 2028**"],
    ["**D7** Application vendeurs · 290 k€", "non", "faible", "**attend** le stock en temps réel (Comet)", "non chiffrée · 350 k€", "temporelle", "**2029**"],
    ["**D6** Assistant d'IA · 180 k€", "non", "données des clients chez un éditeur", "attend le PIM et la règle IA", "non chiffrée · 259 k€", "—", "**2029**"],
]
fonds = {i: "E8F1E8" for i in range(1, 6)}
tableau(s, 0.5, 1.6, 12.3, data, [2.35, 1.85, 1.75, 1.95, 1.95, 1.3, 1.15], taille=8, hauteur_ligne=0.5, fonds=fonds)
texte(s, 0.5, 6.62, 12.3, 0.25, "Le critère qui décide est le premier « OUI » dans l'ordre du cours. La valeur ne départage que des demandes "
      "sans obligation, sans risque et sans dépendance.", taille=8.5, couleur=GRIS, italique=True)

# ====================================================================== 9. arbitrage
s = slide_contenu(prs, "La sélection tient dans l'enveloppe, avec 50 k€ de réserve, et n'ajoute que 3,9 % au fonctionnement",
                  "P5 ; P4 E5 (WMS 8 : 200 k€, puis 190 k€ par an) ; P2 (coûts éteints : Talvo 3 70 k€, WMS 6 150 k€) ; P6 (enveloppe "
                  "1 300 k€, run 2026 4 900 k€) ; P9. Classeur, onglets ARBITRAGE et COUT_COMPLET ; détail en A3.", taille_titre=21)
data = [
    ["Projet retenu", "Critère", "Construction 2027", "Fonct. ajouté 2027", "Fonct. ajouté / an ensuite", "Mise en service"],
    ["Factures électroniques (D4)", "obligation", "140", "+26", "+35", "1/4/2027"],
    ["Caisses Opaline Valdorée (D3 recadrée)", "obligation", "230", "−3", "−10 (60 − 70 de Talvo 3 éteint)", "4 lots, 1/9 → 24/11"],
    ["Second site (D5)", "risque", "260", "+28", "+55", "1/7/2027"],
    ["WMS 8 SaaS (ajouté)", "risque", "200", "+17", "+40 (190 − 150 du WMS 6 éteint)", "1/8/2027"],
    ["Référentiel produits PIM (D2)", "dépendance", "420", "+18", "+70", "codes 30/6 · tout 1/10"],
    ["**TOTAL** (k€)", "", "**1 250** sur 1 300", "**+85**", "**+190** (+3,9 % du run)", ""],
]
tableau(s, 0.5, 1.6, 8.0, data, [2.6, 0.9, 1.15, 1.0, 1.45, 0.9], taille=8.5, hauteur_ligne=0.42, fonds={6: SABLE})
texte(s, 0.5, 4.65, 8.0, 0.3, "Le point faible que nous assumons", taille=11, gras=True, couleur=OCRE)
texte(s, 0.5, 4.95, 8.0, 1.8, [
    "**Maisonia attend un an.** C'est l'avis du DG (P1), et nos concurrents y sont déjà. Mais ouvrir en 2027, ce serait "
    "être suspendu dès le premier mois : 38 % de fiches refusées et 2,5 % d'annulations, pour 5 % et 2 % admis. Et ce serait "
    "ajouter des commandes en décembre à un entrepôt qui sature déjà.",
    "**La carte unique arrive au T1 2028**, six mois après l'objectif. Sans l'information des clients, la fusion serait "
    "contraire au RGPD.",
    "Hors enveloppe, nous vous le signalons : l'intégration de Valdorée (450 k€, budget du rachat) ; la maintenance étendue "
    "de Talvo 3, 45 k€ de fonctionnement, seulement si le jalon de juin glisse.",
], taille=9, puces=True, interligne=2)
boite(s, 8.8, 1.6, 4.0, 0.32, "Ce qui est reporté ou refusé", fond=GRIS, bord=None, couleur=BLANC, taille=11, align=PP_ALIGN.LEFT)
texte(s, 8.8, 1.97, 4.0, 4.8, [
    "**Maisonia (D1), 380 k€ → 2028.** Elle attend que ses conditions soient réunies (slide 11) ; ouverture avant Noël 2028.",
    "**Fusion fidélité (D8), 90 k€ → T1 2028**, après l'information et le droit de refus des 95 000 contacts (avis du DPO, P4 E6).",
    "**Application vendeurs (D7), 290 k€ → 2029**, après la refonte de Comet, qui donnera le stock en temps réel.",
    "**Assistant d'IA (D6), 180 k€ → 2029.** Sa seule raison est la valeur, et il dépend de fiches complètes.",
    "**Talvo 5, 310 k€ : refusé.** Son connecteur vers notre ERP n'est pas chiffré (P4 E6), et il coûte 326 k€ sur 4 ans, "
    "contre 198 k€ pour Opaline.",
    "**Refonte de Comet : à chiffrer en 2027.** Aucune pièce n'en donne le coût, donc nous ne la finançons pas encore.",
], taille=9, puces=True, interligne=3)

# ====================================================================== 10. calendrier 2027
s = slide_contenu(prs, "Les dates de 2027 tiennent si Valdorée bascule en quatre lots de deux magasins, de septembre à novembre",
                  "P1 et P6 (intégration de janvier à septembre, bascule le 1/9/2027) ; P4 E1 et P5 D3 (2 magasins à la fois, 4 semaines par "
                  "lot) ; P4 E3 (pointe d'avril-mai) ; P4 E5 (WMS : 6 mois, jamais en nov.-déc.) ; P5 (durées) ; P9 (31/12/2027, commande "
                  "avant le 30/06). Classeur, onglet CALENDRIER_2027 ; semaine par semaine en A4.", taille_titre=21)
x0, y0, lw, mw = 0.5, 1.65, 3.6, 0.72
mois = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
boite(s, x0 + lw + 3 * mw, y0, 2 * mw, 4.95, "", fond="F7F3EE", bord=None)
boite(s, x0 + lw + 10 * mw, y0, 2 * mw, 4.95, "", fond="F7F3EE", bord=None)
for k, m in enumerate(mois):
    texte(s, x0 + lw + k * mw, y0, mw, 0.25, m, taille=8.5, gras=True, align=PP_ALIGN.CENTER, couleur=GRIS)
rows = [  # libellé, début (mois décimal 0-12), fin, couleur, texte barre
    ("Factures électroniques (D4) · SIREN corrigés avant", 0, 3, OCRE, "→ en service le 1/4"),
    ("Second site (D5) · test du plan de reprise en sept.", 0, 6, OCRE, "→ en service le 1/7"),
    ("PIM (D2), phase 1 : reprise, correspondance des codes", 0, 6, OCRE, "codes prêts au 30/6"),
    ("PIM (D2), phase 2 : fiches complètes, flux vers le site", 6, 9, OCRE, "→ 1/10"),
    ("WMS 8 en SaaS, puis stabilisation avant le pic", 1, 7, OCRE, "→ en service le 1/8"),
    ("Intégration Valdorée : préparation (hors enveloppe)", 0, 7.5, GRIS, "fournisseurs, stocks, prix, formation"),
    ("Lot 1 · Carpentras + 1 magasin : bascule le 1/9", 7.5, 8.45, BLEU, ""),
    ("Lot 2 · bascule le 29/9", 8.45, 9.4, BLEU, ""),
    ("Lot 3 · bascule le 27/10", 9.4, 10.3, BLEU, ""),
    ("Lot 4 · bascule le 24/11, accompagnement jusqu'au 7/12", 10.3, 11.25, BLEU, ""),
    ("Kestria et Talvo 3 éteints (Talvo n'est plus maintenu après le 31/12)", 11.25, 12, "999999", ""),
]
for i, (lab, d0, d1, col, tb) in enumerate(rows):
    y = y0 + 0.32 + i * 0.4
    texte(s, x0, y, lw, 0.34, lab, taille=8.5, ancre=MSO_ANCHOR.MIDDLE)
    b = boite(s, x0 + lw + d0 * mw, y + 0.05, (d1 - d0) * mw, 0.25, tb, fond=col, bord=None, couleur=BLANC, taille=7.5,
              gras=True)
    if d1 < 7:
        b.fill.fore_color.rgb = rgb(OCRE)
s_wms = boite(s, x0 + lw + 7 * mw, y0 + 0.32 + 4 * 0.4 + 0.05, 3 * mw, 0.25, "stabilisation", fond="E8C4A8", bord=None,
              couleur=TEXTE, taille=7.5, gras=False)
# jalons
for mois_dec, lab in [(5.45, "15/6 · jalon : codes prêts ?\nsinon, Talvo 3 étendu"), (8.4, "test PRA")]:
    xx = x0 + lw + mois_dec * mw
    boite(s, xx - 0.01, y0 + 0.25, 0.03, 4.45, "", fond=ROUGE, bord=None)
texte(s, x0 + lw + 5.45 * mw + 0.05, y0 + 4.72, 1.75, 0.4, "15/6 · jalon : codes prêts ? Sinon, Talvo 3 étendu (P9)",
      taille=7.5, couleur=ROUGE, gras=True)
texte(s, x0 + lw + 8.4 * mw + 0.05, y0 + 4.72, 1.2, 0.3, "test PRA (D5)", taille=7.5, couleur=ROUGE, gras=True)
texte(s, x0 + lw + 3 * mw, y0 + 4.72, 2 * mw, 0.3, "pointe des magasins", taille=7.5, couleur=GRIS, align=PP_ALIGN.CENTER)
texte(s, x0 + lw + 10 * mw, y0 + 4.72, 2 * mw, 0.3, "pic web · gel", taille=7.5, couleur=GRIS, align=PP_ALIGN.CENTER)
texte(s, x0, y0 + 4.72, lw, 0.3, "Le lot 4 se termine le 7/12 : il reste 3 semaines de marge avant le 31/12.",
      taille=8, gras=True, couleur=OCRE)

# ====================================================================== 11. conditions d'architecture
s = slide_contenu(prs, "Maisonia, que nous reportons, ne réussira qu'avec un seul code produit, des fiches complètes et un "
                       "stock publié à chaque mouvement",
                  "P10 (500 produits par enseigne) et script rapprochement_produits.py ; classeur, onglets P10_RAPPRO et P10_QUALITE ; "
                  "P8-a (règles de Maisonia) ; P4 E4, E5, E6 ; P5 D1, D2 ; P2 L07, L08. Mesures détaillées en A5.", taille_titre=20)
for k, (titre, sous, items) in enumerate([
    ("D2 · Référentiel produits (PIM)", "retenu en 2027 : ce qu'il lui faut dans le SI", [
        "**Un seul identifiant produit, le code Ocrelia.** Le code Valdorée n'est porté que le temps de la transition.",
        "**La correspondance des codes, mesurée sur P10 :** 36,0 % des produits se reconnaissent par l'EAN ; 6,8 % par une "
        "règle écrite (marque, type, dimensions), relue à la main sur 36 cas ; 2 EAN communs sont faux ; 56,8 % des produits "
        "n'ont pas d'équivalent et seront créés. Au total, 43 % des produits sont communs : environ 9 000, comme le dit Claire Dumas.",
        "**16,4 % des produits Valdorée n'ont pas d'EAN** : il faudra les compléter auprès des marques.",
        "**Un seul maître par donnée :** le PIM pour les fiches, l'ERP pour les prix et le stock. Le PIM envoie les fiches au "
        "site et à l'ERP, ce qui remplace les 14 fichiers Excel chargés la nuit.",
    ]),
    ("D1 · Maisonia", "reportée en 2028 : ce qui doit exister avant elle", [
        "**Des fiches qui passent les règles :** moins de 5 % de refus, contre 38,2 % sur P10 (EAN, description de 50 caractères "
        "au moins, photo, poids). C'est le PIM qui le permet.",
        "**Un stock mis à jour toutes les 15 minutes au plus :** le WMS 8 publie son stock par API à chaque mouvement, et les "
        "caisses doivent publier celui des magasins sur un canal qui garde les messages, au lieu du fichier toutes les 4 h.",
        "**Moins de 2 % d'annulations sur 30 jours** (2,5 % aujourd'hui pour les commandes à retirer).",
        "**Une passerelle d'API devant nos logiciels**, et des commandes de tiers que Comet et le WMS savent traiter.",
        "**Un entrepôt qui tient le pic :** 20 000 lignes par jour avec le WMS 8, contre 9 000 aujourd'hui.",
        "**RGPD :** ne garder des clients de Maisonia que le nom et l'adresse de livraison.",
    ]),
]):
    x = 0.5 + k * 6.25
    boite(s, x, 1.6, 6.05, 0.32, titre, fond=OCRE if k == 0 else GRIS, bord=None, couleur=BLANC, taille=11.5, align=PP_ALIGN.LEFT)
    texte(s, x, 1.95, 6.05, 0.25, sous, taille=9, italique=True, couleur=GRIS)
    texte(s, x, 2.22, 6.05, 2.7, items, taille=9.2, puces=True, interligne=2)

def barre_empilee(s, x, y, w, parts, total, h=0.42):
    cx = x
    for n, lab, col in parts:
        ww = w * n / total
        boite(s, cx, y, ww, h, str(n) if ww > 0.3 else "", fond=col, bord=BLANC, couleur=BLANC, taille=9)
        cx += ww
    ly = y + h + 0.06
    lx = x
    for n, lab, col in parts:
        boite(s, lx, ly + 0.04, 0.14, 0.14, "", fond=col, bord=None)
        texte(s, lx + 0.17, ly, 1.45, 0.4, lab, taille=7.5)
        lx += 1.5


texte(s, 0.5, 4.95, 6.05, 0.3, "Mesure sur P10 : les 500 produits de Valdorée face à l'extrait Ocrelia", taille=9.5, gras=True, couleur=OCRE)
barre_empilee(s, 0.5, 5.3, 6.0, [(180, "sûr : même EAN", VERT), (2, "2 EAN faux", ROUGE),
                                  (34, "règle écrite, relue", "7FB77E"), (284, "à créer", "BBBBBB")], 500)
texte(s, 6.75, 4.95, 6.05, 0.3, "Mesure sur P10 : les 500 fiches Ocrelia face aux règles de Maisonia (P8-a)", taille=9.5, gras=True, couleur=OCRE)
for k, (lab, n, col) in enumerate([("au moins un motif de refus", 191, ROUGE), ("description de moins de 50 caractères", 83, "E59866"),
                                   ("EAN manquant", 47, "E59866"), ("aucune photo", 36, "E59866"), ("poids absent", 25, "E59866")]):
    y = 5.3 + k * 0.27
    texte(s, 6.75, y, 2.6, 0.25, lab, taille=8, ancre=MSO_ANCHOR.MIDDLE, gras=(k == 0))
    boite(s, 9.4, y + 0.03, 2.4 * n / 191, 0.2, "", fond=col, bord=None)
    texte(s, 9.45 + 2.4 * n / 191, y, 1.0, 0.25, f"{n} ({n / 5:.1f} %)".replace(".", ","), taille=8, ancre=MSO_ANCHOR.MIDDLE)

# ====================================================================== 12. carte cible
s = slide_contenu(prs, "En 2030, chaque donnée a un seul maître, et les logiciels échangent par messages plutôt que par "
                       "fichiers de nuit",
                  "Objectifs de P1 ; P2 (hébergement actuel) ; P4 E1, E5 ; P5 D1, D2, D5, D8 ; aide-mémoire § 2 (cloud), § 6 "
                  "(point central, format pivot), § 7 (un maître par donnée). Les projets et leurs années sont sur la feuille de route (slide 13).",
                  taille_titre=21)
z = [  # zone, y, logiciels (nom, sous, fond)
    ("VENDRE", 1.6, [("Caisses Opaline", "33 → 40 magasins", "E8F1E8"), ("Site Vendalis", "SaaS", "E8F1E8"),
                     ("Maisonia", "2028", "FFF2CC"), ("Appli vendeurs", "2029", "FFF2CC"), ("Assistant IA", "2029", "FFF2CC")]),
    ("SERVIR · COMMANDES ET ENTREPÔT", 3.25, [("OMS, Comet refondu", "chez un hébergeur", "FFF2CC"), ("WMS 8", "SaaS · 2027", "E8F1E8"),
                     ("EDI Transeo", "Ocrelia + Valdorée", "E8F1E8"), ("Comptes pros", "→ plateforme agréée", "E8F1E8")]),
    ("RÉFÉRENTIELS ET GESTION", 4.35, [("PIM : maître des fiches", "SaaS · 2027", "E8F1E8"), ("ERP Norvane : maître prix, stock", "chez nous + 2e site", "E8F1E8"),
                     ("Clientys : maître client", "SaaS · une carte", "E8F1E8"), ("Écritura + plateforme", "factures, e-reporting", "E8F1E8"),
                     ("Mirelis", "paie et planning 33 mag.", "E8F1E8")]),
]
for nom, y, logs in z:
    texte(s, 0.5, y, 1.3, 0.75, nom, taille=8, gras=True, couleur=OCRE, ancre=MSO_ANCHOR.MIDDLE)
    w = (7.4 - 0.1 * (len(logs) - 1)) / len(logs)
    for k, (n, so, f) in enumerate(logs):
        boite(s, 1.85 + k * (w + 0.1), y, w, 0.72, n, so, fond=f, bord=GRIS, taille=8.5, taille_sous=7.5)
boite(s, 1.85, 2.48, 7.4, 0.55, "Passerelle d'API et canal de messages, au format pivot", "stock à chaque mouvement (WMS 8, caisses) · "
      "commandes et leur statut · un seul code produit et un seul numéro de client", fond=BLEU, bord=None, couleur=BLANC, taille=9,
      taille_sous=7.5)
boite(s, 1.85, 5.25, 7.4, 0.42, "Éteints : Kestria, Talvo 3, WMS 6, les 14 fichiers Excel, le fichier fidélité de Valdorée et Courriela, Horalys",
      fond="EEEEEE", bord=None, couleur=GRIS, taille=8.5, gras=False)
texte(s, 1.85, 5.75, 7.4, 1.0, [("**Légende :** vert, en place ou construit en 2027 ; jaune, à partir de 2028. La copie continue est "
      "à Marseille (D5), à 30 km d'Aix : la salle d'Aix n'est plus le seul point.", {}),
      ("**Les objectifs de P1 qu'elle sert :** les mêmes logiciels et les mêmes prix pour 33 magasins, puis 40 ; une seule carte ; "
       "20 % de ventes en ligne ; l'offre aux artisans.", {})], taille=8.5, interligne=2)
boite(s, 9.5, 1.6, 3.3, 0.32, "Où les faire tourner, et pourquoi", fond=OCRE, bord=None, couleur=BLANC, taille=10.5, align=PP_ALIGN.LEFT)
texte(s, 9.5, 1.97, 3.3, 4.85, [
    "**WMS 8 : en SaaS.** C'est la seule version que propose l'éditeur, et elle tient 20 000 lignes par jour. Elle sort "
    "l'entrepôt de la salle d'Aix. Avant de signer, nous écrivons dans le contrat la réversibilité (nos données, leur format, "
    "le délai) et le RPO de 15 min.",
    "**PIM : en SaaS.** C'est ce que demande D2. Un logiciel du marché, à 70 k€ par an (P5), sans données personnelles. "
    "L'hébergement en Europe sera vérifié dans le contrat.",
    "**ERP Norvane : chez nous, avec une copie continue chez un hébergeur à Marseille.** C'est le socle des 33 magasins : nous "
    "le gardons sous la main. D5 suffit à le protéger (15 min, 4 h), sans tout migrer.",
    "**Comet refondu : chez l'hébergeur de D5**, à côté de la copie, pour tenir le pic. Son coût reste à chiffrer.",
], taille=8.6, puces=True, interligne=3)

# ====================================================================== 13. feuille de route
s = slide_contenu(prs, "De 2027 à 2030, chaque projet suit le précédent dont il dépend, et chaque année tient dans "
                       "l'argent prévu",
                  "P6 (1 300 k€ en 2027, environ 1 400 k€ par an à partir de 2028 : prévision de la DAF) ; P5 (coûts de construction, "
                  "prix de 2026 reconduits : hypothèse) ; P1 (objectifs 2030). Classeur, onglets FEUILLE_DE_ROUTE et COUT_COMPLET.",
                  taille_titre=21)
x0, y0, lw, cw_ = 0.5, 1.6, 3.4, 2.2
for k, an in enumerate(["2027", "2028", "2029", "2030"]):
    boite(s, x0 + lw + k * cw_, y0, cw_ - 0.05, 0.3, an, fond=OCRE, bord=None, couleur=BLANC, taille=11)
lignes_fr = [
    ("Intégration de Valdorée, 4 lots (hors enveloppe)", "obligation", 0, 1, GRIS, "450 k€, budget du rachat"),
    ("Factures électroniques (D4)", "obligation", 0, 0.3, OCRE, "140"),
    ("Caisses Opaline Valdorée (D3r)", "obligation", 0.6, 1, OCRE, "230"),
    ("Second site (D5)", "risque", 0, 0.55, OCRE, "260"),
    ("WMS 8 SaaS", "risque", 0.1, 0.65, OCRE, "200"),
    ("PIM (D2)", "dépendance", 0, 0.8, OCRE, "420"),
    ("Fusion fidélité (D8)", "dépendance", 1, 1.2, BLEU, "90"),
    ("Maisonia (D1), avant Noël", "dépendance", 1, 1.8, BLEU, "380"),
    ("Refonte de Comet, à chiffrer en 2027", "risque", 1, 2, "BBBBBB", "à chiffrer"),
    ("Application vendeurs (D7)", "dépendance", 2, 2.7, BLEU, "290"),
    ("Assistant d'IA (D6)", "valeur", 2, 2.45, BLEU, "180"),
    ("Remplacer Artidoc, nouveau cube, ouvertures de magasins", "valeur", 2.5, 4, "BBBBBB", "études, à chiffrer"),
]
for i, (lab, crit, a0, a1, col, mt) in enumerate(lignes_fr):
    y = y0 + 0.38 + i * 0.33
    texte(s, x0, y, lw - 0.95, 0.3, lab, taille=8.5, ancre=MSO_ANCHOR.MIDDLE)
    texte(s, x0 + lw - 0.95, y, 0.9, 0.3, crit, taille=7.5, couleur=GRIS, ancre=MSO_ANCHOR.MIDDLE, italique=True)
    boite(s, x0 + lw + a0 * cw_, y + 0.04, max((a1 - a0) * cw_ - 0.05, 0.4), 0.24, mt, fond=col, bord=None, couleur=BLANC,
          taille=7.5)
yb = y0 + 0.38 + len(lignes_fr) * 0.33 + 0.08
texte(s, x0, yb, lw, 0.3, "Construction / argent prévu (k€)", taille=9, gras=True, ancre=MSO_ANCHOR.MIDDLE)
for k, (c, b) in enumerate([("1 250", "1 300"), ("470", "1 400"), ("470", "1 400"), ("0", "1 400")]):
    boite(s, x0 + lw + k * cw_, yb, cw_ - 0.05, 0.3, f"{c} / {b}", fond=SABLE, bord=None, taille=9.5)
texte(s, x0, yb + 0.35, 12.3, 0.5, "Ce qui reste de 2028 à 2030 (930, 930 et 1 400 k€) servira aux projets à chiffrer : la refonte de "
      "Comet, le remplacement d'Artidoc, le cube, et les caisses des 7 nouveaux magasins pour atteindre 40 en 2030. Aucune pièce ne "
      "les chiffre : nous ne les finançons donc pas encore.", taille=8.5, couleur=GRIS)

# ====================================================================== 14. suivi
s = slide_contenu(prs, "Chaque projet de 2027 a un chiffre qui dira, fin 2027, s'il a tenu sa promesse",
                  "Valeurs de départ : P7 (ventes perdues, arrêts), P8-a (38 % de refus), P8-c et P2 L11 (factures PDF, SIREN), P4 E5 "
                  "(lignes par jour), P10 (codes). Classeur, onglets FEUILLE_DE_ROUTE et INDICATEURS.", taille_titre=21)
data = [
    ["Projet 2027", "Le chiffre de réussite (le bénéfice)", "Aujourd'hui", "Cible, et quand", "Qui le mesure"],
    ["Factures électroniques (D4)", "Part des factures aux artisans émises par la plateforme ; taux de rejet", "0 % ; 8 % de SIREN invalides", "100 %, moins de 1 % de rejets, dès avril 2027", "DAF"],
    ["Caisses Opaline (D3 recadrée)", "Ventes perdues au carnet papier lors des coupures de réseau à Valdorée", "74 k€ en 7 mois (8 coupures)", "0 € en 2028 ; les 8 magasins sur Opaline au 7/12/2027", "Directeur des magasins"],
    ["Second site (D5)", "Résultat du test du plan de reprise : temps de redémarrage, saisie perdue", "6 h d'arrêt ; jusqu'à 24 h perdues", "4 h au plus, 15 min au plus, au test de septembre 2027", "DSI, devant le comité"],
    ["WMS 8 SaaS", "Vagues en erreur et ventes perdues à l'entrepôt en décembre", "11 arrêts, 431 k€ (nov.-déc. 2025)", "0 arrêt à 12 000 lignes par jour, en décembre 2027", "Responsable de l'entrepôt"],
    ["Référentiel produits (D2)", "Produits Valdorée avec un code Ocrelia ; refus au nouveau test Maisonia", "36 % reconnus par l'EAN ; 38 % refusés", "100 % au 30/06/2027 ; moins de 5 % au T4 2027", "Directeur de l'offre"],
]
tableau(s, 0.5, 1.65, 12.3, data, [2.3, 3.4, 2.3, 2.6, 1.7], taille=9, hauteur_ligne=0.62, gras_col0=True)
texte(s, 0.5, 5.6, 12.3, 1.1, [
    "**Trois chiffres par projet, chaque trimestre au comité stratégique :** le jalon (sommes-nous à l'heure ?), le budget (combien "
    "a-t-on dépensé ?) et le bénéfice ci-dessus. Seul le bénéfice dit si le projet sert.",
    "**Pour la route jusqu'en 2030 :** la part des ventes en ligne (11 % → 20 %) et celle des artisans (14 % → 20 %), chaque année (P1).",
], taille=9.5, puces=True, interligne=3)

# ====================================================================== 15. gouvernance
s = slide_contenu(prs, "Sept décisions qui ne coûtent rien ferment des risques dès le 15 décembre",
                  "P8-b (domaine de l'expéditeur) ; P4 E1, E2, E3, E6 ; P2 (colonne responsable, L07, L13) ; P6 (RUN_2026) ; P7 (cube, "
                  "Horalys, désinscriptions) ; aide-mémoire § 4 (comités) et § 7 (champ sensible). Classeur, onglet GOUVERNANCE.",
                  taille_titre=21)
data = [
    ["Décision", "Qui en répond", "Quand", "Sur quelle pièce"],
    ["**Plus aucun changement d'IBAN sur un simple e-mail :** contre-appel au numéro déjà connu, saisie par la comptabilité, "
     "validation par la DAF. **Bloquer la demande de « Bois du Calavon »**, venue d'un faux domaine (-fr.com).", "DAF", "15/12/2026",
     "P8-b ; P4 E2"],
    ["**Interdire de mettre des données clients dans une IA gratuite.** Tout usage de l'IA passe par le comité d'architecture.", "DG, sur avis du DPO",
     "15/12/2026", "P4 E3"],
    ["**Créer le comité d'architecture.** Il fixe un seul maître par donnée (le PIM pour les fiches, l'ERP pour les prix et le stock, "
     "Clientys pour le client) et un seul code produit, et il délivre le permis de construire de D1.", "DG ; la DSI en est le secrétaire",
     "janvier 2027", "P5 D2 ; P4 E6"],
    ["**Informer les 95 000 contacts de Valdorée** et leur laisser le droit de refuser avant D8 ; garder le choix le plus restrictif.",
     "Directeur marketing, avec le DPO", "T1-T3 2027", "P4 E6 ; P7"],
    ["**Sortir les bandes du siège chaque semaine** et le disque USB de Carpentras chaque nuit, jusqu'à D5 et la bascule.",
     "DSI", "janvier 2027", "P4 E1, E6"],
    ["**Nommer un responsable pour les logiciels orphelins :** le cube (DAF) et Horalys (DRH, puis le planning passe dans Mirelis) ; "
     "un binôme pour Comet.", "DAF, DRH, DSI", "janvier 2027", "P4 E1, E2, E3 ; P2"],
    ["**Tout logiciel payé passe au portefeuille de la DSI**, et nous expliquons les 102 k€ que le portefeuille ne trace pas (4,9 %).",
     "DSI et DAF", "T1 2027", "P2 ; P6"],
]
tableau(s, 0.5, 1.55, 12.3, data, [7.9, 1.9, 1.1, 1.4], taille=8.6, hauteur_ligne=0.5)
texte(s, 0.5, 5.75, 12.3, 1.05, ["**Qui répond de chaque logiciel :** son responsable métier, tel que le nomme P2 (par exemple la DAF pour l'ERP et Artidoc). "
      "Il en manquait deux : le cube (DAF) et Horalys (DRH) ; Comet a une responsable, mais un seul développeur. Les nouveaux logiciels ont aussi le leur : "
      "le PIM (directeur de l'offre) et le WMS 8 (responsable de l'entrepôt).",
      "**Qui décide :** le comité de direction gouverne (il choisit les projets et les règles, et surveille le bénéfice) ; la DSI gère "
      "(elle construit et fait tourner). Le comité des changements gèle le web et l'entrepôt en novembre et décembre."], taille=9, interligne=3)

prs.save(SORTIE)
print("dossier écrit :", SORTIE, len(prs.slides._sldIdLst), "slides")
