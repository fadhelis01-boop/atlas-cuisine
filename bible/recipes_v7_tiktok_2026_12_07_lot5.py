# -*- coding: utf-8 -*-
"""Favoris TikTok du 07/12/2026, lot 5 : reprise de l'exploration des créateurs « nouveaux » restants, cette fois
avec le navigateur connecté au compte TikTok du propriétaire (plus de CAPTCHA pendant l'exploration des profils).
Seules 3 fiches nouvelles ont pu être rédigées avant que le blocage anti-robot de TikTok n'empêche la collecte des
légendes complètes pour les autres pistes trouvées (@kratos9721, @nutriefficace, @les.saisons.gourm,
@samlafranceoff — voir FAVORIS_TIKTOK_2026-12-07.md § Lot 5 pour la liste détaillée à reprendre). NON TESTÉES EN
CUISINE (Tome 7 §2)."""
from recipes_v2_base import *
from recipes_v6_tiktok_plats import C

TT = "https://www.tiktok.com/"
def V(author, vid):
    return (f"@{author}", f"{TT}@{author}/video/{vid}")

FR_BASE = "France › Cuisine de base"; MAGHREB = "Afrique du Nord › Maghreb"; US = "Amérique du Nord › États-Unis"
CHEVRE_BUCHE = "Chèvre (frais, bûche)"; THON_CONSERVE = "Thon en conserve"; CHEDDAR = "Cheddar"
TORTILLAS = "Tortillas de blé"; CORNICHON = "Cornichon"; MAYO_IND = "Mayonnaise industrielle"

K("flan_caramel_classique", "Flan caramel classique (crème renversée)", "Flan caramel", FR_BASE, "D", 1, 6, 15, 240, "€",
  "Moule à manqué ou à cake, plat pour le bain-marie.",
  "Le flan de grand-mère le plus simple qui soit : un appareil œufs-lait-sucre cuit tout doucement au bain-marie "
  "sur un fond de caramel, qui se renverse en démoulant pour révéler sa coque ambrée et son jus caramel qui nappe "
  "l'assiette.",
  [f"1 L|de lait entier|{LAIT}|3", f"6|œufs|{OEUF}|2", f"150 g|de sucre (pour l'appareil)|{SUCRE}|1",
   "1 c. à c.|d'extrait de vanille|Poudre de vanille|1?", "100 g|de sucre (pour le caramel)|Sucre blanc / roux / cassonade / vergeoise|1",
   "2 c. à s.|d'eau (pour le caramel)|-|1"],
  ["**Caramel.** 100 g de sucre et l'eau chauffés dans une casserole à feu moyen sans remuer (juste en inclinant la "
   "casserole) jusqu'à une couleur ambrée (acajou clair, pas noire) : versé aussitôt au fond du moule, qui fige en "
   "quelques secondes.",
   "**Appareil.** Œufs fouettés avec les 150 g de sucre et la vanille, juste jusqu'à homogène (pas mousseux : des "
   "bulles d'air donneraient un flan troué).",
   "**Lait.** Chauffé jusqu'à frémissant sans bouillir, versé en filet sur les œufs en fouettant doucement, puis "
   "l'appareil filtré au chinois pour retirer les chalazes et les derniers grumeaux.",
   "**Cuisson.** Versé sur le caramel figé, moule posé dans un plat plus grand rempli d'eau chaude à mi-hauteur, "
   "four à 180 °C (th. 6) pendant 40-50 min : le flan est pris quand il tremble légèrement au centre comme une "
   "gelée ferme, sans plus être liquide.",
   "**Refroidir.** Laissé revenir à température ambiante puis 4 h minimum au frigo (une nuit, c'est encore mieux) "
   "avant de démouler : le caramel a besoin de ce temps pour se liquéfier à nouveau et couler en nappant le flan."],
  tips=["Pour démouler sans accroc, passer la lame d'un couteau tout le tour du moule, poser l'assiette de service "
        "dessus et retourner d'un geste franc et unique.",
        "Un flan qui a gonflé en dôme puis s'est affaissé en refroidissant a trop cuit : baisser de 10 °C ou "
        "raccourcir de 5 min la prochaine fois."],
  keep="3 jours au frigo, filmé.", age=2, kids="✓ dès 2 ans.", cats=["enfants"],
  credit=C(V("soreceitas79", "7642737475730885921")))

