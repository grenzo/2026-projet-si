"""Notice du dépôt (une page, PDF). Usage : python build_notice.py <sortie.pdf>"""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.units import cm

pdfmetrics.registerFont(TTFont("Arial", "C:/Windows/Fonts/arial.ttf"))
pdfmetrics.registerFont(TTFont("ArialB", "C:/Windows/Fonts/arialbd.ttf"))
OCRE = HexColor("#9C4A1A")
t = ParagraphStyle("t", fontName="ArialB", fontSize=14, textColor=OCRE, spaceAfter=4)
p = ParagraphStyle("p", fontName="Arial", fontSize=8.3, leading=10.2)
pb = ParagraphStyle("pb", parent=p, fontName="ArialB")
N = "Ocrelia – Felipe – Alex – Enzo"
lignes = [
    ("Fichier", "Ce qu'il contient"),
    (f"{N} – notice.pdf", "Cette page : ce que contient chaque fichier déposé."),
    (f"{N} – dossier.pdf", "Le dossier de décision, 15 slides. 1 couverture · 2 décision demandée · 3 carte de l'existant, point dur et "
     "ruptures · 4 grille TIME · 5 indicateurs · 6 obligations · 7 risques, RPO et RTO · 8 demandes aux quatre critères · 9 arbitrage · "
     "10 calendrier 2027 · 11 conditions d'architecture (PIM retenu, Maisonia reportée) · 12 carte cible et hébergement · "
     "13 feuille de route 2027-2030 · 14 chiffres de réussite · 15 décisions gratuites et gouvernance. (Source modifiable : le .pptx du même nom.)"),
    (f"{N} – annexes.pdf", "Six annexes en un fichier. A1 grille TIME détaillée et tableau des flux · A2 incidents par logiciel et par mois, "
     "arrêts de gravité 1, calcul des indicateurs · A3 coût complet sur 4 ans, arbitrage, feuille de route chiffrée · A4 calendrier 2027 "
     "semaine par semaine · A5 mesures sur P10 (rapprochement, qualité des fiches, échantillon relu) et journal des contradictions · "
     "A6 liste des sources, avec dates de consultation."),
    (f"{N} – classeur.xlsx", "Les calculs, avec leurs formules. Onglets : LISEZMOI (sommaire) · P2_TIME (portefeuille, cases TIME, contrôle "
     "contre P6) · P7_INCIDENTS (export brut) · INCIDENTS_SYNTHESE (par logiciel, gravité, mois ; faits isolés) · INDICATEURS · "
     "P10_RAPPRO (rapprochement, extrapolation) · P10_QUALITE (règles Maisonia) · OBLIGATIONS · RISQUES (et RPO/RTO) · "
     "DEMANDES_4_CRITERES · COUT_COMPLET (au mois près, dates en paramètres) · ARBITRAGE (total contre 1 300 k€) · CALENDRIER_2027 · "
     "FEUILLE_DE_ROUTE (chaque année contre P6) · GOUVERNANCE · JOURNAL_CONTRADICTIONS."),
    ("scripts/rapprochement_produits.py", "Calcule le rapprochement des 500 produits Valdorée avec l'extrait Ocrelia (P10) : même EAN et même "
     "description (sûr), même EAN et autre description (EAN faux), règle marque + type + dimensions (probable), aucun équivalent. "
     "Résultat recopié dans l'onglet P10_RAPPRO."),
    ("scripts/build_classeur.py, build_dossier.py, build_annexes.py, pptx_outils.py",
     "Reconstruisent le classeur, le dossier et les annexes à partir des pièces (Python 3, pandas, openpyxl, python-pptx)."),
]
rows = [[Paragraph(a, pb if i == 0 else p), Paragraph(b, pb if i == 0 else p)] for i, (a, b) in enumerate(lignes)]
tab = Table(rows, colWidths=[5.2 * cm, 12.6 * cm])
tab.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), HexColor("#F3E3D6")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                         ("LINEBELOW", (0, 0), (-1, -1), 0.3, HexColor("#BBBBBB")), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
doc = SimpleDocTemplate(sys.argv[1], pagesize=A4, leftMargin=1.6 * cm, rightMargin=1.6 * cm, topMargin=1.5 * cm, bottomMargin=1.2 * cm)
doc.build([Paragraph(f"{N} – notice du dépôt", t),
           Paragraph("Projet Ocrelia · Urbanisation et gouvernance des SI · Polytech Marseille · décembre 2026. Montants en k€ HT. "
                     "Chaque chiffre du dossier cite sa pièce et l'onglet du classeur qui le calcule.", p), Spacer(1, 8), tab, Spacer(1, 8),
           Paragraph("<b>Hypothèses à connaître</b> : mise en service = début de l'année de construction + durée de la fiche P5 (WMS 8 : "
                     "février-juillet, hors pic) ; Opaline comptée à partir du milieu des 4 lots (1/10/2027) ; abonnement SaaS compté à la "
                     "mise en service ; prix de construction de 2026 reconduits pour 2028-2029 ; les ventes perdues ou promises sont des "
                     "ventes, pas des gains.", p)])
