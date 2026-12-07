# -*- coding: utf-8 -*-
"""Classe les vidéos lues le 07/12/2026 : favoris TikTok ajoutés depuis le 20/11 (compte connecté par le propriétaire)
ET les profils de créateurs explorés ce jour (nouveaux et déjà connus, revisités). Écrit favoris_2026-12-07_classes.md
au format de tiktok_favoris_classes.md, lu par bible/export_app_data.py. Seuls le lien, l'auteur et un titre court tiré
de la légende sont publiés (crédit + lien, rien n'est copié). Les favoris hors cuisine ne sont jamais relevés."""
import json, os, re
from classement import ALCOHOL, PORK, clean, nrm, section_from_fiche, section_of
from hors_cuisine import is_hors_cuisine

HERE = os.path.dirname(os.path.abspath(__file__))
DB = json.load(open(os.path.join(HERE, "prive", "legendes_tiktok.json"), encoding="utf-8"))
ORDER = ["🎉", "🌍 Afrique", "🌍 Maghreb", "🌍 Moyen-Orient", "🌏 Asie", "🌍 Europe : Italie", "🌍 Europe : autres", "🇫🇷 France", "🌎 Amériques", "🍔", "🥖", "🥫", "🍯", "🍰", "🥤", "🔪", "♻️", "❓"]
SECTIONS = {"relevé 07/12", "profil créateur 07/12"}

def title_of(desc):
    t = re.sub(r"#\S+|@\S+", " ", desc or "")
    first = re.split(r"\n|ingr[ée]dients?\s*:?|🛒|📝|recipe\s*:|\s\d+(?:[.,]\d+)?\s?(?:g|gr|kg|ml|cl|l)\b|\b(?:pour|for) (?:la|le|les|the) (?:base|pâte|crème|farce|sauce)\b",
                     t, flags=re.I)[0]
    return clean(first) or clean(t)

groups, kept, skipped = {}, 0, 0
for url, v in DB.items():
    if v.get("missing") or v.get("section") not in SECTIONS: continue
    if is_hors_cuisine(url): continue
    desc = v.get("desc", "")
    t = title_of(desc)
    sec = section_of(t + " " + desc[:200])
    if sec and sec.startswith("❓"): sec = section_from_fiche(url) or sec
    if sec and sec.startswith("❓"):
        alt = section_of(desc[:700])
        if alt and not alt.startswith(("❓", "🥤", "🔪")): sec = alt
    if sec is None or len(t) < 4 or re.search(r"\bCOSORI\b|mon allié au quotidien|commandes? ?& ?informations|numéro de commande", desc, re.I): skipped += 1; continue
    n = nrm(desc).replace("demi-sel", "")
    tags = (" · 🐖 porc probable" if PORK.search(n) else "") + (" · 🍷 alcool" if ALCOHOL.search(n) else "")
    photo = " · carrousel photo" if "/photo/" in url else ""
    groups.setdefault(sec, []).append((int((v.get("stats") or {}).get("collectCount") or 0), f"- [{t}]({url}) · @{v.get('author')}{photo}{tags}"))
    kept += 1

o = ["# 📲 Favoris TikTok du 07/12/2026, classés pour ATLAS\n",
     "> Relevé le 07/12/2026 : les favoris ajoutés depuis le 20/11 (compte connecté par le propriétaire), jusqu'au premier favori déjà connu, "
     "et les profils de créateurs explorés ce jour (nouveaux et déjà connus revisités). Une page à la fois, sans contourner la protection de TikTok.",
     f"> **{kept} vidéos de cuisine classées**, {skipped} écartées (hors recette, légende trop vague, ou publication commerciale). Les favoris hors cuisine ne sont pas relevés.",
     "> Liens crédités uniquement : les vidéos se lisent dans ATLAS par l'intégration officielle de TikTok ; rien n'est copié.",
     "> Triées par nombre d'enregistrements dans chaque rubrique.\n"]
for sec in sorted(groups, key=lambda s: next((i for i, p in enumerate(ORDER) if s.startswith(p)), 99)):
    rows = sorted(groups[sec], key=lambda x: -x[0])
    o.append(f"\n## {sec} ({len(rows)})\n"); o += [r for _, r in rows]
open(os.path.join(HERE, "favoris_2026-12-07_classes.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
print(kept, "classées ;", skipped, "écartées ;", {k: len(v) for k, v in groups.items()})
