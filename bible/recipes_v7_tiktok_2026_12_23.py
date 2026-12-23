# -*- coding: utf-8 -*-
"""Les 8 fiches de favoris TikTok mises de côté le 07-08/12/2026 faute de marge budget (voir
bible/FAVORIS_TIKTOK_2026-12-07.md, lot 2), réintégrées le 23/12/2026 après un allègement structurel de l'index
(drinksAlcohol/drinksNoAlcohol déplacés dans le détail, 10 Ko de marge dégagés). NON TESTÉES EN CUISINE (Tome 7 §2)."""
from recipes_v2_base import *
from recipes_v6_tiktok_plats import C

TT = "https://www.tiktok.com/"
def V(author, vid):
    return (f"@{author}", f"{TT}@{author}/video/{vid}")

CI = "Afrique subsaharienne › Côte d'Ivoire"; FR_BASE = "France › Cuisine de base"; FR_CORSE = "France › Corse"
US = "Amérique du Nord › États-Unis"
CHEVRE_CABRI = "Chèvre / cabri"; PATATE_D = "Patate douce"; BOUDOIR = "Boudoirs / biscuits cuillère"
CHOC_NOIR = "Chocolat noir"; AMANDE_P = "Farine d'amande / poudre d'amande"; VANILLE = "Vanille (gousse)"
CANNELLE = "Cannelle (bâton / poudre)"; MAIZENA = "Fécule de maïs (maïzena)"
LAIT_CONC = "Lait concentré sucré / non sucré"

# ---------------------------------------------------------------- @les.delice.d.ines (Côte d'Ivoire)
K("degue_couscous_mil", "Dêgê (dégué) au couscous de mil", "Dêgê", CI, "G", 1, 4, 15, 20, "€",
  "Couscoussier (ou étuveuse), saladier.",
  "Le goûter crémeux du quotidien ivoirien : couscous de mil cuit à la vapeur puis mélangé à un lait caillé ou un "
  "yaourt sucré et parfumé à la vanille, servi bien frais.",
  [f"300 g|de couscous de mil (semoule de mil précuite)|Millet / sorgho|3", "400 ml|d'eau, pour la vapeur|-|1",
   f"500 g|de yaourt nature (ou lait caillé)|Yaourt nature|3", f"200 ml|de lait concentré non sucré|{LAIT_CONC}|2",
   f"80 g|de sucre (à ajuster)|{SUCRE}|1", f"1|gousse de vanille (ou extrait)|{VANILLE}|1",
   "-|raisins secs (facultatif)|Raisins secs|1?"],
  ["**Vapeur.** Couscous de mil égrainé à la main avec un peu d'eau pour qu'il ne forme pas de grumeaux, puis cuit "
   "10 min à la vapeur (couscoussier ou passoire sur une casserole d'eau frémissante) jusqu'à grains gonflés et tendres.",
   "**Refroidir.** Étalé sur un plat pour qu'il refroidisse sans se compacter, égrené à nouveau à la fourchette.",
   "**Mélange crémeux.** Yaourt, lait concentré, sucre et graines de vanille fouettés ensemble jusqu'à lisse.",
   "**Assembler.** Couscous refroidi incorporé délicatement au mélange crémeux, raisins secs ajoutés si utilisés. "
   "Servi frais, dans des bols individuels."],
  tips=["Le couscous doit être complètement refroidi avant d'ajouter le yaourt, sinon il tranche la crème."],
  keep="2 jours au frigo.", age=1, kids="✓ dès 1 an.", profil=["sucre"],
  credit=C(V("les.delice.d.ines", "7713161008872721697")))

