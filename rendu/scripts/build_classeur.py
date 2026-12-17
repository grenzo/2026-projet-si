"""Construit le classeur de calcul du dossier Ocrelia (formules Excel, pas seulement des valeurs).

Usage : python build_classeur.py <racine du projet> <fichier xlsx de sortie>
Le rapprochement P10 est fait par rapprochement_produits.py (même dossier).
"""
import sys
from datetime import date
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rapprochement_produits import main as rapprocher  # noqa: E402

RACINE, SORTIE = sys.argv[1], sys.argv[2]
DON = f"{RACINE}/donnees"
OCRE = "9C4A1A"
H = Font(bold=True, color="FFFFFF")
HF = PatternFill("solid", fgColor=OCRE)
B = Font(bold=True)
WRAP = Alignment(wrap_text=True, vertical="top")

wb = Workbook()


def feuille(nom, titre, source):
    ws = wb.create_sheet(nom)
    ws["A1"] = titre
    ws["A1"].font = Font(bold=True, size=13, color=OCRE)
    ws["A2"] = "Source : " + source
    ws["A2"].font = Font(italic=True, color="777777")
    return ws


def entete(ws, ligne, cols, largeurs=None):
    for j, c in enumerate(cols, 1):
        cell = ws.cell(ligne, j, c)
        cell.font, cell.fill, cell.alignment = H, HF, WRAP
    if largeurs:
        for j, w in enumerate(largeurs, 1):
            ws.column_dimensions[get_column_letter(j)].width = w


def lignes(ws, debut, rows, wrap=True):
    for i, r in enumerate(rows):
        for j, v in enumerate(r, 1):
            c = ws.cell(debut + i, j, v)
            if wrap:
                c.alignment = WRAP
    return debut + len(rows)


# ---------------------------------------------------------------- LISEZMOI
ws = wb.active
ws.title = "LISEZMOI"
ws["A1"] = "Ocrelia – Felipe – Alex – Enzo – classeur de calcul"
ws["A1"].font = Font(bold=True, size=14, color=OCRE)
sommaire = [
    ("P2_TIME", "Le portefeuille P2 recopié, complété des logiciels vus ailleurs (P3, P4, P7), valeur, état, case TIME et raison ; contrôle du coût total contre P6."),
    ("P7_INCIDENTS", "L'export P7 tel quel (1 216 lignes), avec une colonne mois et une colonne enseigne."),
    ("INCIDENTS_SYNTHESE", "Incidents par logiciel, gravité et mois (NB.SI.ENS / SOMME.SI.ENS sur P7_INCIDENTS)."),
    ("INDICATEURS", "Les indicateurs du diagnostic, chacun avec sa formule et ce qu'il dit."),
    ("P10_RAPPRO", "Le rapprochement des 500 produits Valdorée avec l'extrait Ocrelia (script rapprochement_produits.py), et l'extrapolation à 21 000 produits."),
    ("P10_QUALITE", "Les 500 fiches Ocrelia de P10 passées aux règles de qualité de Maisonia (P8-a)."),
    ("OBLIGATIONS", "Les obligations, leur source, leur date, si Ocrelia est en règle ; celles qu'on nous oppose à tort."),
    ("RISQUES", "Les risques classés gravité x vraisemblance, chacun appuyé sur un fait ; RPO et RTO proposés."),
    ("DEMANDES_4_CRITERES", "Les huit demandes, recadrées ou non, et le projet ajouté (WMS 8), passés aux quatre critères dans l'ordre."),
    ("COUT_COMPLET", "Le coût complet sur quatre ans (2027-2030) de chaque demande, au mois près (règle 4). Les dates de mise en service sont des paramètres."),
    ("ARBITRAGE", "La liste retenue, le total de construction contre 1,3 M€, le fonctionnement ajouté, ce qui est reporté."),
    ("CALENDRIER_2027", "Le calendrier 2027 semaine par semaine, intégration de Valdorée et lots de caisses compris."),
    ("FEUILLE_DE_ROUTE", "Les projets de 2027 à 2030, et chaque année contre l'argent prévu (P6 : 1 400 k€ par an à partir de 2028)."),
    ("GOUVERNANCE", "Qui répond de chaque logiciel ; les décisions qui ne coûtent rien."),
    ("JOURNAL_CONTRADICTIONS", "Le fait, la pièce qui le dit, celle qui dit autre chose, ce qu'il faut vérifier, ce que nous avons tranché et pourquoi."),
]
entete(ws, 3, ["Onglet", "Ce qu'il calcule"], [26, 120])
lignes(ws, 4, sommaire)
ws["A20"] = "Montants en k€ HT, sauf mention contraire. Les ventes perdues ou promises sont des ventes (chiffre d'affaires), pas des gains (QUESTIONS.md)."

# ---------------------------------------------------------------- P2 + TIME
p2 = pd.read_csv(f"{DON}/portefeuille.csv", sep=";", decimal=",", dtype=str).fillna("")
time = {  # id : (valeur, etat, case, raison)
    "L01": ("haute", "bon", "Investir", "Socle de l'enseigne et ERP cible de l'intégration de Valdorée (P1). Maintenu, montée de version 2022 (P2) ; 86 incidents, aucun arrêt propre hors coupure du 16/12 (P7)."),
    "L02": ("faible", "mauvais", "Éliminer", "Doit disparaître avec l'intégration (P2, P1). Copie sur disque USB dans la même réserve, une journée perdue en juin 2026 (P4 E6, P7 INC du 17/06/2026). Éteint après le dernier lot de bascule (fin nov. 2027)."),
    "L03": ("haute", "bon", "Investir", "Les mêmes caisses pour 33 magasins (P1). Satisfaction 4,1 ; mode hors ligne 72 h : 70 coupures réseau Ocrelia, 0 € de ventes perdues (P7)."),
    "L04": ("faible", "mauvais", "Éliminer", "Fin de maintenance 31/12/2027 (P9), hors contrat Paylia ensuite (P2 L05) ; pas de mode hors ligne : 8 coupures = 74 k€ de ventes perdues en 7 mois (P7). Ne parle qu'à Kestria (P4 E6)."),
    "L05": ("faible", "bon", "Tolérer", "Indispensable mais ne différencie pas ; certifié PCI DSS, satisfaction 4,0 (P2). Une panne de 45 min le 11/04/2026 (P7)."),
    "L06": ("haute", "bon", "Investir", "Porte les ventes en ligne, 11 % -> 20 % (P1). SaaS en Europe, satisfaction 3,9 (P2)."),
    "L07": ("haute", "mauvais", "Migrer", "Toutes les commandes web y passent (P1 : 20 % en ligne). Un seul développeur (P2, P4 E1) ; stock magasins toutes les 4 h ; Black Friday 2025 : 5 h d'arrêt, 140 k€ ; 274 k€ de ventes perdues sur l'année (P7)."),
    "L08": ("haute", "mauvais", "Migrer", "Prépare le web et le réassort (P2). Sature au-delà de 9 000 lignes/jour, 12 000 en décembre (P4 E5) : 11 arrêts, 431 k€ de ventes perdues en nov.-déc. 2025 (P7). Fin de maintenance 31/12/2028 (P2)."),
    "L09": ("haute", "bon", "Investir", "Une seule carte de fidélité (P1) : Clientys en sera le maître. SaaS, satisfaction 4,0 (P2)."),
    "L10": ("faible", "mauvais", "Éliminer", "Aucune sauvegarde, tableur sur un poste (P2) ; désinscriptions non prises en compte (P7). Repris dans Clientys par D8, sous condition RGPD (P4 E6)."),
    "L11": ("haute", "mauvais", "Migrer", "Offre aux artisans 14 % -> 20 % (P1). Satisfaction 2,9 ; factures PDF hors la loi depuis le 1/9/2026 ; 8 % de SIREN invalides (P2, P8-c) ; devis non transformables (P7). D'abord brancher sur la plateforme (D4), remplacer ensuite."),
    "L12": ("faible", "bon", "Tolérer", "Fonction support ; SaaS en France, reçoit déjà les factures par la plateforme agréée (P2)."),
    "L13": ("faible", "bon", "Tolérer", "Fonction support, satisfaction 3,7 ; son module de planning peut reprendre celui de Valdorée (P2)."),
    "L15": ("haute", "bon", "Investir", "Commandes et avis d'expédition avec 40 fournisseurs (P2) ; à étendre aux fournisseurs de Valdorée, qui commandent par e-mail (P4 E6)."),
    "L16": ("haute", "mauvais", "Migrer", "Les fiches font vendre en ligne et sur Maisonia ; 14 fichiers Excel, satisfaction 1,9 (P2) ; 38 % des fiches refusées par Maisonia (P8-a), 38,2 % avec un défaut dans P10 (onglet P10_QUALITE). Remplacé par le PIM (D2)."),
}
hors = [
    ["H1", "Tableaux de bord (cube)", "développé en interne", "les chiffres du lundi", "Ocrelia", "", "serveurs du siège (Aix)", "bandes du siège (P3)", "", "", "", "", "", "Absent de P2 ; sur la carte P3 ; 46 incidents P7 ; plus de responsable depuis 2023 (P4 E2).", "moyenne", "mauvais", "Migrer", "Pilotage de l'intégration et de la marge ; sans Valdorée, marge fausse (15 incidents P7), personne ne le tient (P4 E2). D'abord nommer un responsable."],
    ["H2", "Planning Valdorée (Horalys)", "SaaS", "les horaires des équipes Valdorée", "Valdorée", "", "SaaS", "chez l'éditeur", "", "", "", "", "", "Absent de P2 ; payé par la carte d'un directeur parti en avril (P4 E3) ; carte expirée, mot de passe perdu (P7).", "faible", "mauvais", "Éliminer", "Mirelis RH a déjà un module de planning (P2 L13) : y passer les 8 magasins."],
    ["H3", "Assistant d'IA gratuit (rayon cuisine)", "service grand public", "aide aux devis cuisine", "Ocrelia", "", "chez un tiers", "inconnue", "", "", "", "", "", "IA fantôme : plans, noms et adresses de clients collés dans un service gratuit (P4 E3).", "faible", "mauvais", "Éliminer", "Données clients chez un tiers sans contrat ni passage en comité (RGPD). Interdire tout de suite."],
]
ws = feuille("P2_TIME", "Le portefeuille et la grille TIME", "P2 (portefeuille.csv), complété par P3, P4, P7 ; raisons citées ligne par ligne")
cols = list(p2.columns) + ["valeur", "etat", "case_TIME", "raison"]
entete(ws, 4, cols, [5, 22, 22, 26, 9, 8, 18, 20, 9, 11, 9, 18, 8, 40, 9, 9, 11, 70])
rows = []
for _, r in p2.iterrows():
    v = list(r.values)
    for k in ("utilisateurs", "mise_en_service", "cout_annuel_keur"):
        i = list(p2.columns).index(k)
        v[i] = float(v[i].replace(",", ".")) if v[i] else None
    i = list(p2.columns).index("satisfaction_sur_5")
    v[i] = float(v[i].replace(",", ".")) if v[i] else None
    rows.append(v + list(time[r.id]))
