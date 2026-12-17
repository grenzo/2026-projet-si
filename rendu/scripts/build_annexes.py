"""Construit les annexes A1 à A6 (un seul fichier) à partir du classeur recalculé.

Usage : python build_annexes.py <theme.pptx> <classeur.xlsx> <sortie.pptx>
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openpyxl  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402
from pptx_outils import *  # noqa: E402,F401,F403

THEME, CLASSEUR, SORTIE = sys.argv[1:4]
wb = openpyxl.load_workbook(CLASSEUR, data_only=True)
prs = nouvelle_presentation(THEME)


def k(v, nd=0):
    if v is None or v == "":
        return ""
    if isinstance(v, (int, float)):
        s = f"{v:,.{nd}f}".replace(",", " ").replace(".", ",")
        return s
    return str(v)


def intercalaire(titre, sous):
    s = prs.slides.add_slide(layout(prs, "OCRELIA_INTERCALAIRE"))
    for ph in s.placeholders:
        if ph.placeholder_format.idx == 101:
            ph.text = titre
        if ph.placeholder_format.idx == 102:
            ph.text = sous


def pages_tableau(titre, sources, entete, rows, largeurs, par_page, taille=7.5, h=0.27, note=None):
    for p in range(0, len(rows), par_page):
        n = p // par_page + 1
        tot = (len(rows) - 1) // par_page + 1
        s = slide_contenu(prs, titre + (f" ({n}/{tot})" if tot > 1 else ""), sources, taille_titre=18)
        tableau(s, 0.5, 1.45, 12.3, [entete] + rows[p:p + par_page], largeurs, taille=taille, hauteur_ligne=h)
        if note and n == tot:
            texte(s, 0.5, 6.45, 12.3, 0.4, note, taille=8, couleur=GRIS, italique=True)
    return s


# ---------------------------------------------------------------- page de garde
s = prs.slides.add_slide(layout(prs, "OCRELIA_COUVERTURE"))
for ph in s.placeholders:
    if ph.placeholder_format.idx == 103:
        ph.text = "Ocrelia · les annexes du dossier"
    if ph.placeholder_format.idx == 104:
        ph.text = ("A1 Le portefeuille, la grille TIME et les flux · A2 Les incidents et les indicateurs · A3 Le coût complet et "
                   "l'arbitrage · A4 Le calendrier 2027 · A5 Les mesures sur P10 et le journal des contradictions · A6 Les sources\n"
                   "Felipe, Alex, Enzo · décembre 2026")

# ================================================================= A1
intercalaire("A1 · Le portefeuille, la grille TIME et les flux", "La preuve des slides 3 et 4")
ws = wb["P2_TIME"]
rows = []
for r in ws.iter_rows(min_row=5, values_only=True):
    if not r[0] or not str(r[0])[:1] in "LH" or len(str(r[0])) > 3:
        continue
    rows.append([r[0], r[1], r[6] or "", k(r[10]) if r[10] is not None else "—", r[11] or "aucun", r[14], r[15], f"**{r[16]}**", r[17]])
pages_tableau("A1 · La grille TIME : chaque case et sa raison", "P2 (portefeuille.csv) ; H1-H3 : P3, P4 E2, E3, P7. Classeur, onglet P2_TIME.",
              ["id", "Logiciel", "Où il tourne", "k€/an", "Responsable (P2)", "Valeur", "État", "Case", "Raison"], rows,
              [0.4, 1.6, 1.5, 0.5, 1.4, 0.6, 0.65, 0.75, 4.9], 9, taille=7, h=0.5,
              note="Valeur : ce que le logiciel apporte aux quatre objectifs de P1 (intégrer Valdorée, 20 % en ligne, 20 % artisans, "
                   "40 magasins). État : maintenance, fiabilité (P7), satisfaction (P2), capacité. Coût P2 total : 1 998 k€, contre 2 100 k€ en "
                   "comptabilité (P6) : 102 k€ (4,9 %) non tracés.")
flux = [
    ["Excel ×14 (fiches)", "Vendalis", "fiches produits", "fichier", "chaque nuit", "applications"],
    ["ERP Norvane", "Vendalis", "catalogue et prix", "fichier", "chaque nuit", "temporelle"],
    ["Vendalis", "Comet", "commandes web", "appel d'API", "en direct", ""],
    ["Vendalis", "Clientys", "clients", "appel d'API", "en direct", ""],
    ["Comet", "WMS 6", "commandes à préparer", "fichier", "toutes les 30 min", "temporelle"],
    ["WMS 6", "ERP Norvane", "stock de l'entrepôt", "fichier", "chaque nuit", "temporelle"],
    ["Serveur central des caisses", "Comet", "stock des magasins", "fichier", "toutes les 4 h", "temporelle (2,5 % de retraits annulés)"],
    ["ERP Norvane ↔ serveur central", "les deux", "prix / ventes", "fichier", "nuit / toutes les heures", ""],
    ["Serveur central des caisses", "Clientys", "points de fidélité", "fichier", "chaque nuit", "temporelle"],
    ["Caisses Opaline ↔ Paylia", "les deux", "montant / accord", "appel", "en direct", ""],
    ["ERP Norvane", "Cube", "chiffres du lundi", "fichier", "chaque nuit", "applications (sans Valdorée)"],
    ["ERP Norvane", "Artidoc", "prix", "fichier", "?", ""],
    ["Artidoc", "Écritura", "factures des artisans", "fichier", "chaque mois", ""],
    ["Artidoc", "6 200 artisans", "factures", "PDF par e-mail", "chaque mois", "chaîne informatique ; hors la loi depuis le 1/9/2026"],
    ["ERP Norvane ↔ Transeo ↔ 40 fournisseurs", "les deux", "ORDERS, DESADV", "EDI", "à chaque commande", "chaîne (DESADV manquants ressaisis, P7)"],
    ["ERP Norvane", "Écritura", "achats", "fichier", "chaque nuit", ""],
    ["Mirelis", "Écritura", "paie", "fichier", "chaque mois", ""],
    ["Fournisseurs", "Écritura", "factures fournisseurs", "plateforme agréée", "à chaque facture", ""],
    ["Kestria", "Écritura", "ventes de Valdorée", "export retouché à la main", "chaque mois", "chaîne informatique"],
    ["Kestria", "fournisseurs de Valdorée", "commandes", "e-mail", "à chaque commande", "chaîne informatique"],
    ["Talvo 3 ↔ Kestria", "les deux", "prix, ventes", "serveur de caisse du magasin", "?", "identifications (codes Valdorée)"],
    ["Tableur fidélité", "Courriela", "contacts", "à la main", "à chaque campagne", "identifications ; RGPD"],
]
pages_tableau("A1 · Le tableau des flux de l'existant", "P3 (carte) ; P2 (notes) ; P4 E1, E4, E6 ; P5 D2, D4, D8 ; P7. « ? » : rythme que "
              "les pièces ne donnent pas.", ["D'où", "Vers", "Ce qui passe", "Comment", "Rythme", "Rupture"], flux,
              [2.7, 1.9, 1.8, 1.9, 1.6, 2.4], 22, taille=7.5, h=0.215)

# ================================================================= A2
intercalaire("A2 · Les incidents et les indicateurs", "La preuve des slides 5 et 7")
ws = wb["INCIDENTS_SYNTHESE"]
rows = []
for r in ws.iter_rows(min_row=5, max_row=23, values_only=True):
    rows.append([r[0], k(r[1]), k(r[2]), k(r[3]), k(r[4]), k(r[5]), (k(r[6] * 100, 1) + " %") if isinstance(r[6], float) else ""])
s = pages_tableau("A2 · Les incidents de P7 par logiciel, d'octobre 2025 à septembre 2026", "P7 (incidents-2025-2026.csv, 1 216 lignes). "
                  "Classeur, onglet INCIDENTS_SYNTHESE (NB.SI.ENS, SOMME.SI.ENS).",
                  ["Logiciel", "Incidents", "Gravité 1", "Gravité 2", "Minutes d'arrêt", "Ventes perdues (€)", "Part"], rows,
                  [4.0, 1.2, 1.2, 1.2, 1.5, 1.8, 1.4], 20, taille=8, h=0.25,
                  note="Les minutes d'arrêt d'une même panne se recoupent entre logiciels ; les ventes perdues s'additionnent (P7, A_LIRE). "
                       "Ventes perdues : des ventes, pas des marges.")
# par mois
hdr = [c.value for c in ws[27]]
mrows = []
for r in ws.iter_rows(min_row=28, max_row=46, values_only=True):
    if r[0] and (r[-1] or 0) > 0:
        mrows.append([r[0]] + [k(v / 1000, 0) if v else "" for v in r[1:]])
mois = [str(h)[2:] for h in hdr[1:13]] + ["total"]
pages_tableau("A2 · Les ventes perdues par mois (k€) : novembre et décembre font 84,6 % de l'année", "P7 ; classeur, onglet "
              "INCIDENTS_SYNTHESE (deuxième tableau).", ["Logiciel"] + mois, mrows, [2.6] + [0.71] * 12 + [0.9], 12, taille=8, h=0.3)
g1 = [
    ["24/11 → 22/12/2025", "WMS 6 (11 fois)", "vague en erreur au-delà de 9 000 lignes", "150 à 420", "431 000"],
    ["28/11/2025", "Comet", "Black Friday : Comet saturé, commandes bloquées", "300", "140 000"],
    ["16/12/2025", "Comet, WMS, Artidoc, ERP, cube", "coupure de courant au siège", "360", "210 000"],
    ["03/03/2026", "Vendalis", "site inaccessible (panne chez l'éditeur)", "110", "18 000"],
    ["11/04/2026", "Paylia", "paiement par carte impossible dans les 33 magasins", "45", "22 000"],
    ["21/03 → 12/09/2026", "Caisses Valdorée (8 fois)", "réseau coupé : carnet papier, clients partis", "60 à 240", "74 000"],
    ["17/06/2026", "Kestria", "disque en panne ; une journée de saisie perdue", "960", "0"],
]
s = slide_contenu(prs, "A2 · Les arrêts de gravité 1, et le calcul des indicateurs", "P7, filtre gravite = 1 et colonne description ; "
                  "classeur, onglets INCIDENTS_SYNTHESE (faits isolés) et INDICATEURS.", taille_titre=18)
tableau(s, 0.5, 1.45, 12.3, [["Date", "Logiciel", "Ce qui s'est passé", "Minutes", "Ventes perdues (€)"]] + g1, [1.8, 2.6, 5.0, 1.2, 1.7],
        taille=8, h=0.27)
ws = wb["INDICATEURS"]
ind = [["Indicateur", "Valeur", "Comparé à", "Calcul"]]
for r in ws.iter_rows(min_row=5, max_row=14, values_only=True):
    v = r[1]
    if isinstance(v, float) and v < 1:
        vs = k(v * 100, 1) + " %"
    else:
        vs = k(v)
    ind.append([r[0], vs, r[2] or "", r[4] or ""])
tableau(s, 0.5, 3.75, 12.3, ind, [5.4, 1.0, 3.2, 2.7], taille=7.5, hauteur_ligne=0.255)

# ================================================================= A3
intercalaire("A3 · Le coût complet et l'arbitrage", "La preuve des slides 8, 9 et 13")
ws = wb["COUT_COMPLET"]
rows = []
for r in ws.iter_rows(min_row=5, max_row=15, values_only=True):
    rows.append([r[0], k(r[2]), k(r[3]), k(r[4]), r[6].strftime("%d/%m/%Y") if hasattr(r[6], "strftime") else "", k(r[8], 1), k(r[9], 1),
                 k(r[10], 1), k(r[11], 1), f"**{k(r[12], 1)}**"])
s = pages_tableau("A3 · Le coût complet sur quatre ans, demande par demande (k€)", "P5 (construction, fonctionnement, durée) ; P2 "
                  "(coûts éteints) ; P4 E5 (WMS 8) ; P9 (Talvo). Classeur, onglet COUT_COMPLET.",
                  ["Projet", "Constr.", "Fonct./an", "Éteint/an", "En service", "2027", "2028", "2029", "2030", "4 ans"], rows,
                  [3.7, 0.8, 0.85, 0.85, 1.1, 0.95, 0.95, 0.95, 0.95, 1.2], 12, taille=8, h=0.33,
                  note="Chaque année = construction l'année où on la paie + mois en service × (fonctionnement − éteint) / 12 (règle 4). Contrôle "
                       "sur l'exemple du sujet : 139 k€. Dates : début en janvier de l'année de construction + durée de P5 ; Opaline : milieu des 4 lots "
                       "(QUESTIONS) ; WMS 8 : de février à juillet, hors pic.")
ws = wb["ARBITRAGE"]
arb = [["Projet", "Critère", "Retenu", "Constr. 2027", "Fonct. ajouté 2027", "Fonct. ajouté / an", "Coût complet 4 ans"]]
for r in ws.iter_rows(min_row=5, max_row=14, values_only=True):
    arb.append([r[0], r[1] or "", "" if r[2] is None else ("oui" if r[2] else "non"), k(r[3]), k(r[4], 1), k(r[5]), k(r[6], 1)])
s = slide_contenu(prs, "A3 · L'arbitrage : 1 250 k€ sur 1 300 k€, et la feuille de route dans l'argent prévu", "Classeur, onglets "
                  "ARBITRAGE et FEUILLE_DE_ROUTE ; P6 (1 300 k€ en 2027, ~1 400 k€ par an ensuite ; run 2026 : 4 900 k€).", taille_titre=18)
tableau(s, 0.5, 1.45, 12.3, arb, [3.9, 1.3, 0.9, 1.3, 1.6, 1.6, 1.7], taille=8, hauteur_ligne=0.27, fonds={10: SABLE})
ws = wb["FEUILLE_DE_ROUTE"]
fr = [["Projet", "Critère", "2027", "2028", "2029", "2030"]]
for r in ws.iter_rows(min_row=5, max_row=15, values_only=True):
    fr.append([r[0], r[1], k(r[2]) if r[2] else "", k(r[3]) if r[3] else "", k(r[4]) if r[4] else "", k(r[5]) if r[5] else ""])
for rr in ws.iter_rows(min_row=17, max_row=19, values_only=True):
    fr.append([f"**{rr[0]}**", "", k(rr[2]), k(rr[3]), k(rr[4]), k(rr[5])])
s = slide_contenu(prs, "A3 · La feuille de route 2027-2030 tient dans l'argent prévu chaque année (k€)", "Classeur, onglet FEUILLE_DE_ROUTE ; P5 ; P6 ; "
                  "prix de construction de 2026 reconduits (hypothèse).", taille_titre=18)
tableau(s, 0.5, 1.45, 12.3, fr, [5.4, 1.5, 1.35, 1.35, 1.35, 1.35], taille=8.5, hauteur_ligne=0.32, fonds={12: SABLE, 13: SABLE, 14: SABLE})

# ================================================================= A4
intercalaire("A4 · Le calendrier 2027, semaine par semaine", "La preuve de la slide 10")
s = slide_contenu(prs, "A4 · Le calendrier 2027, semaine par semaine", "P1, P6 (bascule, intégration) ; P4 E1, P5 D3 (lots Opaline) ; P4 E3 "
                  "(pointe) ; P4 E5 (WMS) ; P5 (durées) ; P9 (31/12/2027 ; commande avant le 30/06). Classeur, onglet CALENDRIER_2027.",
                  taille_titre=18)
ws = wb["CALENDRIER_2027"]
semaines = [c.value for c in ws[4]][1:53]
x0, y0, lw, cw = 0.5, 1.45, 3.55, (12.8 - 4.05) / 52
for j, sem in enumerate(semaines):
    if j % 2 == 0:
        texte(s, x0 + lw + j * cw - 0.05, y0, 0.4, 0.2, sem, taille=5.5, couleur=GRIS)
for i, r in enumerate(ws.iter_rows(min_row=5, max_row=21)):
    y = y0 + 0.28 + i * 0.27
    texte(s, x0, y, lw, 0.28, r[0].value, taille=7, ancre=MSO_ANCHOR.MIDDLE)
    for j, c in enumerate(r[1:53]):
        col = c.fill.fgColor.rgb if c.fill and c.fill.fill_type == "solid" else None
        if col and col not in ("00000000",):
            boite(s, x0 + lw + j * cw, y + 0.04, cw, 0.2, "", fond=str(col)[-6:], bord=BLANC, epaisseur=0.25)
for j in range(53):
    if j % 4 == 0:
        boite(s, x0 + lw + j * cw, y0 + 0.25, 0.005, 17 * 0.27, "", fond=GRIS_CLAIR, bord=None)
texte(s, 0.5, 6.42, 12.3, 0.45, "Ce qui ne bouge pas : la date du 1/9 pour le premier lot (P1) ; le 31/12/2027, fin de Talvo 3 (P9) ; aucun "
      "changement sur le WMS en novembre et décembre (P4 E5). Le lot 4 finit le 7/12 : il reste 3 semaines de marge. Si la phase 1 du PIM "
      "glisse au-delà du 15/06, la maintenance étendue de Talvo 3 (45 k€, à commander avant le 30/06) couvre jusqu'au 30/06/2028.",
      taille=8, couleur=GRIS)

# ================================================================= A5
intercalaire("A5 · Les mesures sur P10, et le journal des contradictions", "La preuve des slides 11 et de nos arbitrages")
ws = wb["P10_RAPPRO"]
synth = [["Niveau", "Produits", "Part", "Extrapolé à 21 000"]]
for r in ws.iter_rows(min_row=5, max_row=10, min_col=9, max_col=12, values_only=True):
    synth.append([r[0], k(r[1]), (k(r[2] * 100, 1) + " %") if isinstance(r[2], float) else "", k(r[3])])
s = slide_contenu(prs, "A5 · Le rapprochement des produits : 43 % communs, mais un sur trois seulement se reconnaît sans effort",
                  "P10 (produits-valdoree-extrait.csv, produits-ocrelia-extrait.csv) ; script rapprochement_produits.py ; classeur, onglets "
                  "P10_RAPPRO et P10_QUALITE ; P8-a ; P4 E6.", taille_titre=18)
tableau(s, 0.5, 1.45, 5.6, synth, [2.0, 1.0, 1.0, 1.6], taille=8.5, hauteur_ligne=0.3)
texte(s, 0.5, 3.75, 5.6, 2.6, [
    "**Méthode (script).** 1. Même EAN et même description (marque, type, dimensions, variante) : sûr. 2. Même EAN mais une autre description : "
    "EAN faux, relu par une personne. 3. Pas d'EAN commun, mais marque, type et valeurs identiques, un seul candidat : probable, par une règle "
    "écrite. 5. Sinon : pas d'équivalent dans l'extrait, produit à créer.",
    "**Échantillon relu à la main :** les 34 « probables » et les 2 conflits, soit 36 cas. Les 34 sont justes ; les 2 conflits sont des EAN faux "
    "(un stratifié face à un aggloméré, une ampoule face à une vis).",
    "**Ce qu'on en tire :** ≈ 9 000 produits communs et 16,4 % sans EAN, comme le dit Claire Dumas (9 000 ; 15 %). Mais la correspondance "
    "demande une règle écrite et une relecture humaine (la fiche d'or), et 57 % des produits Valdorée sont à créer dans l'ERP avant la bascule.",
], taille=8, puces=True, interligne=2)
ws2 = wb["P10_QUALITE"]
qual = None
for r in ws2.iter_rows(min_row=500, values_only=True):
    if r[2] == "Total":
        qual = r
q = [["Règle de Maisonia (P8-a)", "Fiches Ocrelia (P10)", "Part"],
     ["EAN manquant", k(qual[6]), k(qual[6] / 5, 1) + " %"], ["Description de moins de 50 caractères", k(qual[7]), k(qual[7] / 5, 1) + " %"],
     ["Aucune photo", k(qual[8]), k(qual[8] / 5, 1) + " %"], ["Poids absent", k(qual[9]), k(qual[9] / 5, 1) + " %"],
     ["**Au moins un motif : fiche refusée**", f"**{k(qual[10])}**", f"**{k(qual[10] / 5, 1)} %**"],
     ["Test réel de Maisonia (P8-a)", "456 / 1 200", "38,0 %"], ["Seuil pour ouvrir la boutique", "", "5 %"]]
tableau(s, 6.5, 1.45, 6.3, q, [3.4, 1.6, 1.3], taille=8.5, hauteur_ligne=0.3)
# liste des 36 cas relus
ws = wb["P10_RAPPRO"]
cas = []
for r in ws.iter_rows(min_row=5, max_row=504, values_only=True):
    if r[4] in ("2 conflit", "3 probable"):
        cas.append([r[0], r[2], r[3], r[4], r[5], r[6]])
pages_tableau("A5 · L'échantillon relu à la main : les 36 rapprochements qui ne tiennent pas à l'EAN seul", "P10 ; script "
              "rapprochement_produits.py ; classeur, onglet P10_RAPPRO (colonnes A à G).",
              ["Réf. Valdorée", "Désignation Valdorée", "Marque", "Niveau", "Code Ocrelia", "Motif"], cas,
              [1.2, 3.0, 1.1, 1.0, 1.1, 4.9], 18, taille=7.5, h=0.255)
ws = wb["JOURNAL_CONTRADICTIONS"]
jr = []
for r in ws.iter_rows(min_row=5, values_only=True):
    if r[0]:
        jr.append([str(r[0]), r[1], r[2], r[3], r[5]])
pages_tableau("A5 · Le journal des contradictions tranchées", "Toutes les pièces ; classeur, onglet JOURNAL_CONTRADICTIONS (avec la "
              "colonne « ce qu'il faut vérifier »).", ["n°", "Le fait", "La pièce qui le dit", "La pièce qui dit autre chose", "Ce que nous avons tranché, et pourquoi"],
              jr, [0.35, 2.3, 1.5, 3.9, 4.25], 6, taille=7.3, h=0.7)

# ================================================================= A6
intercalaire("A6 · Les sources", "Les pièces, les sources extérieures avec leur date de consultation, le classeur")
s = prs.slides.add_slide(layout(prs, "OCRELIA_SOURCES"))
for ph in s.placeholders:
    if ph.placeholder_format.idx == 101:
        ph.text = "A6 · Les sources"
    if ph.placeholder_format.idx == 102:
        ph._element.getparent().remove(ph._element)
pieces = [
    "**P1** Lettre de mission du DG, 19/10/2026 (pieces/P1-lettre-de-mission.pdf)",
    "**P2** Portefeuille de la DSI, 15/10/2026 (donnees/Ocrelia-portefeuille.xlsx, portefeuille.csv)",
    "**P3** Carte du SI au tableau, oct. 2026 (pieces/P3-carte-au-tableau.jpg)",
    "**P4** Six comptes rendus d'entretien, 9/10/2026 (pieces/P4-comptes-rendus-entretiens.pdf) : E1 K. Benali (DSI), E2 S. Marchetti (DAF), "
    "E3 J.-M. Roux (magasins), E4 L. Vidal (e-commerce), E5 S. Haddad (entrepôt), E6 C. Dumas (intégration)",
    "**P5** Huit fiches de demande D1 à D8, avec l'avis de la DSI (pieces/P5-fiches-de-demande.pdf)",
    "**P6** Budget du SI, 15/10/2026 : RUN_2026, PROJETS_2026, ENVELOPPE_2027 (donnees/Ocrelia-budget-SI.xlsx)",
    "**P7** Incidents d'oct. 2025 à sept. 2026, 1 216 lignes (donnees/incidents-2025-2026.csv)",
    "**P8** E-mails : a) Maisonia, 14/10/2026 ; b) coordonnées bancaires, 20/10/2026 ; c) facture électronique, 12/10/2026",
    "**P9** Lettre de Talvo Solutions, 3/7/2026 (pieces/P9-lettre-editeur-caisses-scan.pdf)",
    "**P10** Extraits de 500 produits par enseigne (donnees/produits-ocrelia-extrait.csv, produits-valdoree-extrait.csv)",
    "Sujet : README.md, AIDE-MEMOIRE.md, LIRE-LES-PIECES.md, QUESTIONS.md",
]
ext = [
    "**Facture électronique** : entreprendre.service-public.gouv.fr/vosdroits/F39785 ; economie.gouv.fr, « Tout savoir sur la facturation "
    "électronique pour les entreprises » ; impots.gouv.fr, FAQ « Je découvre la facturation électronique » ; Légifrance, CGI art. 289 bis "
    "(consultés le 07/12/2026)",
    "**Catégorie d'entreprise (ETI)** : Légifrance, décret n° 2008-1354 du 18/12/2008, art. 3 (consulté le 07/12/2026)",
    "**NIS2** : EUR-Lex, directive (UE) 2022/2555, annexes I et II (eur-lex.europa.eu/eli/dir/2022/2555/oj) ; cyber.gouv.fr (ANSSI), page NIS 2 ; "
    "assemblee-nationale.fr, dossier du projet de loi relatif à la résilience des infrastructures critiques et au renforcement de la cybersécurité "
    "(consultés le 07/12/2026)",
    "**RGPD** : EUR-Lex, règlement (UE) 2016/679 (eur-lex.europa.eu/eli/reg/2016/679/oj) (consulté le 07/12/2026)",
    "**Prospection par e-mail** : Légifrance, Code des postes et des communications électroniques, art. L34-5 ; cnil.fr, « La prospection "
    "commerciale par courrier électronique » (consultés le 07/12/2026)",
]
texte(s, 0.5, 1.4, 6.1, 5.4, [("Les pièces du dossier", {"gras": True, "couleur": OCRE, "taille": 10})] + pieces, taille=8, interligne=2)
texte(s, 6.8, 1.4, 6.0, 5.4, [("Les sources extérieures (faits réels)", {"gras": True, "couleur": OCRE, "taille": 10})] + ext +
      [("Nos calculs", {"gras": True, "couleur": OCRE, "taille": 10}),
       "Ocrelia – Felipe – Alex – Enzo – classeur.xlsx : un onglet par calcul (voir la notice) ; scripts rapprochement_produits.py "
       "(mesure P10) et build_classeur.py (construction du classeur)."], taille=8, interligne=2)

prs.save(SORTIE)
print("annexes écrites :", SORTIE, len(prs.slides._sldIdLst), "pages")