# ---------------------------------------------------------------- @chesterfoodies (Noël, profil déjà consulté)
K("lait_de_poule_maison", "Lait de poule maison (eggnog)", "Eggnog", FR_BASE, "B", 2, 6, 15, 10, "€€",
  "Casserole, fouet, thermomètre de cuisine conseillé.",
  "La boisson crémeuse et réconfortante des fêtes de fin d'année : jaunes d'œufs et lait cuits en douceur comme "
  "une crème anglaise (pour une boisson sans risque, pas la version crue traditionnelle), parfumée à la vanille et "
  "à la cannelle.",
  [f"50 cl|de lait entier|{LAIT}|3", f"25 cl|de crème liquide|{CL}|2", f"125 g|de sucre|{SUCRE}|2",
   f"6|jaunes d'œufs|{OEUF}|3", f"1|gousse de vanille, fendue et grattée|{VANILLE}|1",
   f"1|bâton de cannelle|{CANNELLE}|1", "-|muscade fraîchement râpée, pour servir|Noix de muscade|1?"],
  ["**Infuser.** Lait, crème, la moitié du sucre, la gousse et les graines de vanille et le bâton de cannelle "
   "chauffés jusqu'au premier frémissement, puis hors du feu, infusés 10 min à couvert.",
   "**Blanchir.** Jaunes d'œufs et le reste du sucre fouettés jusqu'à pâles et un peu épais.",
   "**Cuire à la nappe.** Lait chaud (cannelle et gousse retirées) versé peu à peu sur les jaunes en fouettant, "
   "puis reversé dans la casserole. Chauffé à feu doux 8 à 10 min en remuant sans cesse jusqu'à ce que la crème "
   "nappe une cuillère (82-84 °C au thermomètre) : jamais à ébullition, sinon les jaunes grainent.",
   "**Refroidir.** Crème filtrée au chinois, refroidie puis réfrigérée au moins 2 h.",
   "**Servir.** Bien frais ou légèrement réchauffé, muscade fraîchement râpée sur le dessus."],
  tips=["Pour les adultes : un trait de rhum ambré ou de bourbon dans chaque verre au moment de servir, jamais "
        "pendant la cuisson."],
  keep="2 jours au frigo.", age=3, kids="✓ dès 3 ans, sans l'ajout d'alcool pour adultes.", fetes=["Noël", "Nouvel An"], profil=["sucre"],
  credit=C(V("chesterfoodies", "7715085546099428647")))

# ---------------------------------------------------------------- @lardoise_porto_vecchio (Corse, profil déjà consulté)
K("cabri_roti_corse", "Cabri rôti à la corse", "Cabri rôti", FR_CORSE, "P", 2, 6, 25, 100, "€€€",
  "Grand plat à four, four.",
  "Le plat de fête traditionnel corse, souvent servi à Pâques ou à Noël : cabri (jeune chevreau) mariné à l'ail et "
  "aux herbes, rôti lentement avec des pommes de terre qui confisent dans son jus.",
  [f"1,5 kg|d'épaule ou de gigot de cabri, en morceaux|{CHEVRE_CABRI}|3", f"6|gousses d'ail, en chemise|{AIL}|2",
   f"4|brins de thym|{THYM}|1", f"2|feuilles de laurier|{LAURIER}|1", f"1|brin de romarin|{THYM}|1",
   f"10 cl|de vin blanc|Vin blanc|2", f"6 c. à s.|d'huile d'olive|{HO}|2",
   "1 kg|de pommes de terre, en gros quartiers|Pomme de terre|3", f"-|sel, poivre|{SEL}|1"],
  ["**Mariner.** Cabri frotté d'ail écrasé, de thym, de romarin, de sel et de poivre, arrosé d'huile d'olive et de "
   "vin blanc. Mariné au frigo au moins 2 h (une nuit, c'est encore mieux).",
   "**Installer.** Cabri disposé dans le plat avec sa marinade, ail en chemise et laurier autour, pommes de terre "
   "ajoutées en dernier pour qu'elles s'imprègnent du jus.",
   "**Rôtir.** Four préchauffé à 180 °C, 1 h 30 à 1 h 45, arrosé du jus toutes les 20-30 min, jusqu'à ce que la "
   "viande se détache de l'os et que les pommes de terre soient bien dorées.",
   "**Reposer.** 10 min hors du four avant de servir, couvert d'une feuille d'aluminium."],
  tips=["La viande de cabri est plus maigre que l'agneau : arroser souvent pendant la cuisson est ce qui évite "
        "qu'elle ne sèche."],
  age=4, kids="✓ dès 4 ans.", fetes=["Repas de fête", "Noël"], profil=["acide"],
  var=[("Sans alcool", ["alcohol"], {"Vin blanc": [("Bouillon d'os maison (bœuf/volaille)", 0.7), ("Jus de citron (bouteille)", 0.3)]},
        "Vin blanc → **bouillon de volaille et un filet de jus de citron**. **À tester**.")],
  credit=C(V("lardoise_porto_vecchio", "7713592354761870631")))