fin = lignes(ws, 5, rows + hors)
n_p2 = len(rows)
ws.cell(fin + 1, 1, "Contrôle").font = B
ws.cell(fin + 2, 1, "Coût annuel des logiciels du portefeuille (P2), k€")
ws.cell(fin + 2, 11, f"=SUM(K5:K{4 + n_p2})")
ws.cell(fin + 3, 1, "Licences + prestataires dans la comptabilité (P6 RUN_2026), k€")
ws.cell(fin + 3, 11, "=1610+490")
ws.cell(fin + 4, 1, "Écart non tracé par le portefeuille, k€")
ws.cell(fin + 4, 11, f"=K{fin + 3}-K{fin + 2}")
ws.cell(fin + 5, 1, "Écart en % de la comptabilité")
ws.cell(fin + 5, 11, f"=K{fin + 4}/K{fin + 3}")
ws.cell(fin + 5, 11).number_format = "0.0%"
ws.cell(fin + 6, 1, "Remarque : la numérotation saute L14 ; trois logiciels vus dans P3, P4, P7 manquent (lignes H1 à H3).")
for c, lab in zip(range(fin + 8, fin + 12), ["Investir", "Migrer", "Tolérer", "Éliminer"]):
    ws.cell(c, 1, f"Nombre de logiciels « {lab} »")
    ws.cell(c, 11, f'=COUNTIF(Q5:Q{fin - 1},"{lab}")')
P2_CTRL = {"total_p2": f"P2_TIME!K{fin + 2}", "ecart": f"P2_TIME!K{fin + 4}", "ecart_pct": f"P2_TIME!K{fin + 5}"}

# ---------------------------------------------------------------- P7 brut
inc = pd.read_csv(f"{DON}/incidents-2025-2026.csv", sep=";", decimal=",")
inc["mois"] = inc.date.str[:7]
inc["enseigne"] = inc.site.apply(lambda s: "Valdorée" if "Valdor" in s else "Ocrelia")
ws = feuille("P7_INCIDENTS", "L'export des incidents", "P7 (incidents-2025-2026.csv), tel quel ; colonnes mois et enseigne ajoutées")
cols = list(inc.columns)
entete(ws, 4, cols, [10, 11, 7, 28, 22, 8, 70, 10, 12, 11, 9, 10])
for i, r in enumerate(inc.itertuples(index=False), 5):
    for j, v in enumerate(r, 1):
        if isinstance(v, float) and pd.isna(v):
            v = None
        ws.cell(i, j, v)
N = 4 + len(inc)
C = {c: get_column_letter(i + 1) for i, c in enumerate(cols)}
rng = lambda c: f"P7_INCIDENTS!${C[c]}$5:${C[c]}${N}"  # noqa: E731

# ---------------------------------------------------------------- synthèse incidents
ws = feuille("INCIDENTS_SYNTHESE", "Les incidents par logiciel, par gravité et par mois", "P7, onglet P7_INCIDENTS (formules)")
logs = list(inc.groupby("logiciel").ventes_perdues_estimees_eur.sum().sort_values(ascending=False).index)
entete(ws, 4, ["logiciel", "incidents", "gravité 1", "gravité 2", "minutes d'arrêt", "ventes perdues (€)", "part des ventes perdues"], [40, 10, 10, 10, 14, 16, 14])
for i, l in enumerate(logs, 5):
    ws.cell(i, 1, l)
    ws.cell(i, 2, f'=COUNTIFS({rng("logiciel")},$A{i})')
    ws.cell(i, 3, f'=COUNTIFS({rng("logiciel")},$A{i},{rng("gravite")},1)')
    ws.cell(i, 4, f'=COUNTIFS({rng("logiciel")},$A{i},{rng("gravite")},2)')
    ws.cell(i, 5, f'=SUMIFS({rng("duree_arret_min")},{rng("logiciel")},$A{i})')
    ws.cell(i, 6, f'=SUMIFS({rng("ventes_perdues_estimees_eur")},{rng("logiciel")},$A{i})')
    ws.cell(i, 7, f"=F{i}/$F${5 + len(logs)}")
    ws.cell(i, 7).number_format = "0.0%"
T = 5 + len(logs)
ws.cell(T, 1, "TOTAL").font = B
for j in "BCDEF":
    ws[f"{j}{T}"] = f"=SUM({j}5:{j}{T - 1})"
ws.cell(T + 1, 1, "Attention : les minutes d'arrêt d'une même panne se recoupent entre logiciels (P7, A_LIRE) ; les ventes perdues s'additionnent.")
mois = sorted(inc.mois.unique())
r0 = T + 3
ws.cell(r0, 1, "Ventes perdues (€) par mois").font = B
entete(ws, r0 + 1, ["logiciel"] + mois + ["total"])
for i, l in enumerate(logs, r0 + 2):
    ws.cell(i, 1, l)
    for j, m in enumerate(mois, 2):
        ws.cell(i, j, f'=SUMIFS({rng("ventes_perdues_estimees_eur")},{rng("logiciel")},$A{i},{rng("mois")},"{m}")')
    ws.cell(i, len(mois) + 2, f"=SUM(B{i}:{get_column_letter(len(mois) + 1)}{i})")
TM = r0 + 2 + len(logs)
ws.cell(TM, 1, "TOTAL").font = B
for j in range(2, len(mois) + 3):
    L = get_column_letter(j)
    ws.cell(TM, j, f"=SUM({L}{r0 + 2}:{L}{TM - 1})")
r1 = TM + 3
ws.cell(r1, 1, "Incidents de gravité 1 ou 2 par mois").font = B
entete(ws, r1 + 1, ["logiciel"] + mois)
for i, l in enumerate(logs, r1 + 2):
    ws.cell(i, 1, l)
    for j, m in enumerate(mois, 2):
        ws.cell(i, j, f'=COUNTIFS({rng("logiciel")},$A{i},{rng("mois")},"{m}",{rng("gravite")},"<=2")')
