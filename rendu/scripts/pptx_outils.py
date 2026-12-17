"""Outils communs pour construire les slides sur le thème Ocrelia (python-pptx)."""
import copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

OCRE, TEXTE, GRIS, SABLE, CLAIR, BLEU = "9C4A1A", "222222", "777777", "F3E3D6", "FBF8F5", "2A5B8C"
ROUGE, VERT, VIOLET, BLANC, GRIS_CLAIR = "C0392B", "2E7D32", "6A3D9A", "FFFFFF", "D9D9D9"


def rgb(h):
    return RGBColor.from_string(h)


def nouvelle_presentation(theme):
    prs = Presentation(theme)
    lst = prs.slides._sldIdLst
    for sid in list(lst):
        prs.part.drop_rel(sid.get(qn("r:id")))
        lst.remove(sid)
    return prs


def layout(prs, nom):
    return next(l for l in prs.slide_layouts if l.name == nom)


def _ph(slide, idx):
    for ph in slide.placeholders:
        if ph.placeholder_format.idx == idx:
            return ph
    return None


def slide_contenu(prs, titre, sources, taille_titre=22):
    s = prs.slides.add_slide(layout(prs, "OCRELIA_CONTENU"))
    t = _ph(s, 101)
    t.text = titre
    for p in t.text_frame.paragraphs:
        for r in p.runs:
            r.font.size = Pt(taille_titre)
    corps = _ph(s, 102)
    corps._element.getparent().remove(corps._element)
    f = _ph(s, 104)
    f.text = "Sources : " + sources
    for p in f.text_frame.paragraphs:
        for r in p.runs:
            r.font.size = Pt(8)
    f.text_frame.word_wrap = True
    return s


def texte(slide, x, y, w, h, contenu, taille=11, couleur=TEXTE, gras=False, align=PP_ALIGN.LEFT,
          ancre=MSO_ANCHOR.TOP, italique=False, puces=False, interligne=None):
    """contenu : str, ou liste de str / (str, dict d'options) ; '**x**' en début = gras."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = ancre
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    items = contenu if isinstance(contenu, list) else [contenu]
    for i, it in enumerate(items):
        opts = {}
        if isinstance(it, tuple):
            it, opts = it
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = opts.get("align", align)
        if interligne:
            p.space_after = Pt(interligne)
        _runs(p, ("• " if puces and not opts.get("sanspuce") else "") + it, opts.get("taille", taille),
              opts.get("couleur", couleur), opts.get("gras", gras), italique)
    return tb


def _runs(p, s, taille, couleur, gras, italique=False):
    """Découpe sur ** pour mettre en gras."""
    morceaux = s.split("**")
    for k, m in enumerate(morceaux):
        if not m:
            continue
        r = p.add_run()
        r.text = m
        r.font.size = Pt(taille)
        r.font.color.rgb = rgb(couleur)
        r.font.bold = gras or (k % 2 == 1)
        r.font.italic = italique


def boite(slide, x, y, w, h, titre, sous_titre=None, fond=BLANC, bord=TEXTE, taille=10, couleur=TEXTE,
          forme=MSO_SHAPE.RECTANGLE, epaisseur=1.0, tirets=False, gras=True, align=PP_ALIGN.CENTER,
          ancre=MSO_ANCHOR.MIDDLE, taille_sous=8):
    sh = slide.shapes.add_shape(forme, Inches(x), Inches(y), Inches(w), Inches(h))
    if fond is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fond)
    if bord is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = rgb(bord)
        sh.line.width = Pt(epaisseur)
        if tirets:
            sh.line.dash_style = 4  # dash
    sh.shadow.inherit = False
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = ancre
    for m in ("margin_left", "margin_right"):
        setattr(tf, m, Inches(0.04))
    tf.margin_top = tf.margin_bottom = Inches(0.01)
    p = tf.paragraphs[0]
    p.alignment = align
    _runs(p, titre, taille, couleur, gras)
    if sous_titre:
        for ligne in sous_titre.split("\n"):
            p2 = tf.add_paragraph()
            p2.alignment = align
            _runs(p2, ligne, taille_sous, couleur if couleur != TEXTE else "444444", False)
    return sh


def fleche(slide, x1, y1, x2, y2, couleur=BLEU, epaisseur=1.25, tirets=False, double=False, etiquette=None,
           taille=7, dx=0.0, dy=0.0, couleur_texte=None, largeur_etiquette=1.3):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(couleur)
    c.line.width = Pt(epaisseur)
    ln = c.line._get_or_add_ln()
    if tirets:
        prst = etree.SubElement(ln, qn("a:prstDash"))
        prst.set("val", "dash")
    if double:
        h = etree.SubElement(ln, qn("a:headEnd"))
        h.set("type", "triangle")
    t = etree.SubElement(ln, qn("a:tailEnd"))
    t.set("type", "triangle")
    if etiquette:
        mx, my = (x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy
        tb = texte(slide, mx - largeur_etiquette / 2, my - 0.11, largeur_etiquette, 0.22, etiquette, taille=taille,
                   couleur=couleur_texte or couleur, align=PP_ALIGN.CENTER, ancre=MSO_ANCHOR.MIDDLE)
        tb.fill.solid()
        tb.fill.fore_color.rgb = rgb(BLANC)
    return c


def pastille(slide, x, y, n, couleur=ROUGE, d=0.28, taille=10):
    return boite(slide, x - d / 2, y - d / 2, d, d, str(n), fond=couleur, bord=None, taille=taille, couleur=BLANC,
                 forme=MSO_SHAPE.OVAL)


def tableau(slide, x, y, w, data, largeurs, taille=8.5, hauteur_ligne=0.25, entete=True, fonds=None,
            gras_col0=False, couleur_entete=OCRE, h=None):
    """data : liste de lignes ; largeurs en pouces ; fonds : dict {(i,j) ou i: couleur}."""
    hauteur_ligne = h or hauteur_ligne
    nl, nc = len(data), len(data[0])
    gt = slide.shapes.add_table(nl, nc, Inches(x), Inches(y), Inches(w), Inches(hauteur_ligne * nl))
    tbl = gt.table
    # pas de style de bandes
    tblPr = gt._element.graphic.graphicData.tbl.tblPr
    tblPr.set("bandRow", "0")
    tblPr.set("firstRow", "0")
    for j, lw in enumerate(largeurs):
        tbl.columns[j].width = Inches(lw)
    for i in range(nl):
        tbl.rows[i].height = Inches(hauteur_ligne)
        for j in range(nc):
            cell = tbl.cell(i, j)
            v = data[i][j]
            v = " " if v is None or str(v) == "" else v
            cell.margin_left = cell.margin_right = Inches(0.04)
            cell.margin_top = cell.margin_bottom = Inches(0.02)
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            est_entete = entete and i == 0
            coul = BLANC if est_entete else TEXTE
            lignes_ = str(v).split("\n")
            for k, lg in enumerate(lignes_):
                pp = p if k == 0 else tf.add_paragraph()
                _runs(pp, lg, taille, coul, est_entete or (gras_col0 and j == 0))
            cell.fill.solid()
            if est_entete:
                cell.fill.fore_color.rgb = rgb(couleur_entete)
            else:
                f = None
                if fonds:
                    f = fonds.get((i, j), fonds.get(i))
                cell.fill.fore_color.rgb = rgb(f or (CLAIR if i % 2 else BLANC))
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    return gt