# ---------------------------------------------------------------- @armandhasanpapaj (fusion maison, profil déjà consulté)
K("patate_douce_guacamole_oeuf", "Patate douce rôtie, guacamole et œuf au plat", "Sweet potato guacamole egg", FR_BASE, "P", 1, 4, 15, 35, "€€",
  "Four, poêle.",
  "Un plat végétarien simple et complet : patate douce rôtie au four jusqu'à fondante, guacamole frais, et un œuf "
  "au plat au jaune coulant qui fait office de sauce.",
  [f"1|grosse patate douce|{PATATE_D}|3", f"4|œufs|{OEUF}|3", "2|avocats mûrs|Avocat|3",
   f"1/2|oignon, haché fin|{OIG}|1", f"1/2|tomate, en dés|{TOM}|1", f"1/2|citron (jus)|{CIT}|1",
   f"1 filet|d'huile d'olive|{HO}|1", f"-|coriandre fraîche, ciselée|{CORI}|1", f"-|sel, poivre|{SEL}|1"],
  ["**Patate douce.** Cuite entière sur un lit de gros sel, 35 min à 180 °C, jusqu'à tendre sous la lame d'un "
   "couteau.",
   "**Guacamole.** Avocats écrasés à la fourchette avec l'oignon, la tomate, le jus de citron, l'huile d'olive, "
   "le sel, le poivre et la coriandre.",
   "**Finir la patate douce.** Épluchée, coupée en tronçons épais, dorée 3-4 min par face à la poêle avec un peu "
   "d'huile.",
   "**Œufs.** Cuits au plat dans la même poêle, jaune bien coulant.",
   "**Dresser.** Patate douce dorée, guacamole à côté, œuf au plat par-dessus."],
  tips=["Le guacamole noircit vite : prépare-le juste avant de servir, ou garde le noyau d'un avocat dedans et "
        "filme au contact si tu dois attendre un peu."],
  age=3, kids="✓ dès 3 ans (jaune d'œuf bien cuit pour les plus petits).", cats=["fusion"], profil=["acide"],
  credit=C(V("armandhasanpapaj", "7713998114775993633")))

# ---------------------------------------------------------------- @on_est_gourmands (Noël, nouveau profil)
K("charlotte_mousse_chocolat_sans_oeuf", "Charlotte à la mousse au chocolat (sans œuf, sans cuisson)", "Chocolate mousse charlotte", FR_BASE, "D", 2, 8, 30, 360, "€€",
  "Cercle à pâtisserie ou moule à charlotte, fouet ou batteur.",
  "Un dessert de fête qui ne demande aucune cuisson : boudoirs en chemise, mousse au chocolat noir montée à la "
  "crème fouettée, à préparer la veille pour qu'elle prenne bien.",
  [f"300 g|de boudoirs (biscuits à la cuillère)|{BOUDOIR}|3", f"20 cl|de lait, pour imbiber|{LAIT}|1",
   f"175 g|de lait et de crème liquide, à parts égales|{CL}|2", f"270 g|de chocolat noir, haché|{CHOC_NOIR}|3",
   f"312 g|de crème liquide entière, bien froide|{CL}|3"],
  ["**Montage du cercle.** Boudoirs rapidement trempés dans le lait (juste assez pour les humidifier, pas les "
   "détremper), disposés en chemise tout autour du cercle (côté bombé vers l'extérieur) et au fond.",
   "**Ganache.** Mélange lait-crème porté à ébullition, versé sur le chocolat haché. Laissé reposer 1 min puis "
   "mélangé jusqu'à une ganache lisse et brillante. Tiédie à température ambiante.",
   "**Chantilly.** Crème bien froide montée en chantilly souple (pas trop ferme).",
   "**Mousse.** Chantilly incorporée délicatement à la ganache tiédie, en plusieurs fois, à la maryse, jusqu'à une "
   "mousse légère.",
   "**Finir.** Mousse versée dans le cercle chemisé, surface lissée. Réfrigérée au moins 6 h, idéalement toute une "
   "nuit. Cercle retiré délicatement juste avant de servir."],
  tips=["Si la mousse ne prend pas assez après 6 h, c'est souvent que la ganache était encore trop chaude en "
        "incorporant la chantilly : laisse-la vraiment revenir à température ambiante la prochaine fois."],
  keep="2 jours au frigo.", age=3, kids="✓ dès 3 ans.", fetes=["Noël"], profil=["sucre"],
  credit=C(V("on_est_gourmands", "7711028768122342689")))