r2 = r1 + 3 + len(logs)
ws.cell(r2, 1, "Faits isolés (filtres sur la colonne description)").font = B
faits = [
    ("Saturation du WMS (vagues en erreur au-delà de 9 000 lignes) : nombre", f'=COUNTIFS({rng("description")},"vague de préparation en erreur*")'),
    ("Saturation du WMS : ventes perdues (€)", f'=SUMIFS({rng("ventes_perdues_estimees_eur")},{rng("description")},"vague de préparation en erreur*")'),
    ("Coupure de courant du 16/12/2025 : ventes perdues, tous logiciels (€)", f'=SUMIFS({rng("ventes_perdues_estimees_eur")},{rng("description")},"coupure de courant au siège*")'),
    ("Coupure de courant du 16/12/2025 : logiciels arrêtés", f'=COUNTIFS({rng("description")},"coupure de courant au siège*",{rng("duree_arret_min")},">0")'),
    ("Black Friday 28/11/2025 : ventes perdues Comet (€)", f'=SUMIFS({rng("ventes_perdues_estimees_eur")},{rng("description")},"Black Friday*")'),
    ("Coupures réseau, magasins Ocrelia : nombre", f'=COUNTIFS({rng("logiciel")},"Réseau des magasins*",{rng("enseigne")},"Ocrelia")'),
    ("Coupures réseau, magasins Ocrelia : ventes perdues en caisse (€)", f'=SUMIFS({rng("ventes_perdues_estimees_eur")},{rng("logiciel")},"Caisses Ocrelia",{rng("description")},"réseau coupé*")'),
    ("Coupures réseau, magasins Valdorée : nombre", f'=COUNTIFS({rng("logiciel")},"Réseau des magasins*",{rng("enseigne")},"Valdorée")'),
    ("Coupures réseau, magasins Valdorée : ventes perdues en caisse, carnet papier (€)", f'=SUMIFS({rng("ventes_perdues_estimees_eur")},{rng("logiciel")},"Caisses Valdorée",{rng("description")},"réseau coupé*")'),
    ("Commandes retrait annulées (produit indiqué en stock, absent en rayon) : incidents", f'=COUNTIFS({rng("description")},"commande retrait annulée*")'),
    ("Ventes perdues en novembre et décembre 2025 (€)", f'=SUMIFS({rng("ventes_perdues_estimees_eur")},{rng("mois")},"2025-11")+SUMIFS({rng("ventes_perdues_estimees_eur")},{rng("mois")},"2025-12")'),
    ("Factures fournisseurs rejetées par la plateforme (SIREN absent)", f'=COUNTIFS({rng("description")},"*SIREN du fournisseur absent*")'),
]
FAITS = {}
for i, (lab, f) in enumerate(faits, r2 + 1):
    ws.cell(i, 1, lab)
    ws.cell(i, 2, f)
    FAITS[lab] = f"INCIDENTS_SYNTHESE!B{i}"
SYN = {"total_ventes": f"INCIDENTS_SYNTHESE!F{T}"}
row_of = {l: 5 + k for k, l in enumerate(logs)}

# ---------------------------------------------------------------- P10
rappro_csv = SORTIE.rsplit(".", 1)[0] + "_rappro_tmp.csv"
rapprocher(DON, rappro_csv)
rap = pd.read_csv(rappro_csv, sep=";", dtype=str).fillna("")
ws = feuille("P10_RAPPRO", "Le rapprochement des produits Valdorée avec Ocrelia", "P10 (les deux extraits) ; script rapprochement_produits.py")
entete(ws, 4, list(rap.columns), [11, 15, 34, 12, 12, 26, 50])
for i, r in enumerate(rap.itertuples(index=False), 5):
    for j, v in enumerate(r, 1):
        ws.cell(i, j, v)
NR = 4 + len(rap)
k = 3
ws.cell(4, 9, "Niveau").font = B
ws.cell(4, 10, "Produits").font = B
ws.cell(4, 11, "Part").font = B
ws.cell(4, 12, "Extrapolé à 21 000 (P4 E6 / LIRE-LES-PIECES)").font = B
niveaux = ["1 sur", "2 conflit", "3 probable", "4 ambigu", "5 aucun"]
for i, nv in enumerate(niveaux, 5):
    ws.cell(i, 9, nv)
    ws.cell(i, 10, f'=COUNTIF($E$5:$E${NR},I{i})')
    ws.cell(i, 11, f"=J{i}/500")
    ws.cell(i, 11).number_format = "0.0%"
    ws.cell(i, 12, f"=ROUND(K{i}*21000,-1)")
ws.cell(10, 9, "Reconnus (1+2+3)")
ws.cell(10, 10, "=J5+J6+J7")
ws.cell(10, 11, "=J10/500")
ws.cell(10, 11).number_format = "0.0%"
ws.cell(10, 12, "=ROUND(K10*21000,-1)")
ws.cell(11, 9, "Produits Valdorée sans EAN")
ws.cell(11, 10, f'=COUNTIF($B$5:$B${NR},"")')
ws.cell(11, 11, "=J11/500")
ws.cell(11, 11).number_format = "0.0%"
ws.cell(12, 9, "Faux EAN parmi les EAN communs")
ws.cell(12, 10, "=J6/(J5+J6)")
ws.cell(12, 10).number_format = "0.0%"
ws.cell(14, 9, "Lecture : la mesure (≈ 9 000 produits communs, 16 % sans EAN) confirme Claire Dumas (P4 E6 : 9 000, 15 %). Mais seul un sur trois se reconnaît sans effort (même EAN) ; 1 % des EAN communs sont faux (vérification humaine) ; 57 % des produits Valdorée n'ont pas d'équivalent et devront être créés dans l'ERP Ocrelia avant la bascule.")
ws.cell(14, 9).alignment = WRAP
ws.column_dimensions["I"].width = 28
ws.column_dimensions["L"].width = 22
ws.cell(16, 9, "Échantillon vérifié à la main : les 34 rapprochements « probables » (niveau 3) et les 2 conflits, relus un par un : 34 justes, 2 EAN faux (stratifié/aggloméré ; ampoule/vis).")
ws.cell(16, 9).alignment = WRAP
P10R = {"sur": "P10_RAPPRO!K5", "conflit": "P10_RAPPRO!J6", "probable": "P10_RAPPRO!K7", "aucun": "P10_RAPPRO!K9", "reconnus": "P10_RAPPRO!L10", "sansean": "P10_RAPPRO!K11"}

o = pd.read_csv(f"{DON}/produits-ocrelia-extrait.csv", sep=";", decimal=",", dtype={"ean": str})
ws = feuille("P10_QUALITE", "Les fiches Ocrelia passées aux règles de Maisonia", "P10 (produits-ocrelia-extrait.csv) ; règles de refus de P8-a")
cols = ["code_article", "ean", "libelle", "photo", "poids_kg", "longueur_description", "EAN manquant", "description < 50", "aucune photo", "poids absent", "refusée (au moins un motif)"]
entete(ws, 4, cols, [11, 15, 45, 7, 8, 10, 10, 10, 10, 10, 12])
for i, r in enumerate(o.itertuples(index=False), 5):
    ws.cell(i, 1, r.code_article)
    ws.cell(i, 2, r.ean if isinstance(r.ean, str) else None)
    ws.cell(i, 3, r.libelle)
    ws.cell(i, 4, r.photo)
    ws.cell(i, 5, None if pd.isna(r.poids_kg) else float(r.poids_kg))
    ws.cell(i, 6, len(r.description) if isinstance(r.description, str) else 0)
    ws.cell(i, 7, f'=IF(B{i}="",1,0)')
    ws.cell(i, 8, f"=IF(F{i}<50,1,0)")
    ws.cell(i, 9, f'=IF(D{i}="non",1,0)')
    ws.cell(i, 10, f'=IF(E{i}="",1,0)')
    ws.cell(i, 11, f"=IF(SUM(G{i}:J{i})>0,1,0)")
NQ = 4 + len(o)
ws.cell(NQ + 2, 3, "Total").font = B
for L in "GHIJK":
    ws[f"{L}{NQ + 2}"] = f"=SUM({L}5:{L}{NQ})"
ws.cell(NQ + 3, 3, "Part des fiches refusées (P10)")
ws[f"K{NQ + 3}"] = f"=K{NQ + 2}/500"
ws[f"K{NQ + 3}"].number_format = "0.0%"
ws.cell(NQ + 4, 3, "Test Maisonia (P8-a) : 456 / 1 200")
ws[f"K{NQ + 4}"] = "=456/1200"
ws[f"K{NQ + 4}"].number_format = "0.0%"
ws.cell(NQ + 5, 3, "Seuil d'ouverture de la boutique (P8-a)")
ws[f"K{NQ + 5}"] = 0.05
ws[f"K{NQ + 5}"].number_format = "0%"
P10Q = {"part": f"P10_QUALITE!K{NQ + 3}"}