K("brick_chevre_miel", "Brick au chèvre et au miel", "Brick au chèvre", MAGHREB, "E", 2, 2, 10, 6, "€€",
  "Poêle.",
  "Le mariage sucré-salé le plus simple à réussir avec des feuilles de brick : une bûche de chèvre fondante, un "
  "filet de miel qui caramélise un peu au contact de la poêle chaude, et le craquant de la feuille qui tranche "
  "avec le fromage coulant à l'intérieur.",
  ["4|feuilles de brick|Pâte filo / feuilles de brick|2", f"200 g|de bûche de chèvre|{CHEVRE_BUCHE}|3",
   f"4 c. à s.|de miel liquide|{MIEL}|1", "1 c. à c.|de thym séché|Thym / romarin|1", f"1|jaune d'œuf, pour dorer|{OEUF}|1",
   f"2 c. à s.|d'huile d'olive|{HO}|1"],
  ["**Garnir.** Bûche de chèvre coupée en rondelles d'environ 1 cm ; sur chaque feuille de brick pliée en carré, "
   "déposer 2 rondelles, un filet de miel et une pincée de thym.",
   "**Plier.** Les bords rentrés et serrés fermement vers le centre pour enfermer la garniture, puis la surface "
   "badigeonnée au pinceau avec le jaune d'œuf dilué dans un peu d'eau pour qu'elle dore bien.",
   "**Cuire.** Huile chaude dans une poêle, côté fermé déposé en premier pour bien sceller la feuille, 2 min par "
   "face à feu moyen jusqu'à doré et craquant : le chèvre doit être fondant à cœur sans couler hors de la feuille.",
   "**Servir.** Aussitôt, avec un filet de miel supplémentaire par-dessus et une petite salade de roquette pour "
   "l'amertume qui équilibre le sucré du miel."],
  tips=["Une feuille de brick sèche craque en pliant : la travailler vite, l'empilage restant sous un torchon "
        "humide pendant qu'on garnit les autres."],
  keep="À manger le jour même, ça ne se garde pas bien.", age=4, kids="✓ dès 4 ans, en retirant le miel visible si trop collant pour les petites mains.",
  cats=["enfants"], credit=C(V("soreceitas79", "7685420843513531681")))

K("burritos_cheeseburger_crispy", "Burritos cheeseburger croustillants", "Crispy cheeseburger burritos", US, "P", 2, 4, 25, 10, "€€",
  "Poêle large.",
  "Toute la gourmandise d'un cheeseburger américain repliée dans une galette de blé et dorée à la poêle jusqu'à "
  "bien croustillante sur les quatre côtés : la sauce burger (mayo-ketchup-moutarde-cornichons) apporte le peps "
  "acidulé qui manquerait sinon à une farce aussi riche.",
  [f"300 g|de bœuf haché|{HACHE}|3", f"1|oignon, émincé|{OIG}|2", f"4|tranches de cheddar|{CHEDDAR}|2",
   "4 c. à s.|de crème liquide|Crème fleurette (liquide)|1", f"1 noisette|de beurre|{BEURRE}|1",
   f"1 c. à c.|de paprika fumé|{PFUME}|1", f"1 c. à c.|de curry doux|{CUR}|1", f"1/2 c. à c.|de gingembre en poudre|{GING}|1?",
   f"1 c. à s.|de persil haché|{PERSIL}|1?", f"1 c. à c.|de cumin|{CUMIN}|1", "6 c. à s.|de mayonnaise|Mayonnaise industrielle|2",
   "4 c. à s.|de ketchup|Ketchup|1", f"1 c. à c.|de moutarde|{DIJON}|1", f"4|cornichons, hachés menu|{CORNICHON}|1",
   f"4|tortillas de blé|{TORTILLAS}|2", f"-|sel, poivre|{SEL}|1"],
  ["**Farce.** Beurre fondu à feu moyen, oignon ajouté et revenu jusqu'à fondant, puis le bœuf haché saisi avec "
   "sel, poivre, paprika fumé, curry, gingembre, persil et cumin, émietté à la cuillère en bois jusqu'à bien doré.",
   "**Crémer.** Crème liquide et 2 tranches de cheddar ajoutées hors du feu, mélangées jusqu'à une farce fondante "
   "et nappante.",
   "**Sauce.** Mayonnaise, ketchup, moutarde et cornichons hachés mélangés dans un bol — réservée moitié pour "
   "l'assemblage, moitié pour servir à côté.",
   "**Assembler.** Un peu de sauce étalée sur chaque tortilla, puis la farce, puis une tranche de cheddar ; les "
   "côtés rabattus puis la galette roulée serrée en burrito.",
   "**Dorer.** Poêle bien chaude sans matière grasse, burritos dorés 1-2 min sur chacune de leurs quatre faces "
   "(en les calant soudure dessous au départ) jusqu'à bien croustillants et le fromage fondu à cœur."],
  tips=["Rouler les burritos bien serrés, sans trop les garnir : une farce trop généreuse fait craquer la "
        "tortilla à la cuisson et le fromage coule dans la poêle."],
  keep="À manger chaud, le jour même.", age=5, kids="✓ dès 5 ans, en piment en moins (il n'y en a pas ici de toute façon).",
  cats=["enfants"], credit=C(V("ouidad.drss", "7703984258955627808")))

EN_PLUS_2026_12_07_LOT5 = {
    # Déjà dans ATLAS : vidéo rattachée à la fiche existante, pas de nouvelle fiche (même plat, même technique).
    "churros": [V("ouidad.drss", "7691370259391057185")],  # version mini-bouchées + Nutella, même pâte à choux frite
    "brik_oeuf": [V("soreceitas79", "7685420843513531681")],  # brick thon-œuf, même principe que le brick à l'œuf
    "bricks_poulet_curry_olives": [V("soreceitas79", "7685420843513531681")],  # brick poulet au curry, même famille
    "rouleaux_brick_reblochon_boeuf": [V("soreceitas79", "7685420843513531681")],  # brick pomme de terre-reblochon-lardons
}