# ---------------------------------------------------------------- @cuisine.du.monde983 (Noël, profil déjà consulté)
K("buche_flan_feuilletee", "Bûche de Noël au flan (pâte feuilletée maison)", "Flan log cake", FR_BASE, "D", 3, 8, 50, 240, "€€",
  "Moule à bûche, rouleau à pâtisserie, four.",
  "Une bûche de Noël différente des classiques roulées : une pâte feuilletée rapide façonnée en bûche, remplie "
  "d'une généreuse crème à flan vanillée et cuite au four.",
  [f"200 g|de farine T45|Farine de blé T45|3", f"240 g|de beurre froid, en morceaux|{BEURRE}|3",
   f"20 g|de sucre|{SUCRE}|1", f"3 g|de sel|{SEL}|1", "90 ml|d'eau minérale, froide|-|1",
   f"2|jaunes d'œufs|{OEUF}|2", f"1|œuf entier|{OEUF}|1", f"100 g|de sucre, pour la crème|{SUCRE}|2",
   f"45 g|de fécule de maïs|{MAIZENA}|2", f"46 cl|de lait entier|{LAIT}|3", f"1|gousse de vanille|{VANILLE}|1",
   f"15 cl|de crème fraîche (ou crème liquide)|{CF}|2"],
  ["**Pâte feuilletée rapide.** Farine, beurre froid, sucre et sel sablés du bout des doigts (ou au batteur) en "
   "gardant bien des morceaux de beurre visibles — c'est ce qui fait feuilleter la pâte. Eau ajoutée, pétrie juste "
   "jusqu'à agglomération. Réservée 1 h au froid.",
   "**Tourage.** Pâte étalée en rectangle sur un plan fariné, rabattue en trois comme une enveloppe (bas vers le "
   "milieu, haut par-dessus), tournée d'un quart de tour. Opération répétée 4 fois au total.",
   "**Crème à flan.** Lait et la moitié du sucre portés à ébullition avec la gousse de vanille fendue et grattée, "
   "infusés 30 min hors du feu. Jaunes, œuf entier, reste du sucre et fécule blanchis dans un cul-de-poule, "
   "détendus avec une louche de lait chaud, puis reversés dans la casserole. Fouetté sans cesse jusqu'à ébullition, "
   "bouilli 2 min. Crème fraîche incorporée hors du feu une fois la crème tiédie.",
   "**Monter.** Pâte feuilletée étalée à 3 mm, détaillée aux dimensions du moule à bûche, foncée dans le moule, "
   "remplie de la crème à flan.",
   "**Cuire.** Four à 180 °C, 30 min, puis 5 min à 230 °C pour bien colorer le dessus.",
   "**Reposer.** Au moins 3 h à température ambiante avant de démouler et de trancher : la crème finit de "
   "se raffermir en refroidissant."],
  tips=["Garde bien des morceaux de beurre visibles en sablant la pâte : c'est le seul vrai secret d'un bon "
        "feuilletage rapide, pas besoin d'un tourage classique en plusieurs jours."],
  keep="2 jours au frigo.", age=3, kids="✓ dès 3 ans.", fetes=["Noël"], profil=["sucre"],
  credit=C(V("cuisine.du.monde983", "7711766907053018401")))