# ---------------------------------------------------------------- INDICATEURS
ws = feuille("INDICATEURS", "Les indicateurs du diagnostic", "calculés à partir des onglets cités")
entete(ws, 4, ["indicateur", "valeur", "comparé à", "ce qu'il dit", "calcul"], [50, 14, 30, 70, 50])
wms_v, com_v = f"INCIDENTS_SYNTHESE!F{row_of['Entrepôt (WMS)']}", f"INCIDENTS_SYNTHESE!F{row_of['Gestion des commandes web']}"
ind = [
    ("I1 · Part des ventes perdues de l'année tombée en novembre-décembre 2025", f"={FAITS['Ventes perdues en novembre et décembre 2025 (€)']}/{SYN['total_ventes']}", "100 % de l'année (12 mois)", "Le pic de fin d'année concentre l'essentiel des pertes : c'est là que le WMS sature et que Comet tombe.", "ventes perdues nov.+déc. / total P7", "0.0%"),
    ("I2 · Part des ventes perdues due au WMS et à Comet", f"=({wms_v}+{com_v})/{SYN['total_ventes']}", "18 logiciels touchés", "Deux logiciels « Migrer » font l'essentiel des pertes : la priorité est là, pas dans une nouvelle vitrine.", "(WMS + Comet) / total P7", "0.0%"),
    ("I3 · Ventes perdues lors de la seule coupure de courant du 16/12/2025 (€)", f"={FAITS['Coupure de courant du 16/12/2025 : ventes perdues, tous logiciels (€)']}", "total annuel des ventes perdues", "Une seule salle à Aix arrête l'ERP, Comet, le WMS, Artidoc et le cube : c'est le point dur.", "somme P7 « coupure de courant au siège »", "#,##0"),
    ("I3 bis · … en part du total annuel", f"=B7/{SYN['total_ventes']}", "", "Un événement de six heures pèse près d'un quart de l'année.", "", "0.0%"),
    ("I4 · Ventes perdues par coupure réseau, magasin Valdorée (€ par coupure)", f"={FAITS['Coupures réseau, magasins Valdorée : ventes perdues en caisse, carnet papier (€)']}/{FAITS['Coupures réseau, magasins Valdorée : nombre']}", "0 € pour 70 coupures chez Ocrelia (mode hors ligne Opaline)", "Les caisses Talvo 3 sans mode hors ligne coûtent des ventes à chaque coupure ; Opaline n'en perd aucune.", "ventes perdues carnet / coupures Valdorée", "#,##0"),
    ("I5 · Part des fiches Ocrelia refusées par les règles de Maisonia", f"={P10Q['part']}", "seuil Maisonia : 5 % (P8-a)", "Les fiches ne sont pas « prêtes » (P4 E4) : il faut le PIM avant Maisonia. La mesure P10 retrouve le test réel (38 %).", "onglet P10_QUALITE", "0.0%"),
    ("I6 · Part des produits Valdorée reconnus sans effort (même EAN)", f"={P10R['sur']}", "≈ 43 % des produits sont communs", "La correspondance des codes, condition de la bascule (P4 E6), ne se fera pas toute seule.", "onglet P10_RAPPRO", "0.0%"),
    ("I7 · Part du coût logiciel que le portefeuille ne trace pas", f"={P2_CTRL['ecart_pct']}", "comptabilité P6 : 2 100 k€", "Des logiciels sont payés hors de la DSI (Horalys, cube…) : le portefeuille est incomplet.", "(1 610 + 490 − somme P2) / 2 100", "0.0%"),
    ("I8 · Fonctionnement ajouté chaque année par notre sélection 2027, en % du run 2026", "=ARBITRAGE!F14/4900", "run 2026 : 4 900 k€ (P6)", "La sélection pèse peu sur le run, réponse à la DAF (P4 E2).", "onglet ARBITRAGE", "0.0%"),
    ("I9 · Commandes retrait annulées faute de stock", "=0.025", "seuil Maisonia : 2 % (P8-a)", "Avec un stock magasin rafraîchi toutes les 4 h, Ocrelia serait déjà suspendue de Maisonia.", "P4 E4 (≈ 2,5 %) ; 51 incidents P7", "0.0%"),
]
for i, (a, f, c, d_, e, fmt) in enumerate(ind, 5):
    ws.cell(i, 1, a).alignment = WRAP
    ws.cell(i, 2, f).number_format = fmt
    ws.cell(i, 3, c).alignment = WRAP
    ws.cell(i, 4, d_).alignment = WRAP
    ws.cell(i, 5, e).alignment = WRAP

# ---------------------------------------------------------------- OBLIGATIONS
ws = feuille("OBLIGATIONS", "Ce qui oblige Ocrelia, et ce qu'on lui oppose à tort", "textes officiels (liste des sources, consultés le 07/12/2026) ; P2, P4, P5, P8, P9")
entete(ws, 4, ["obligation", "nature, source", "depuis", "ce qu'elle impose", "s'applique à Ocrelia ?", "en règle ?", "conséquence pour l'arbitrage"], [30, 34, 14, 40, 40, 30, 40])
obl = [
    ("Émettre les factures entre entreprises par une plateforme agréée, et transmettre les données des ventes aux particuliers (e-reporting)", "Loi (France) : CGI art. 289 bis ; ordonnance n° 2021-1190 ; calendrier de la loi de finances 2024 (art. 91)", "1er septembre 2026 (grandes entreprises et ETI)", "factures aux artisans électroniques ; données des ventes en caisse transmises", "Oui : 1 450 salariés, 354 M€ de CA = ETI (décret n° 2008-1354 : 250 à 4 999 salariés)", "Non : 6 200 factures/mois en PDF (P4 E2, P8-c) ; 8 % de SIREN invalides (P2 L11)", "D4 : obligation, financée en premier"),
    ("Garder des caisses maintenues, avec leurs correctifs de sécurité (PCI DSS)", "Contrat avec Paylia (P2 L05, P4 E2)", "contrat en cours", "pas de caisse hors maintenance", "Oui, dans les 33 magasins", "Oui jusqu'au 31/12/2027 ; non ensuite pour les 46 caisses Talvo 3 (P9)", "Caisses Valdorée : obligation, avant le 31/12/2027 (D3 recadrée en Opaline)"),
    ("Protéger les données personnelles : minimisation, base légale, rectification, savoir où sont les copies", "Règlement (UE) 2016/679 (RGPD), applicable tel quel", "25 mai 2018", "dit comment faire un projet ; n'impose aucun projet", "Oui", "Non sur trois points : contacts Valdorée (P4 E6), désinscriptions non prises en compte (P7), IA gratuite avec des données clients (P4 E3)", "Conditions de D8, D1, D6, D7 ; décisions gratuites"),
    ("Recueillir le consentement avant un e-mail publicitaire à un particulier", "Code des postes et communications électroniques, art. L34-5", "2004", "l'accord donné à Valdorée ne vaut pas forcément pour Ocrelia (avis du DPO, P4 E6)", "Oui, pour les 95 000 contacts Valdorée", "À faire avant toute campagne Ocrelia", "D8 reportée après l'information des contacts"),
    ("OPPOSÉE À TORT · NIS2 « impose un plan de reprise » (P4 E1, P5 D5)", "Directive (UE) 2022/2555 : une directive, à transposer", "pas transposée en France au 07/12/2026 (projet de loi « résilience » encore au Parlement)", "—", "Non : pas de loi française en vigueur ; et le commerce de détail non alimentaire n'est dans aucun secteur des annexes I et II", "sans objet", "D5 se défend par le risque (16/12/2025), pas par la loi"),
    ("OPPOSÉE À TORT · « Talvo 5, la seule suite possible » (P5 D3)", "Lettre de l'éditeur (P9) : une offre commerciale", "—", "—", "Non : l'obligation est d'avoir des caisses maintenues, pas Talvo", "—", "Opaline : moins cher, mêmes caisses partout (P1)"),
    ("OPPOSÉE À TORT · « On a jusqu'en 2027 pour émettre » (P4 E2)", "Confusion avec la date des PME (1/9/2027)", "—", "—", "Non : Ocrelia est une ETI, sa date était le 1/9/2026", "—", "D4 en retard : à mettre en service au plus vite"),
    ("Conditions de Maisonia : < 5 % de fiches refusées, stock mis à jour au moins toutes les 15 min, < 2 % d'annulations (P8-a)", "Contrat, s'il est signé", "à la signature", "conditions d'architecture de D1", "Pas encore", "Non : 38 %, 4 h, 2,5 %", "D1 reportée tant que les conditions ne sont pas réunies"),
]
lignes(ws, 5, obl)

