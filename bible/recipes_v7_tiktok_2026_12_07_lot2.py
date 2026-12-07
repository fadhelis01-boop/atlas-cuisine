# -*- coding: utf-8 -*-
"""Favoris TikTok du 07/12/2026, lot 2 : exploration des créateurs « nouveaux » (profils jamais consultés) du
08/12/2026, interrompue proprement à un CAPTCHA (@nutriefficace / @ouidad.drss) après 49 profils sur 60. Les 13
fiches ci-dessous sont les plats bien identifiés, non déjà couverts par ATLAS, repérés dans ce lot. NON TESTÉES EN
CUISINE (Tome 7 §2)."""
from recipes_v2_base import *
from recipes_v6_tiktok_plats import C

TT = "https://www.tiktok.com/"
def V(author, vid):
    return (f"@{author}", f"{TT}@{author}/video/{vid}")

CI = "Afrique subsaharienne › Côte d'Ivoire"; SN = "Afrique subsaharienne › Sénégal"; CORSE = "France › Corse"
FR_BASE = "France › Cuisine de base"; AM = "Amérique du Nord › États-Unis"
MIL = "Millet / sorgho"; CABRI = "Chèvre / cabri"; DATTES = "Pâte de dattes"; COMPOTE = "Compote sans sucre ajouté"

K("pastel_banane_plantain", "Pastels à la banane plantain", "Pastel ivoirien", CI, "G", 2, 20, 35, 0, "€",
  "Friteuse ou poêle profonde.",
  "Le pastel ivoirien version sucrée : une pâte fine et croustillante autour d'une farce fondante à la banane "
  "plantain bien mûre, frite jusqu'au doré.",
  [f"4|bananes plantain mûres|Plantain|3", f"400 g|de farine|{F55}|2",
   f"2|œufs|{OEUF}|1", f"80 g|de sucre|{SUCRE}|2", "1 pincée|de sel|Sel fin / gros sel / fleur de sel|1",
   f"50 cl|d'huile de friture|{HN}|3", "1 c. à c.|de cannelle|Cannelle (bâton / poudre)|1?"],
  ["**Farce.** Plantains écrasés à la fourchette en purée grossière avec le sucre et la cannelle : elle doit "
   "rester un peu filandreuse, pas lisse.",
   "**Pâte.** Farine, œufs, une pincée de sel et un peu d'eau tiède mélangés jusqu'à une pâte souple qui se "
   "travaille sans coller, étalée fine (2-3 mm) et découpée en disques de 10 cm.",
   "**Garnir.** Une cuillère de farce au centre de chaque disque, replié en chausson, bords bien scellés à l'eau "
   "pour qu'ils ne s'ouvrent pas à la friture.",
   "**Frire.** Huile à 170 °C (un morceau de pâte y remonte en 10 secondes) : 3-4 min par face jusqu'à bien dorés, "
   "égouttés sur papier absorbant."],
  tips=["La pâte se travaille mieux un peu reposée (15 min sous film) : elle s'étale plus fine sans se rétracter."],
  keep="2 jours au frigo, réchauffés à la poêle.", age=3, kids="✓ dès 3 ans.",
  credit=C(V("aissa_kitchen", "7610381070722256160")))

K("beurre_maison", "Beurre maison", "Beurre baratté", FR_BASE, "Ba", 1, 15, 0, 0, "€",
  "Batteur ou bocal fermé.",
  "Un vrai beurre fermier en 15 minutes, juste en battant de la crème trop longtemps : elle finit toujours par "
  "se séparer en beurre et petit-lait.",
  [f"50 cl|de crème liquide entière bien froide|{CL}|3", "1 pincée|de sel (beurre demi-sel)|Sel fin / gros sel / fleur de sel|1?"],
  ["**Battre.** Crème froide fouettée au batteur électrique (ou secouée dans un bocal fermé) : elle passe par "
   "une chantilly ferme, puis « casse » soudain en grains de beurre jaune pâle noyés dans un liquide blanc "
   "(le petit-lait) — continuer jusqu'à cette séparation nette, 8-12 min.",
   "**Égoutter.** Petit-lait filtré (gardé pour des crêpes ou un gâteau), grains de beurre rassemblés à la main "
   "sous l'eau froide.",
   "**Laver.** Beurre rincé et pressé sous l'eau froide 2-3 min jusqu'à ce qu'elle sorte claire (sinon il "
   "rancit vite).",
   "**Façonner.** Malaxé avec le sel si désiré, pressé en motte ou en pot, 1 h au frigo pour bien raffermir."],
  tips=["Une crème trop tiède ne « casse » jamais bien : sortir le bol et la crème du frigo juste avant de battre."],
  keep="2 semaines au frigo, 3 mois au congélateur.", age=3, kids="✓ dès 3 ans.",
  credit=C(V("cheffe.madelaine", "7709574752121277728")))

EN_PLUS_2026_12_07_LOT2 = {
    # Déjà dans ATLAS : vidéo rattachée à la fiche existante, pas de nouvelle fiche.
    "mafe_boeuf": [V("aissa_kitchen", "7716139412664503585")],
    "buche_chocolat": [V("lyly592477", "7714447754193423649")],  # même technique génoise roulée + ganache chocolat
    "pate_tartiner_maison": [V("cheffe.madelaine", "7709132464337243425")],  # version sans sucre ajouté, même principe
    "boeuf_bourguignon": [V("chesterfoodies", "7716511614479895847"), V("bistro.blandine", "7680122135519530272")],
    "cordon_bleu_dinde": [V("bistro.blandine", "7680122135519530272")],
    "accras_morue": [V("monsieurmadame75017", "7710303030280752406")],
    "suya_poulet": [V("chef.mina", "7711453115278494998")],
    "sole_meuniere": [V("chesterfoodies", "7716102012038925601")],
    "foie_gras_mi_cuit": [V("lardoise_porto_vecchio", "7713237128913620263")],
    "ketchup": [V("lardoise_porto_vecchio", "7709910676365511969")],
    "flan_patissier": [V("leflanboyant", "7712054875533724961")],
    "bissap": [V("les.delice.d.ines", "7716110427020709159")],
    "red_velvet_cake": [V("bonappetit_001", "7713945107430526247")],
    "thiou_poulet": [V("niangcook", "7709176610699676960")],
    "riz_gras_camerounais": [V("lacuisinedemarina", "7709928375929851169"), V("inesessenam", "7700724615823297825")],
    "pates_gorgonzola_endives": [V("chesterfoodies", "7714337566836804897")],
    "naan_fromage_boeuf": [V("ammey.food", "7712947847641042215")],
    "tuiles_parmesan": [V("lardoise_porto_vecchio", "7716138190263946529")],
}