# ---------------------------------------------------------------- @cheffe.madelaine (Noël, nouveau profil)
K("gateau_chocolat_sans_farine_beurre", "Gâteau au chocolat sans farine, sans beurre et sans sucre raffiné", "Flourless chocolate cake", FR_BASE, "D", 2, 8, 20, 35, "€€",
  "Moule à manqué, bain-marie ou micro-ondes, batteur.",
  "Un gâteau au chocolat dense et fondant qui se passe de farine et de beurre : le gras et le liant viennent "
  "entièrement du chocolat et de la poudre d'amande, le miel remplace le sucre raffiné.",
  [f"200 g|de chocolat noir, haché|{CHOC_NOIR}|3", f"4|œufs, blancs et jaunes séparés|{OEUF}|3",
   f"100 g|de miel liquide|{MIEL}|2", f"100 g|de poudre d'amande|{AMANDE_P}|2", f"1 pincée|de sel|{SEL}|1"],
  ["**Fondre.** Chocolat fondu doucement au bain-marie ou par courtes sessions de 30 s au micro-ondes, 3 à 4 min "
   "au total, lissé, tiédi.",
   "**Jaunes.** Jaunes d'œufs et miel fouettés jusqu'à pâles et mousseux, chocolat fondu tiède incorporé, puis "
   "poudre d'amande.",
   "**Blancs en neige.** Blancs montés en neige ferme avec la pincée de sel, incorporés délicatement à la "
   "préparation au chocolat, en 3 fois, à la maryse, pour garder un maximum d'air.",
   "**Cuire.** Versé dans un moule à manqué chemisé de papier cuisson (pas de matière grasse supplémentaire), 30 "
   "à 35 min à 160 °C : le centre doit rester un peu tremblant, il se raffermit en refroidissant.",
   "**Refroidir.** Démoulé une fois complètement froid : chaud, il est trop fragile et friable."],
  tips=["Pas de poudre d'amande ? Des amandes entières mixées finement (avec une cuillère du miel pour éviter "
        "qu'elles ne tournent en pâte) donnent un résultat très proche."],
  keep="3 jours au frigo, dans une boîte fermée.", age=3, kids="✓ dès 3 ans.", fetes=["Noël"], profil=["sucre"],
  credit=C(V("cheffe.madelaine", "7712099959323053345")))

# ---------------------------------------------------------------- @cooking_art7 (nouveau profil)
K("blackout_cake_sans_cuisson", "Blackout cake sans cuisson (façon Brooklyn)", "No-bake Brooklyn blackout cake", US, "D", 2, 8, 30, 240, "€€",
  "Moule à charnière ou cercle, casserole, fouet.",
  "La version sans cuisson du célèbre gâteau new-yorkais : des couches de biscuits au cacao imbibés de lait, une "
  "crème pâtissière au chocolat bien riche, le tout recouvert d'un manteau de miettes de biscuit.",
  ["300 g|de biscuits secs au cacao (type petit-beurre cacaoté)|Biscuits au cacao (type petit-beurre cacaoté)|3", f"30 cl|de lait, pour imbiber|{LAIT}|1",
   f"60 cl|de lait entier, pour la crème|{LAIT}|3", f"200 g|de chocolat noir, haché|{CHOC_NOIR}|3",
   f"3|jaunes d'œufs|{OEUF}|2", f"100 g|de sucre|{SUCRE}|2", f"40 g|de fécule de maïs|{MAIZENA}|2",
   f"30 g|de beurre, en morceaux|{BEURRE}|1", f"20 cl|de crème liquide entière, bien froide|{CL}|2"],
  ["**Réserver des biscuits.** Une dizaine de biscuits mis de côté entiers, émiettés grossièrement au robot ou au "
   "rouleau pour le manteau final.",
   "**Crème pâtissière au chocolat.** Lait porté à ébullition. Jaunes, sucre et fécule blanchis, détendus avec un "
   "peu de lait chaud, reversés dans la casserole. Fouetté sans cesse jusqu'à épaissi et bouillonnant, 2 min. "
   "Chocolat haché et beurre incorporés hors du feu jusqu'à lisse. Film au contact, refroidi à température "
   "ambiante.",
   "**Monter.** Crème pâtissière refroidie détendue à la maryse, chantilly montée séparément puis incorporée "
   "délicatement pour l'alléger.",
   "**Montage en couches.** Au fond du moule, une couche de biscuits rapidement trempés dans le lait, puis une "
   "couche de crème ; alterné jusqu'à épuisement, en terminant par la crème.",
   "**Finir.** Au moins 4 h au frigo, idéalement toute une nuit, puis démoulé et recouvert sur le dessus et les "
   "côtés des miettes de biscuit réservées."],
  tips=["Pas de biscuits au cacao sous la main ? Des petits-beurre classiques trempés dans un peu de cacao en "
        "poudre délayé dans le lait d'imbibage donnent un résultat proche."],
  keep="3 jours au frigo.", age=3, kids="✓ dès 3 ans.", profil=["sucre"],
  credit=C(V("cooking_art7", "7714291668605832450")))