# ---------------------------------------------------------------- RISQUES
ws = feuille("RISQUES", "Les risques principaux, et le RPO / RTO proposés", "P2, P4, P7, P8, P9 ; échelles 1 (faible) à 4 (fort)")
entete(ws, 4, ["risque", "fait qui l'appuie", "gravité (1-4)", "vraisemblance (1-4)", "criticité", "traitement"], [36, 60, 10, 12, 10, 45])
ris = [
    ("R1 · Le WMS sature en décembre 2027", "11 arrêts du 24/11 au 22/12/2025, 431 k€ de ventes perdues (P7) ; 12 000 lignes/jour pour 9 000 possibles (P4 E5)", 3, 4, "WMS 8 en SaaS, en service le 1/8/2027"),
    ("R2 · La salle des serveurs d'Aix s'arrête (courant, sinistre)", "16/12/2025 : 6 h d'arrêt, 5 logiciels, 210 k€ de ventes perdues (P7) ; copies sur bandes dans le même bâtiment (P2, P4 E1)", 4, 3, "D5 : second site à Marseille ; d'ici là, bandes sorties du bâtiment"),
    ("R3 · Des caisses Valdorée hors maintenance au 1/1/2028, donc hors contrat Paylia", "fin de Talvo 3 le 31/12/2027 (P9) ; obligation du contrat (P2 L05)", 4, 2, "Opaline en 4 lots de sept. à déc. 2027 ; maintenance étendue Talvo 3 (45 k€) à commander avant le 30/06/2027 si le jalon de juin glisse (P9)"),
    ("R4 · Fraude au changement de coordonnées bancaires", "demande du 20/10/2026 venue de boisducalavon-fr.com, alors que le site est boisducalavon.fr ; 48 600 € TTC en jeu (P8-b) ; modification « sur demande écrite » sans contre-appel (P4 E2)", 3, 4, "Bloquer la demande ; contre-appel au numéro connu ; double validation"),
    ("R5 · Ocrelia hors la loi sur la facture électronique", "factures aux artisans en PDF depuis le 1/9/2026 (P8-c) ; 8 % de SIREN invalides, refusés par la plateforme (P2 L11)", 3, 4, "D4 en service le 1/4/2027 ; SIREN corrigés avant"),
    ("R6 · Comet perd son seul développeur", "un seul développeur le connaît (P2 L07, P4 E1) ; 274 k€ de ventes perdues en 2025-2026 (P7)", 3, 2, "Binôme et documentation dès janvier ; refonte à chiffrer en 2027"),
    ("R7 · Perte de données de l'ERP Valdorée avant la bascule", "juin 2026 : disque en panne, une journée de saisie perdue ; copie sur un disque USB posé sur le serveur (P4 E6, P7)", 2, 3, "Copie hors du magasin chaque nuit jusqu'à la bascule"),
    ("R8 · Données clients chez un tiers (IA fantôme) et campagne sans consentement", "plans, noms et adresses collés dans une IA gratuite (P4 E3) ; 95 000 contacts inscrits pour Valdorée seulement (P4 E6)", 3, 3, "Interdiction immédiate ; charte IA ; information des contacts avant D8"),
    ("R9 · La bascule simultanée des 8 magasins échoue", "Opaline : deux magasins à la fois au plus (P4 E1, P5 D3) ; Talvo 3 ne parle qu'à Kestria (P4 E6)", 4, 4, "Bascule en 4 lots de 2 magasins (sept.-déc. 2027)"),
]
for i, r in enumerate(ris, 5):
    for j, v in enumerate(r[:4], 1):
        ws.cell(i, j, v).alignment = WRAP
    ws.cell(i, 5, f"=C{i}*D{i}")
    ws.cell(i, 6, r[4]).alignment = WRAP
r0 = 5 + len(ris) + 2
ws.cell(r0, 1, "RPO et RTO proposés, à valider avec le responsable métier de chaque logiciel (aide-mémoire § 3)").font = B
entete(ws, r0 + 1, ["logiciel", "pourquoi", "RPO proposé", "RTO proposé", "aujourd'hui", "comment on le tient"])
rpo = [
    ("Caisses (Opaline, serveur central)", "Si les caisses tombent, on ferme (P4 E3)", "15 min", "4 h (vente continue : mode hors ligne 72 h)", "copie de la nuit, même bâtiment", "D5 ; mode hors ligne = plan de continuité"),
    ("ERP Ocrelia (Norvane)", "Prix, stocks, commandes fournisseurs de 33 magasins", "15 min", "4 h", "jusqu'à 24 h perdues ; 6 h d'arrêt le 16/12", "D5 : copie continue à Marseille, test 2 fois par an"),
    ("Gestion des commandes web (Comet)", "Black Friday : 5 h = 140 k€ (P7)", "15 min", "2 h en nov.-déc., 4 h le reste de l'année", "copie de la nuit", "D5, et gel des changements en nov.-déc."),
    ("Entrepôt (WMS 8, SaaS)", "Le 16/12, 6 h sans préparer (P4 E5)", "15 min", "4 h", "WMS au siège d'Aix", "à écrire dans le contrat SaaS avant signature, avec la réversibilité"),
    ("Site Vendalis (SaaS)", "Panne éditeur du 03/03/2026 : 110 min, 18 k€ (P7)", "15 min", "2 h", "inconnu", "à vérifier dans le contrat de l'éditeur"),
]
lignes(ws, r0 + 2, rpo)

# ---------------------------------------------------------------- DEMANDES 4 CRITERES
ws = feuille("DEMANDES_4_CRITERES", "Les demandes passées aux quatre critères, dans l'ordre du cours", "P1, P2, P4, P5, P7, P8, P9, P10 ; onglets OBLIGATIONS, RISQUES, P10_*")
entete(ws, 4, ["demande", "construction k€ (P5)", "1. obligation", "2. risque", "3. dépendances", "4. valeur au coût complet (4 ans, onglet COUT_COMPLET)", "rupture corrigée", "décision", "critère qui décide"], [28, 11, 32, 32, 36, 32, 26, 22, 16])
dem = [
    ("D4 · Factures électroniques aux artisans", 140, "OUI : loi, depuis le 1/9/2026 pour une ETI ; Ocrelia en retard (P8-c)", "amendes et refus de factures ; 8 % de SIREN invalides (P2 L11)", "SIREN corrigés avant ; plateforme déjà en place (P5 D4)", "être en règle ; 6 200 factures/mois", "chaîne informatique (PDF par e-mail)", "FINANCÉE 2027", "obligation"),
    ("D3 recadrée · Caisses Opaline dans les 8 magasins Valdorée (au lieu de Talvo 5)", 230, "OUI : contrat Paylia, caisses maintenues (P2 L05) ; Talvo 3 finit le 31/12/2027 (P9)", "74 k€ de ventes perdues au carnet en 7 mois (P7)", "condition de la bascule : Talvo 3 ne parle qu'à Kestria (P4 E6) ; pose par lots de 2 (P5 D3)", "198 k€ sur 4 ans contre 326 k€ pour Talvo 5, dont le connecteur n'est pas chiffré (P4 E6)", "applications et identifications (deux caisses, deux ERP)", "FINANCÉE 2027", "obligation"),
    ("D5 · Second site pour les serveurs du siège", 260, "NON : NIS2 non transposée et secteur non visé (onglet OBLIGATIONS)", "R2 : 16/12/2025, 6 h, 210 k€ ; copies dans le même bâtiment (P7, P4 E1)", "aucune", "RPO 15 min, RTO 4 h pour 6 logiciels", "— (géographique : tout dans une salle)", "FINANCÉE 2027", "risque"),
    ("Ajoutée · WMS 8 en SaaS (P4 E5)", 200, "non (fin de maintenance v6 le 31/12/2028, P2)", "R1 : 431 k€ perdus en nov.-déc. 2025 ; 12 000 lignes/jour pour 9 000 (P7, P4 E5)", "condition de D1 (préparation, stock par API) et de D7", "net +40 k€/an (190 − 150 éteints)", "temporelle (stock publié à chaque mouvement)", "FINANCÉE 2027", "risque"),
    ("D2 · Référentiel produits (PIM)", 420, "non", "sans correspondance des codes, pas de bascule (P4 E6)", "condition de l'intégration (P6 : non couverte), de D1 (38 % refusées, P8-a) et de D6", "fiches complètes ; 30 % de temps de création en moins (P5)", "identifications (9 000 produits sous deux codes)", "FINANCÉE 2027 (phase 1 : codes avant le 30/06)", "dépendances"),
    ("D1 · Place de marché Maisonia", 380, "non", "suspension si > 2 % d'annulations (P8-a) : risque créé, pas réduit", "dépend du PIM (38 % → < 5 %), du WMS 8 (capacité, stock 15 min), de Comet (P5 D1)", "6 M€ de ventes promises (P4 E4), non vérifiées ; 515 k€ sur 4 ans", "temporelle (stock 4 h)", "REPORTÉE 2028 (en service avant Noël 2028)", "dépendances"),
    ("D8 · Fusion des fichiers fidélité", 90, "non (le RGPD dit comment, n'impose pas le projet)", "campagne sans consentement (P4 E6, CPCE L34-5)", "information des 95 000 contacts avant ; caisses Opaline en place (remise fidélité, P7)", "95 000 contacts dont ~30 % en double", "identifications (deux numéros de client)", "REPORTÉE T1 2028", "dépendances"),
    ("D7 · Application mobile des vendeurs", 290, "non", "faible", "stock magasins en temps réel : Comet ne le sait pas (P4 E1, P5 D7)", "moins de ventes perdues en rayon (non chiffré)", "temporelle", "REPORTÉE 2029", "dépendances"),
    ("D6 · Assistant d'IA sur le site", 180, "non", "données des clients chez un éditeur", "fiches complètes (PIM) ; règle IA en comité", "20 % d'appels en moins (non chiffré)", "—", "REPORTÉE 2029", "valeur"),
    ("D3 telle que demandée · Talvo 5", 310, "oui (même obligation)", "idem", "connecteur vers l'ERP Ocrelia non chiffré (P4 E6)", "326 k€ sur 4 ans, deux caisses dans l'enseigne", "—", "REFUSÉE (remplacée par Opaline)", "valeur au coût complet"),
]
lignes(ws, 5, dem)

