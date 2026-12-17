"""Rapprochement des extraits produits P10 (Ocrelia / Valdorée).

Niveaux :
  1 sur      : même EAN, et même marque, même type et mêmes valeurs (dimensions, contenance, lot)
  2 conflit  : même EAN, mais la description ne correspond pas (EAN faux d'un côté) -> vérification humaine
  3 probable : pas d'EAN commun, mais marque + type + valeurs identiques, un seul candidat -> règle écrite
  4 ambigu   : marque + type + valeurs identiques, plusieurs candidats -> vérification humaine
  5 aucun    : pas d'équivalent dans l'extrait Ocrelia
Usage : python rapprochement_produits.py <dossier donnees> <fichier sortie csv>
"""
import re, sys, unicodedata
import pandas as pd

TYPES = {"VIS": "VIS", "AMP": "AMPOULE", "STR": "STRATIFIE", "PAR": "STRATIFIE", "TER": "TERREAU",
         "PAN": "PANNEAU", "CHE": "CHEVILLE", "CAB": "CABLE", "MET": "METRE", "RAC": "RACCORD",
         "TUY": "TUYAU", "ROU": "ROULEAU", "PEI": "PEINTURE", "MIT": "MITIGEUR", "PER": "PERCEUSE"}
# mots qui distinguent deux variantes de même dimension
VARIANTES = ["CHENE BLANCHI", "CHENE NATUREL", "CHENE GRIS", "NOYER", "AGRUMES", "POTAGER", "FLEURIES",
             "UNIVERSEL", "CHROM", "INOX", "NOIR", "BLANC", "BLC", "2700", "4000", "6500", "MAT", "SATIN"]


def ascii_up(s):
    return unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().upper()


def cle(marque, libelle):
    s = ascii_up(libelle)
    typ = TYPES.get(s[:3], s.split()[0])
    nums = tuple(re.findall(r"\d+(?:[.,]\d+)?", s.replace(",", ".")))
    var = []
    for w in VARIANTES:
        if w in s:
            var.append("BLANC" if w == "BLC" else w)
    if "UNIVERSEL" in var or not var:
        pass
    return (ascii_up(marque).strip(), typ, nums, tuple(sorted(set(var) - {"MAT"})))


def main(dossier, sortie):
    o = pd.read_csv(f"{dossier}/produits-ocrelia-extrait.csv", sep=";", decimal=",", dtype={"ean": str})
    v = pd.read_csv(f"{dossier}/produits-valdoree-extrait.csv", sep=";", decimal=",", dtype={"ean": str})
    o["cle"] = [cle(m, l) for m, l in zip(o.marque, o.libelle)]
    v["cle"] = [cle(m, l) for m, l in zip(v.fournisseur, v.designation)]
    par_ean = o.dropna(subset=["ean"]).set_index("ean")
    par_cle = o.groupby("cle")["code_article"].apply(list)
    lignes = []
    for _, r in v.iterrows():
        niveau, code, motif = "5 aucun", "", "aucun équivalent dans l'extrait"
        if isinstance(r.ean, str) and r.ean in par_ean.index:
            oc = par_ean.loc[r.ean]
            if oc.cle == r.cle:
                niveau, code, motif = "1 sur", oc.code_article, "même EAN, même description"
            else:
                niveau, code, motif = "2 conflit", oc.code_article, f"même EAN mais « {oc.libelle} »"
        else:
            cands = par_cle.get(r.cle, [])
            if len(cands) == 1:
                niveau, code, motif = "3 probable", cands[0], "marque, type et valeurs identiques"
            elif len(cands) > 1:
                niveau, code, motif = "4 ambigu", " / ".join(cands), f"{len(cands)} candidats"
        lignes.append({"ref_valdoree": r.ref_valdoree, "ean_valdoree": r.ean if isinstance(r.ean, str) else "",
                       "designation": r.designation, "marque": r.fournisseur, "niveau": niveau,
                       "code_ocrelia": code, "motif": motif})
    res = pd.DataFrame(lignes)
    res.to_csv(sortie, sep=";", index=False, encoding="utf-8-sig")
    print(res.niveau.value_counts().sort_index())
    print("sans EAN Valdorée :", (res.ean_valdoree == "").sum())
    print("Ocrelia : EAN vides", o.ean.isna().sum(), "| sans photo", (o.photo == "non").sum(),
          "| description < 50 car.", (o.description.fillna("").str.len() < 50).sum(),
          "| poids vide", o.poids_kg.isna().sum())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