# ---------------------------------------------------------------- COUT COMPLET
ws = feuille("COUT_COMPLET", "Le coût complet sur quatre ans, 2027-2030, au mois près (règle 4)", "P5 (construction, fonctionnement, durée), P2 (coûts éteints), P4 E5 (WMS 8), P9 (Talvo)")
cols = ["projet", "année de construction", "construction k€", "fonctionnement k€/an", "éteint k€/an", "ce qui est éteint", "mise en service (1er du mois)", "hypothèse de date", "2027", "2028", "2029", "2030", "coût complet 4 ans", "dont enveloppe 2027"]
entete(ws, 4, cols, [36, 10, 11, 11, 10, 26, 13, 44, 9, 9, 9, 9, 11, 11])
cc = [
    ("D4 · Factures électroniques", 2027, 140, 35, 0, "rien", date(2027, 4, 1), "3 mois (P5) de janvier à mars 2027"),
    ("D3r · Caisses Opaline (8 magasins Valdorée)", 2027, 230, 60, 70, "Talvo 3 (P2 L04 : 70 k€/an)", date(2027, 10, 1), "4 lots du 1/9 au 24/11/2027 : milieu de la période (QUESTIONS)"),
    ("D5 · Second site", 2027, 260, 55, 0, "rien (les bandes restent)", date(2027, 7, 1), "6 mois (P5) de janvier à juin 2027"),
    ("WMS 8 SaaS (ajouté)", 2027, 200, 190, 150, "WMS 6 (P2 L08 : 150 k€/an)", date(2027, 8, 1), "6 mois (P4 E5) de février à juillet, hors pic nov.-déc. ; abonnement compté à la mise en service"),
    ("D2 · PIM", 2027, 420, 70, 0, "rien (les fichiers Excel ne coûtent rien, P2 L16)", date(2027, 10, 1), "9 mois (P5) de janvier à septembre 2027"),
    ("D1 · Maisonia", 2028, 380, 60, 0, "rien", date(2028, 10, 1), "9 mois (P5) de janvier à septembre 2028"),
    ("D8 · Fusion fidélité", 2028, 90, 10, 8, "tableur + Courriela (P2 L10 : 8 k€/an)", date(2028, 3, 1), "2 mois (P5) en janvier-février 2028"),
    ("D7 · Application vendeurs", 2029, 290, 45, 0, "rien", date(2029, 9, 1), "8 mois (P5) de janvier à août 2029"),
    ("D6 · Assistant d'IA", 2029, 180, 50, 0, "rien", date(2029, 6, 1), "5 mois (P5) de janvier à mai 2029"),
    ("D3 telle que demandée · Talvo 5 (pour comparer)", 2027, 310, 75, 70, "Talvo 3 (P2 L04)", date(2027, 10, 1), "même date que l'option Opaline"),
    ("Maintenance étendue Talvo 3 (option, si le jalon de juin glisse)", 2027, 0, 0, 0, "fonctionnement payé une fois : 45 k€ en 2027 (P9)", date(2027, 7, 1), "décision au jalon du 15/06/2027"),
]
for i, r in enumerate(cc, 5):
    for j, v in enumerate(r, 1):
        ws.cell(i, j, v)
    ws.cell(i, 7).number_format = "dd/mm/yyyy"
    for k, an in enumerate([2027, 2028, 2029, 2030]):
        L = get_column_letter(9 + k)
        ws[f"{L}{i}"] = f"=IF($B{i}={an},$C{i},0)+MAX(0,MIN(12,({an}-YEAR($G{i}))*12+13-MONTH($G{i})))*($D{i}-$E{i})/12"
        ws[f"{L}{i}"].number_format = "0.0"
    ws[f"M{i}"] = f"=SUM(I{i}:L{i})"
    ws[f"M{i}"].number_format = "0.0"
    ws[f"N{i}"] = f"=IF($B{i}=2027,$C{i},0)"
ws["I15"] = 45  # option Talvo 3 : payée une fois en 2027
ws["M15"] = "=SUM(I15:L15)"
ws["A17"] = "Formule de chaque année : construction si c'est l'année de construction + mois en service dans l'année × (fonctionnement − éteint) / 12 (exemple du sujet, règle 4)."
ws["A18"] = "Contrôle de l'exemple du sujet (100 k€, 24 k€/an, 12 k€ éteints, 1/10/2027) : doit donner 139."
ws["M18"] = "=100+MAX(0,MIN(12,(2027-2027)*12+13-10))*(24-12)/12+3*12"

# ---------------------------------------------------------------- ARBITRAGE
ws = feuille("ARBITRAGE", "L'arbitrage 2027 dans 1,3 M€", "onglets COUT_COMPLET et DEMANDES_4_CRITERES ; P6 ENVELOPPE_2027")
entete(ws, 4, ["projet", "critère", "retenu 2027 (1/0)", "construction 2027 k€", "fonctionnement ajouté en 2027 k€", "fonctionnement ajouté par an ensuite k€", "coût complet 4 ans k€"], [40, 14, 12, 14, 16, 18, 14])
arb = [("D4 · Factures électroniques", "obligation", 1, 5), ("D3r · Caisses Opaline", "obligation", 1, 6), ("D5 · Second site", "risque", 1, 7),
       ("WMS 8 SaaS (ajouté)", "risque", 1, 8), ("D2 · PIM", "dépendances", 1, 9), ("D1 · Maisonia → 2028", "dépendances", 0, 10),
       ("D8 · Fusion fidélité → T1 2028", "dépendances", 0, 11), ("D7 · Application vendeurs → 2029", "dépendances", 0, 12), ("D6 · Assistant d'IA → 2029", "valeur", 0, 13)]
for i, (p, c, s, src) in enumerate(arb, 5):
    ws.cell(i, 1, p)
    ws.cell(i, 2, c)
    ws.cell(i, 3, s)
    ws.cell(i, 4, f"=C{i}*COUT_COMPLET!C{src}")
    ws.cell(i, 5, f"=C{i}*(COUT_COMPLET!I{src}-COUT_COMPLET!N{src})")
    ws.cell(i, 6, f"=C{i}*(COUT_COMPLET!D{src}-COUT_COMPLET!E{src})")
    ws.cell(i, 7, f"=C{i}*COUT_COMPLET!M{src}")
    for L in "EG":
        ws[f"{L}{i}"].number_format = "0.0"
ws["A14"] = "TOTAL retenu"
ws["A14"].font = B
for L in "DEFG":
    ws[f"{L}14"] = f"=SUM({L}5:{L}13)"
    ws[f"{L}14"].number_format = "0.0"
ws["A15"] = "Enveloppe 2027 (P6)"
ws["D15"] = 1300
ws["A16"] = "Reste non engagé (réserve pour les reprises de données)"
ws["D16"] = "=D15-D14"
ws["A17"] = "Contrôle : construction ≤ enveloppe"
ws["D17"] = '=IF(D14<=D15,"OK","DÉPASSEMENT")'
ws["A19"] = "Hors enveloppe, pour mémoire : intégration de Valdorée 450 k€ (budget du rachat, P6) ; maintenance étendue Talvo 3 45 k€ (fonctionnement, seulement si le jalon de juin glisse, P9)."
ws["A20"] = "Run 2026 (P6)"
ws["D20"] = 4900
ws["A21"] = "Fonctionnement ajouté par an / run 2026"
ws["D21"] = "=F14/D20"
ws["D21"].number_format = "0.0%"

# ---------------------------------------------------------------- CALENDRIER 2027
ws = feuille("CALENDRIER_2027", "Le calendrier 2027, semaine par semaine", "P5 (durées), P4 E1 et P5 D3 (lots Opaline), P4 E5 (WMS hors nov.-déc.), P6 (intégration de janvier à septembre)")
from datetime import timedelta
lundis = [date(2027, 1, 4) + timedelta(weeks=k) for k in range(52)]
ws.cell(4, 1, "tâche").font = B
ws.column_dimensions["A"].width = 52
for j, d in enumerate(lundis, 2):
    c = ws.cell(4, j, d.strftime("%d/%m"))
    c.font = Font(bold=True, size=8)
    c.alignment = Alignment(text_rotation=90)
    ws.column_dimensions[get_column_letter(j)].width = 3.2
taches = [
    ("D4 · SIREN corrigés (DAF)", date(2027, 1, 4), date(2027, 2, 26), "C9C9C9"),
    ("D4 · Factures électroniques (3 mois) → en service 1/4", date(2027, 1, 4), date(2027, 3, 31), OCRE),
    ("D5 · Second site (6 mois) → en service 1/7", date(2027, 1, 4), date(2027, 6, 30), OCRE),
    ("D5 · Premier test du plan de reprise", date(2027, 9, 13), date(2027, 9, 19), "2A5B8C"),
    ("D2 · PIM phase 1 : reprise et correspondance des codes", date(2027, 1, 4), date(2027, 6, 30), OCRE),
    ("JALON 15/06 : codes prêts ? sinon commander Talvo 3 étendu", date(2027, 6, 14), date(2027, 6, 20), "C00000"),
    ("D2 · PIM phase 2 : complétude, flux vers le site → 1/10", date(2027, 7, 1), date(2027, 9, 30), OCRE),
    ("WMS 8 SaaS (6 mois) → en service 1/8", date(2027, 2, 1), date(2027, 7, 31), OCRE),
    ("WMS 8 · stabilisation avant le pic", date(2027, 8, 2), date(2027, 10, 31), "E8C4A8"),
    ("Intégration Valdorée : préparation (hors enveloppe)", date(2027, 1, 4), date(2027, 8, 31), "777777"),
    ("Lot 1 (Carpentras + 1) : pose 18/8, bascule 1/9, accompagnement", date(2027, 8, 16), date(2027, 9, 14), "2A5B8C"),
    ("Lot 2 : pose 15/9, bascule 29/9, accompagnement", date(2027, 9, 15), date(2027, 10, 12), "2A5B8C"),
    ("Lot 3 : pose 13/10, bascule 27/10, accompagnement", date(2027, 10, 13), date(2027, 11, 9), "2A5B8C"),
    ("Lot 4 : pose 10/11, bascule 24/11, accompagnement → 7/12", date(2027, 11, 10), date(2027, 12, 7), "2A5B8C"),
    ("Kestria et Talvo 3 éteints (fin de maintenance Talvo 31/12)", date(2027, 12, 8), date(2027, 12, 31), "C9C9C9"),
    ("Gel des changements web/entrepôt (pic)", date(2027, 11, 1), date(2027, 12, 31), "F3E3D6"),
    ("Pointe des magasins (avril-mai) : aucune bascule", date(2027, 4, 1), date(2027, 5, 31), "F3E3D6"),
]
for i, (t, d0, d1, col) in enumerate(taches, 5):
    ws.cell(i, 1, t)
    for j, lu in enumerate(lundis, 2):
        if lu + timedelta(days=6) >= d0 and lu <= d1:
            ws.cell(i, j).fill = PatternFill("solid", fgColor=col)

# ---------------------------------------------------------------- FEUILLE DE ROUTE
ws = feuille("FEUILLE_DE_ROUTE", "La feuille de route 2027-2030 dans l'argent prévu", "P6 (1 300 k€ en 2027, ~1 400 k€/an ensuite) ; onglet COUT_COMPLET")
entete(ws, 4, ["projet", "critère", "2027", "2028", "2029", "2030", "chiffre de réussite"], [44, 14, 9, 9, 9, 9, 70])
fr = [
    ("D4 · Factures électroniques", "obligation", "=COUT_COMPLET!C5", 0, 0, 0, "100 % des ~6 200 factures mensuelles aux artisans émises par la plateforme dès avril 2027, moins de 1 % de rejets"),
    ("D3r · Caisses Opaline Valdorée", "obligation", "=COUT_COMPLET!C6", 0, 0, 0, "8 magasins sur Opaline au 7/12/2027 ; 0 € de ventes perdues au carnet en 2028 (74 k€ en 7 mois en 2026)"),
    ("D5 · Second site", "risque", "=COUT_COMPLET!C7", 0, 0, 0, "test de septembre 2027 : redémarrage en 4 h au plus, 15 min de saisie perdue au plus"),
    ("WMS 8 SaaS", "risque", "=COUT_COMPLET!C8", 0, 0, 0, "0 vague en erreur en décembre 2027 à 12 000 lignes/jour (11 arrêts, 431 k€ en 2025)"),
    ("D2 · PIM", "dépendances", "=COUT_COMPLET!C9", 0, 0, 0, "100 % des produits Valdorée avec un code Ocrelia au 30/06/2027 ; < 5 % de fiches refusées au nouveau test Maisonia (38 % aujourd'hui)"),
    ("D8 · Fusion fidélité", "dépendances", 0, "=COUT_COMPLET!C11", 0, 0, "une seule carte pour 33 magasins avant le printemps 2028"),
    ("D1 · Maisonia", "dépendances", 0, "=COUT_COMPLET!C10", 0, 0, "boutique ouverte avant Noël 2028, < 2 % d'annulations sur 30 jours"),
    ("Refonte de Comet (à chiffrer en 2027 par la DSI)", "risque", 0, "à chiffrer", 0, 0, "aucun montant dans les pièces : non financé tant qu'il n'est pas chiffré"),
    ("D7 · Application vendeurs", "dépendances", 0, 0, "=COUT_COMPLET!C12", 0, "après la refonte de Comet (stock en temps réel)"),
    ("D6 · Assistant d'IA", "valeur", 0, 0, "=COUT_COMPLET!C13", 0, "après le PIM et la règle IA du comité d'architecture"),
    ("Remplacement d'Artidoc ; nouveau cube ; ouvertures de magasins (40 en 2030)", "valeur", 0, 0, 0, "à chiffrer", "études à mener en 2028-2029"),
]
for i, r in enumerate(fr, 5):
    for j, v in enumerate(r, 1):
        ws.cell(i, j, v)
ws["A17"] = "Construction engagée"
ws["A17"].font = B
for L in "CDEF":
    ws[f"{L}17"] = f"=SUM({L}5:{L}15)"
ws["A18"] = "Argent prévu (P6)"
ws["C18"], ws["D18"], ws["E18"], ws["F18"] = 1300, 1400, 1400, 1400
ws["A19"] = "Reste pour les projets à chiffrer"
for L in "CDEF":
    ws[f"{L}19"] = f"={L}18-{L}17"
ws["A20"] = "Contrôle"
for L in "CDEF":
    ws[f"{L}20"] = f'=IF({L}17<={L}18,"OK","DÉPASSEMENT")'

# ---------------------------------------------------------------- GOUVERNANCE
ws = feuille("GOUVERNANCE", "Qui répond, et les décisions qui ne coûtent rien", "P2 (colonne responsable), P4, P7, P8-b")
entete(ws, 4, ["décision", "qui", "quand", "pièce qui la fonde"], [70, 30, 18, 40])
gov = [
    ("Ne plus jamais changer un IBAN sur e-mail : contre-appel au numéro déjà connu, saisie par la comptabilité, validation par la DAF ; bloquer la demande Bois du Calavon", "DAF (Sophie Marchetti)", "dès le 15/12/2026", "P8-b (domaine boisducalavon-fr.com), P4 E2"),
    ("Interdire de coller des données clients dans une IA gratuite ; tout usage d'IA passe par le comité d'architecture", "DG, sur avis du DPO", "dès le 15/12/2026", "P4 E3"),
    ("Nommer un responsable des tableaux de bord (le cube) et l'inscrire au portefeuille", "DAF", "janvier 2027", "P4 E2, P7 (46 incidents)"),
    ("Horalys : un responsable (DRH), un contrat payé par la DSI, puis le planning Valdorée dans Mirelis", "DRH (Nathalie Ferrand)", "janvier 2027", "P4 E3, P7, P2 L13"),
    ("Informer les 95 000 contacts Valdorée et leur permettre de refuser avant toute campagne Ocrelia ; garder le choix le plus restrictif", "Marketing (Olivier Garnier) avec le DPO", "T1-T3 2027", "P4 E6"),
    ("Sortir les bandes du siège chaque semaine et le disque USB de Carpentras chaque nuit, jusqu'à D5 et la bascule", "DSI (Karim Benali)", "janvier 2027", "P4 E1, P4 E6"),
    ("Mettre un second développeur en binôme sur Comet et documenter", "DSI", "janvier 2027", "P2 L07, P4 E1"),
    ("Créer le comité d'architecture : un seul maître par donnée (PIM : fiches ; ERP : prix et stock ; Clientys : client) et un seul code produit (le code Ocrelia)", "DG ; DSI secrétaire", "janvier 2027", "P5 D2, P4 E6, aide-mémoire § 7"),
    ("Tout logiciel payé par un service passe au portefeuille de la DSI ; rapprocher les 102 k€ non tracés", "DSI et DAF", "T1 2027", "P2, P6, P4 E1"),
    ("Jalon du 15/06/2027 : si les codes produits ne sont pas prêts, commander la maintenance étendue Talvo 3 (avant le 30/06)", "Comité stratégique", "15/06/2027", "P9"),
    ("Corriger les 8 % de SIREN invalides avant D4", "DAF", "février 2027", "P2 L11, P8-c"),
]
lignes(ws, 5, gov)
r0 = 5 + len(gov) + 2
ws.cell(r0, 1, "Qui répond de chaque logiciel (responsable métier) : voir P2_TIME colonne responsable ; à ajouter : cube → DAF ; Horalys → DRH ; PIM → directeur de l'offre (Thierry Fabre) ; WMS 8 → Samir Haddad").font = B

# ---------------------------------------------------------------- JOURNAL
ws = feuille("JOURNAL_CONTRADICTIONS", "Le journal des contradictions", "toutes les pièces")
entete(ws, 4, ["n°", "le fait", "la pièce qui le dit", "la pièce qui dit autre chose", "ce qu'il faut vérifier", "ce que nous avons tranché, et pourquoi"], [4, 34, 26, 34, 30, 60])
jr = [
    (1, "Les 8 magasins basculent le même jour, le 1/9/2027", "P1, P6", "Opaline : deux magasins à la fois, 4 semaines par lot (P4 E1, P5 D3) ; Talvo 3 ne parle qu'à Kestria (P4 E6) ; DAF et Claire inquiètes (P4 E2, E6)", "un magasin peut-il basculer sans caisses compatibles ?", "Non. Bascule en 4 lots de 2, du 1/9 au 24/11/2027 : premier lot à la date du DG, fini avant la fin de Talvo 3 (31/12/2027), hors pointe d'avril-mai."),
    (2, "« Nos fiches sont prêtes »", "P4 E4 (L. Vidal), P8-a (sa réponse)", "Test Maisonia : 38 % refusées pour 5 % admis (P8-a) ; 38,2 % des fiches P10 ont un défaut (P10_QUALITE)", "mesurer sur P10", "La mesure gagne : les fiches ne sont pas prêtes ; D1 dépend du PIM."),
    (3, "D1 n'a « aucune » dépendance", "P5 D1", "La fiche elle-même demande d'adapter Comet et le WMS ; WMS saturé en décembre (P4 E5) ; stock 4 h contre 15 min exigées (P8-a)", "ce que Maisonia exige", "D1 dépend du PIM, du WMS 8 et du stock : reportée en 2028."),
    (4, "NIS2 nous oblige à un plan de reprise", "P4 E1, P5 D5", "Directive non transposée en France au 07/12/2026 ; commerce non alimentaire hors annexes", "EUR-Lex, Assemblée nationale (07/12/2026)", "Pas d'obligation : D5 est financée au titre du risque (16/12/2025)."),
    (5, "On a jusqu'en 2027 pour émettre des factures électroniques", "P4 E2 (avant septembre)", "P8-c, P5 D4, entreprendre.service-public.gouv.fr : 1/9/2026 pour les ETI", "taille d'Ocrelia", "ETI : obligation depuis le 1/9/2026, Ocrelia est en retard ; D4 en premier."),
    (6, "D3 : Talvo 5, « sans former les équipes », aucune dépendance", "P5 D3, P4 E3", "Le connecteur Talvo 5 vers l'ERP Ocrelia n'est pas chiffré (P4 E6) ; Opaline 230 k€ (P4 E1, P5 D3)", "coût complet des deux options", "Opaline : 198 k€ sur 4 ans contre 326 k€, mêmes caisses partout (P1), mode hors ligne."),
    (7, "D8 : données personnelles « sans objet »", "P5 D8", "Avis du DPO : consentement donné à Valdorée seulement (P4 E6)", "base légale des e-mails", "D8 touche 95 000 personnes : reportée après information des contacts."),
    (8, "D2 « à faire avant l'intégration » ; PIM en 9 mois dès janvier", "P5 D2", "Bascule le 1/9 (P1) : un PIM fini en octobre arrive trop tard ; la correspondance n'est pas dans les 450 k€ (P6)", "ce dont la bascule a besoin", "D2 financée et découpée : phase 1 (codes) finie au 30/06, phase 2 (fiches) au 1/10."),
    (9, "9 000 produits communs, 15 % sans EAN", "P4 E6, P5 D2", "Mesure P10 : 42,8 % × 21 000 ≈ 9 000 ; 16,4 % sans EAN ; mais seuls 36 % se reconnaissent par l'EAN, et 2 EAN communs sont faux", "rapprochement P10", "Chiffre confirmé ; le rapprochement exige une règle écrite et une vérification humaine."),
    (10, "Le portefeuille liste les logiciels", "P2", "Cube (P3, P7), Horalys (P4 E3, P7), IA gratuite (P4 E3) absents ; L14 manque ; 102 k€ d'écart avec la comptabilité (P6)", "croiser P2 avec P3, P6, P7", "Portefeuille incomplet : 3 lignes ajoutées ; règle « tout passe par la DSI »."),
    (11, "Maisonia : « 6 M€ de ventes dès la première année »", "P4 E4, P5 D1", "Aucune pièce ne le vérifie ; l'entrepôt « ne tient pas » en décembre (P4 E5)", "base du chiffre", "Pris comme une promesse de ventes, pas comme un gain (QUESTIONS) ; ne fait pas passer D1 avant ses dépendances."),
    (12, "Changer l'IBAN « sur demande écrite du fournisseur »", "P4 E2", "La demande vient de boisducalavon-fr.com, le site est boisducalavon.fr (P8-b)", "l'expéditeur", "Tentative de fraude probable : bloquer, contre-appeler, double validation."),
    (13, "Le WMS est à l'entrepôt", "intuition (« WMS entrepôt Salon », P3)", "Le WMS tourne à Aix (P2 L08, P4 E1, E5) : le 16/12, l'entrepôt s'est arrêté", "hébergement", "Le WMS est dans le point dur ; le WMS 8 en SaaS l'en sort."),
    (14, "D5 copie « les serveurs du siège » : ERP, Comet, WMS, comptes pros, tableaux de bord", "P5 D5", "Le serveur central des caisses est aussi dans la salle (P4 E1, P3)", "liste des serveurs", "D5 doit inclure le serveur central des caisses."),
    (15, "Intégrer Valdorée en 18 mois, une seule carte de fidélité", "P1", "D8 ne tient ni dans l'enveloppe après les obligations et risques, ni avant l'information RGPD des contacts", "dates", "Point faible assumé : la carte unique arrive au T1 2028, six mois après l'objectif."),
]
lignes(ws, 5, jr)

os.remove(rappro_csv)
wb.save(SORTIE)
print("classeur écrit :", SORTIE)
