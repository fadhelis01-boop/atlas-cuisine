# -*- coding: utf-8 -*-
"""Favoris TikTok du 07/12/2026 (relevé depuis le 20/11) et profils déjà consultés revisités (@ammey.food,
@chesterfoodies, @doscolafries, @lacuisinedemarina) + 2 nouveaux profils (@aomydiary456, @armandhasanpapaj) + le
chicken pulao demandé explicitement par le propriétaire. NON TESTÉES EN CUISINE (Tome 7 §2)."""
from recipes_v2_base import *
from recipes_v6_tiktok_plats import C

TT = "https://www.tiktok.com/"
def V(author, vid):
    return (f"@{author}", f"{TT}@{author}/video/{vid}")

US = "Amérique du Nord › États-Unis"; FR_BASE = "France › Cuisine de base"; FR_FC = "France › Franche-Comté"
FR_JURA = "France › Jura"; FR_BOURGOGNE = "France › Bourgogne"; FR_NORD = "France › Hauts-de-France"
AS = "Asie du Sud"; PK = f"{AS} › Pakistan"; CI = "Afrique subsaharienne › Côte d'Ivoire"; CM = "Afrique subsaharienne › Cameroun"
MOUT_JAUNE = "Moutarde jaune américaine (douce)"; RAIFORT = "Raifort (crème ou râpé)"
CORNICHON = "Cornichon"; WORCESTER = "Sauce Worcestershire"; GORGONZOLA = "Gorgonzola"
VINJAUNE = "Vin jaune (Jura)"; MORILLE = "Cèpe / girolle / morille"; ENDIVE = "Endive"
RAVIOLES = "Ravioles fraîches (du Dauphiné ou autres)"; CAR = "Carotte"

# ---------------------------------------------------------------- Chicken pulao (demande explicite du propriétaire)
K("pulao_poulet", "Pulao de poulet (riz épicé pakistanais)", "Chicken pulao", PK, "P", 2, 6, 20, 30, "€",
  "Cocotte à fond épais.",
  "Le riz du quotidien des foyers pakistanais et nord-indiens : épices entières revenues au ghee, poulet doré, "
  "riz basmati cuit par absorption dans son propre bouillon parfumé — plus simple et plus rapide qu'un biryani, "
  "sans le montage en couches.",
  [f"1 kg|de poulet en morceaux, sans peau|{CUISSE}|3", f"500 g|de riz basmati|{RIZ}|3", f"3|oignons, émincés|{OIG}|2",
   f"4 c. à s.|de ghee (ou huile)|Ghee|2", "6|gousses de cardamome verte|Cardamome|1", "1|bâton de cannelle|Cannelle (bâton / poudre)|1",
   "4|clous de girofle|Clou de girofle|1", "2|feuilles de laurier|Laurier|1", "1 c. à c.|de cumin en graines|Cumin (graines / moulu)|1",
   f"1 morceau|de gingembre + 6 gousses d'ail, pilés|{GING}|2", "2|tomates, concassées|Tomate|2",
   "1 c. à c.|de piment en poudre (doux ou relevé, au choix)|Cayenne / piment en poudre|1?", "1 c. à c.|de curcuma|Curcuma (poudre)|1",
   "1 L|d'eau ou de bouillon de volaille|Bouillon d'os maison (bœuf/volaille)|2", f"-|sel|{SEL}|1",
   f"1 bouquet|de coriandre fraîche, ciselée|{CORI}|1", "2|citrons verts, en quartiers, pour servir|Citron vert|2"],
  ["**Épices.** Ghee chauffé à feu moyen ; cardamome, cannelle, girofle, laurier et cumin, 1 min jusqu'à parfumés.",
   "**Oignons.** Ajoutés, 10 min à feu moyen jusqu'à bien dorés (pas juste translucides : c'est eux qui donnent la "
   "couleur et le goût de fond).",
   "**Poulet.** Gingembre-ail pilé, 1 min, puis le poulet, doré 5 min sur toutes les faces.",
   "**Sauce.** Tomates, piment, curcuma et sel, 5 min à feu moyen jusqu'à ce que l'huile ressorte sur les bords.",
   "**Riz.** Riz rincé à l'eau claire jusqu'à ce qu'elle reste limpide, ajouté avec le bouillon chaud. Porté à "
   "ébullition, puis couvert, feu très doux, 18 min sans soulever le couvercle.",
   "**Reposer.** Feu éteint, 10 min sans ouvrir : la vapeur finit la cuisson du riz. Égrener à la fourchette, "
   "coriandre par-dessus, quartiers de citron vert à côté."],
  tips=["Le riz ne doit jamais être remué pendant la cuisson : ça casse les grains et ça rend le pulao collant.",
        "Pas de riz collé au fond ? Compte l'eau au double du volume de riz, pas plus : à vue de nez, c'est la cause "
        "la plus fréquente d'un pulao détrempé."],
  age=3, kids="✓ dès 3 ans, piment en moins.", cats=["enfants"], fetes=["Ramadan / Aïd", "Repas de famille"], profil=["epice"],
  credit=C(V("cookwithnabeela", "7508709558747958550")))

# ---------------------------------------------------------------- @doscolafries (sauces de fast-food maison, profil déjà consulté)
K("sauce_curry_mcdo", "Sauce classique curry McDonald's maison", "McDonald's curry sauce", US, "S", 1, 8, 10, 0, "€",
  "Bol, fouet.",
  "La sauce sucrée-épicée au curry doux servie avec les nuggets et les frites dans les McDonald's d'Europe : une "
  "base de compote de pomme plutôt que de la mayonnaise, ce qui la rend bien plus légère que les autres sauces du coin.",
  ["100 g|de compote de pommes sans morceaux|Compote sans sucre ajouté|2", f"40 g|d'eau|{EAU}|1",
   f"25 g|de sucre|{SUCRE}|1", "20 g|de vinaigre blanc|Vinaigre blanc|1", f"10 g|de concentré de tomate|{CONC}|1",
   "1 c. à c. rase|de curry doux|Curry (mélange)|1", "1/4 c. à c.|de curcuma|Curcuma (poudre)|1",
   "1/4 c. à c.|d'oignon en poudre|Poudre d'ail / d'oignon|1", "1 pincée|d'ail en poudre|Poudre d'ail / d'oignon|1",
   f"1 pincée|de sel|{SEL}|1", "5 g|de Maïzena|Fécule de maïs (maïzena)|1"],
  ["**Mélanger à froid.** Tous les ingrédients sauf la Maïzena fouettés ensemble dans une petite casserole.",
   "**Épaissir.** Maïzena délayée dans un peu d'eau froide, ajoutée, puis chauffée à feu doux 2-3 min en remuant "
   "jusqu'à ce que la sauce nappe une cuillère.",
   "**Goûter et ajuster.** Plus de curry pour plus de caractère, plus de sucre si trop acide.",
   "**Refroidir.** Servie froide ou tiède, avec des nuggets ou des frites."],
  tips=["Sans compote de pommes toute prête : une pomme cuite 5 min au micro-ondes puis mixée fait l'affaire."],
  keep="1 semaine au frigo.", age=2, kids="✓ dès 2 ans.", cats=["sauces"], profil=["sucre"],
  credit=C(V("doscolafries", "7703128211764301089")))
K("sauce_steakhouse_burger_king", "Sauce steakhouse façon Burger King (base mayo + base ketchup)", "Burger King steakhouse sauce", US, "S", 1, 10, 10, 0, "€",
  "2 bols, fouet.",
  "La sauce fumée et acidulée du Steakhouse King : deux bases préparées séparément puis mélangées, mayonnaise "
  "d'un côté, ketchup épicé de l'autre, pour un équilibre qu'une seule base ne donnerait pas.",
  [f"120 g|de mayonnaise (fiche Mayonnaise)|SUB:mayonnaise|3", f"30 g|de crème fraîche épaisse|{CF}|1",
   f"1 c. à c.|de moutarde jaune américaine|{MOUT_JAUNE}|1", "1/2 c. à c.|de vinaigre blanc|Vinaigre blanc|1",
   f"1/2 c. à c.|de sucre|{SUCRE}|1", "1/4 c. à c.|d'oignon en poudre|Poudre d'ail / d'oignon|1",
   "1 pincée|d'ail en poudre|Poudre d'ail / d'oignon|1", f"80 g|de ketchup (fiche Ketchup)|SUB:ketchup|2",
   "15 g|de cassonade|Sucre blanc / roux / cassonade / vergeoise|1", f"15 g|de vinaigre de cidre|{CIDRE}|1",
   f"1 c. à c.|de sauce Worcestershire|{WORCESTER}|1", f"1/2 c. à c.|de moutarde jaune américaine|{MOUT_JAUNE}|1",
   "1/2 c. à c.|de paprika fumé|Paprika fumé (pimentón)|1", "1/4 c. à c.|d'oignon en poudre|Poudre d'ail / d'oignon|1",
   "1/4 c. à c.|d'ail en poudre|Poudre d'ail / d'oignon|1", f"1 pincée|de sel|{SEL}|1"],
  ["**Base mayonnaise.** Mayonnaise, crème, moutarde, vinaigre, sucre, oignon et ail en poudre, fouettés ensemble.",
   "**Base ketchup.** Ketchup, cassonade, vinaigre de cidre, Worcestershire, moutarde, paprika fumé, oignon et ail "
   "en poudre, sel, fouettés ensemble à part.",
   "**Assembler.** Les deux bases mélangées ensemble à parts égales (ajuste selon le goût recherché, plus mayo ou "
   "plus ketchup).",
   "**Reposer.** Au moins 30 min au frigo : les deux bases se marient mieux au repos."],
  tips=["Le fumé vient entièrement du paprika fumé : pas besoin de fumée liquide (un additif, hors charte de ce "
        "coin) pour s'en approcher."],
  keep="1 semaine au frigo.", age=2, kids="✓ dès 2 ans.", cats=["sauces"], profil=["acide", "sucre"],
  credit=C(V("doscolafries", "7691391115244604704")))
K("sauce_ranch_burger_king", "Sauce ranch façon Burger King", "Burger King ranch sauce", US, "S", 1, 6, 5, 0, "€",
  "Bol, fouet.",
  "La sauce ranch crémeuse aux herbes séchées, pour tremper des onion rings ou des nuggets : mayonnaise, crème "
  "et lait en poudre réhydraté pour la texture, ciboulette et persil séchés pour le goût.",
  [f"150 g|de mayonnaise (fiche Mayonnaise)|SUB:mayonnaise|3", f"30 g|de crème fraîche épaisse entière|{CF}|1",
   "15 g|de lait en poudre réhydraté|Lait en poudre|1", f"1 c. à c.|de moutarde jaune américaine|{MOUT_JAUNE}|1",
   "1/2 c. à c.|de vinaigre blanc|Vinaigre blanc|1", f"1/2 c. à c.|de sucre|{SUCRE}|1",
   "1/2 c. à c.|d'oignon en poudre|Poudre d'ail / d'oignon|1", "1/4 c. à c.|d'ail en poudre|Poudre d'ail / d'oignon|1",
   "1/2 c. à c.|de ciboulette séchée, finement moulue|Ciboulette|1", "1/2 c. à c.|de persil séché, finement moulu|Persil plat / frisé|1",
   "1 pincée|d'aneth séché|Aneth|1", f"1 pincée|de sel|{SEL}|1",
   "1 pincée|de poivre blanc|Poivre noir / blanc / vert|1"],
  ["**Mélanger.** Tous les ingrédients fouettés ensemble jusqu'à une sauce lisse.",
   "**Reposer.** Au moins 30 min au frigo : les herbes séchées se réhydratent et parfument toute la sauce.",
   "**Goûter et ajuster.** Plus de ciboulette ou de persil frais ciselés à la sortie du frigo si tu en as sous la main.",
   "**Servir.** Pour tremper onion rings, nuggets ou crudités."],
  keep="1 semaine au frigo.", age=2, kids="✓ dès 2 ans.", cats=["sauces"], profil=["acide"],
  credit=C(V("doscolafries", "7678721420347657504")))
K("sauce_frites_mcdo", "Sauce pommes-frites McDonald's maison", "McDonald's fry sauce", US, "S", 1, 6, 5, 0, "€",
  "Bol, fouet.",
  "Une sauce blanche discrète et légèrement acidulée, pensée pour accompagner des frites sans les noyer : moins "
  "sucrée et moins relevée que le ketchup ou le curry du même coin.",
  [f"80 g|de mayonnaise (fiche Mayonnaise)|SUB:mayonnaise|2", f"30 g|de crème fraîche|{CF}|1", f"10 g|d'eau|{EAU}|1",
   "1 c. à c.|de vinaigre blanc|Vinaigre blanc|1", "1 c. à c. rase|de sucre|Sucre blanc / roux / cassonade / vergeoise|1",
   f"1/2 c. à c.|de moutarde jaune américaine|{MOUT_JAUNE}|1", "1/2 c. à c.|de lait écrémé en poudre|Lait en poudre|1",
   "1 pincée|d'oignon en poudre|Poudre d'ail / d'oignon|1", f"1 pincée|de sel|{SEL}|1"],
  ["**Mélanger.** Tous les ingrédients fouettés ensemble jusqu'à une sauce lisse et bien blanche.",
   "**Reposer.** Au moins 15 min au frigo : la sauce épaissit légèrement et les saveurs se mélangent.",
   "**Goûter et ajuster.** Plus de vinaigre pour plus d'acidité, un peu d'eau si trop épaisse.",
   "**Servir.** Froide, en nappage léger ou en trempette pour les frites."],
  keep="1 semaine au frigo.", age=2, kids="✓ dès 2 ans.", cats=["sauces"], profil=["acide"],
  credit=C(V("doscolafries", "7676528207423606038")))

# ---------------------------------------------------------------- @chesterfoodies (classiques français mijotés, profil déjà consulté)
K("carbonade_flamande_chester", "Carbonade flamande (Hauts-de-France)", "Carbonade flamande", FR_NORD, "P", 2, 6, 30, 150, "€€",
  "Cocotte.",
  "Le mijoté du Nord à la bière brune : bœuf fondant, oignons confits, pain d'épices pour lier et une pointe de "
  "moutarde, traditionnellement servi avec des frites maison.",
  [f"1 kg|de bœuf à mijoter (paleron, joue, gîte)|Paleron|3", f"3|oignons, émincés|{OIG}|2",
   f"2 c. à s.|de cassonade|{SUCRE}|1", "1 c. à s.|de farine (facultatif)|Farine de blé T55|1?",
   "6|tranches de pain d'épices|Pain d'épices|2", f"3 c. à s.|de moutarde|{DIJON}|1", "1,2 L|de bière brune|Bière (blonde, brune, blanche)|3",
   f"-|sel, poivre|{SEL}|1"],
  ["**Dorer.** Bœuf doré 8 min sur toutes les faces dans un peu de matière grasse, réservé.",
   "**Oignons.** Dans la même cocotte, oignons et cassonade, 10 min jusqu'à caramélisés.",
   "**Mijoter.** Bœuf remis, farine saupoudrée (facultatif), bière versée à hauteur, pain d'épices tartiné de "
   "moutarde posé sur le dessus (il se délite et lie la sauce). Couvert, 2 h 30 à feu très doux, jusqu'à ce que la "
   "viande s'effiloche à la fourchette.",
   "**Servir.** Avec des frites maison et une salade."],
  tips=["Le pain d'épices à la moutarde est le vrai secret de liaison de ce plat : pas besoin de farine si tu en "
        "mets assez."],
  age=4, kids="✓ dès 4 ans.", fetes=["Repas de famille"], profil=["acide"],
  var=[("Sans alcool", ["alcohol"], {"Bière (blonde, brune, blanche)": [("Bouillon d'os maison (bœuf/volaille)", 1.0)]},
        "Bière brune → **bouillon de bœuf additionné d'une cuillère de vinaigre balsamique et d'une pincée de cassonade en plus**. **À tester**.")],
  credit=C(V("chesterfoodies", "7715895320197991713")))
K("tourte_jurassienne_poulet_morilles", "Tourte jurassienne au poulet et aux morilles", "Tourte au vin jaune", FR_JURA, "P", 3, 6, 40, 0, "€€€",
  "Moule à tarte, four.",
  "La tourte de fête du Jura : poulet et morilles dans une sauce crémeuse au vin jaune et au fond de veau, entre "
  "deux pâtes feuilletées dorées.",
  [f"800 g|de blanc ou cuisse de poulet désossée, sans peau, en dés|{CUISSE}|3", f"150 g|de morilles séchées, réhydratées|{MORILLE}|2",
   "2|pâtes feuilletées|Pâte feuilletée (prête)|2", f"1|œuf, pour la dorure|{OEUF}|1", f"2 c. à s.|de crème fraîche épaisse|{CF}|1",
   f"10 cl|de vin jaune|{VINJAUNE}|2", "2|échalotes, ciselées|Échalote|1", "25 cl|de fond de veau dilué dans le jus des morilles|Fond de veau / de volaille (poudre)|2",
   f"5 cl|de vin jaune|{VINJAUNE}|1", f"-|sel, poivre, muscade|{SEL}|1"],
  ["**Garniture.** Poulet en dés saisi 5 min ; échalotes et morilles égouttées ajoutées, 5 min ; vin jaune, flambé "
   "ou réduit 2 min ; crème, sel, poivre, muscade, 5 min. Refroidi avant de garnir (sinon la pâte détrempe).",
   "**Monter.** Une pâte dans le moule, garniture, œuf battu au pinceau sur le bord, seconde pâte, bords soudés, "
   "dorure au jaune d'œuf, cheminée découpée.",
   "**Cuire.** 35 à 40 min à 200 °C jusqu'à bien dorée.",
   "**Sauce.** Échalotes revenues, fond de veau au jus de morilles et vin jaune, crème, réduit 5 min. Servie à part."],
  tips=["Laisse bien refroidir la garniture avant de monter la tourte : chaude, elle détrempe la pâte du dessous "
        "et la cuisson devient inégale."],
  age=4, kids="✓ dès 4 ans.", fetes=["Repas de fête", "Noël"], profil=["acide"],
  var=[("Sans alcool", ["alcohol"], {"Vin jaune (Jura)": [("Bouillon d'os maison (bœuf/volaille)", 1.0)]},
        "Vin jaune → **fond blanc et jus de citron**. **À tester**.")],
  credit=C(V("chesterfoodies", "7715871233673415975")))
K("pates_gorgonzola_endives", "Pâtes au gorgonzola et aux endives", "Pasta gorgonzola", "Europe du Sud › Italie", "P", 1, 4, 15, 0, "€€",
  "Casserole, poêle.",
  "Un mariage simple et généreux : gorgonzola crémeux, endives fondantes, une pointe de citron pour couper le "
  "gras, et des pâtes qui prennent tout le goût de la sauce.",
  [f"250 g|de pâtes|{PATES}|2", "2|échalotes, ciselées|Échalote|1", f"4|endives, émincées|{ENDIVE}|2",
   f"2 c. à s.|de crème fraîche|{CF}|1", f"200 g|de gorgonzola|{GORGONZOLA}|2", f"1 bouquet|de persil, ciselé|{PERSIL}|1",
   f"1|citron (jus)|{CIT}|2", f"-|poivre, beurre|{POIVRE}|1"],
  ["**Pâtes.** Cuites al dente dans l'eau bouillante salée ; une louche d'eau de cuisson réservée.",
   "**Endives.** Beurre fondu, échalotes 2 min, endives, 8 à 10 min à feu moyen jusqu'à fondantes.",
   "**Sauce.** Crème et gorgonzola en morceaux ajoutés, fondus à feu doux.",
   "**Finir.** Pâtes égouttées versées dans la sauce, eau de cuisson pour détendre si besoin, jus de citron, "
   "persil, poivre. Mélangé hors du feu."],
  age=4, kids="✓ dès 4 ans.", profil=["acide"],
  credit=C(V("chesterfoodies", "7714337566836804897")))
K("soupe_ravioles_legumes", "Soupe de ravioles du Dauphiné aux légumes", "Soupe de ravioles", "France › Dauphiné", "E", 1, 4, 20, 0, "€€",
  "Grande casserole.",
  "Une soupe d'hiver généreuse : légumes de saison, ravioles du Dauphiné qui cuisent en une minute, crème et "
  "citron pour la gourmandise finale.",
  [f"2|oignons, émincés|{OIG}|1", "2|échalotes, ciselées|Échalote|1", f"2|carottes, en dés|{CAR}|1",
   "1/2|chou vert frisé, émincé|Chou vert / frisé / kale|1", "2|poireaux, émincés|Poireau|1", "200 g|de champignons de Paris, émincés|Champignon de Paris|1",
   f"4 plaques|de ravioles du Dauphiné|{RAVIOLES}|3", f"2 c. à s.|de crème fraîche|{CF}|1", f"2|jaunes d'œufs|{OEUF}|1",
   "1,5 L|de bouillon de légumes|Bouillon cube légumes|2", f"1|citron|{CIT}|1", f"-|sel, poivre, beurre|{SEL}|1"],
  ["**Légumes.** Beurre fondu, oignons et échalotes 3 min, carottes, chou, poireaux et champignons ajoutés, 10 min "
   "à feu moyen.",
   "**Bouillon.** Versé, porté à ébullition, 15 min à couvert jusqu'à légumes tendres.",
   "**Ravioles.** Ajoutées hors du feu bouillonnant (feu moyen-doux), 1 min jusqu'à ce qu'elles remontent.",
   "**Finir.** Crème et jaunes d'œufs détendus avec un peu de bouillon chaud puis versés dans la soupe hors du "
   "feu (pour ne pas cuire les jaunes en grumeaux), jus de citron, sel, poivre."],
  tips=["Pas de ravioles du Dauphiné ? Des raviolis frais aux œufs du commerce fonctionnent aussi : leur cuisson "
        "est tout aussi courte."],
  age=3, kids="✓ dès 3 ans.", profil=["acide"],
  credit=C(V("chesterfoodies", "7711380355873344801")))
# ---------------------------------------------------------------- @lacuisinedemarina (cuisine camerounaise, profil déjà consulté)
K("riz_gras_camerounais", "Riz gras camerounais", "Riz gras", CM, "P", 1, 6, 15, 20, "€",
  "Grande cocotte.",
  "Le riz gras du quotidien au Cameroun : riz cuit directement dans une sauce tomate bien relevée, avec de la "
  "viande ou du poisson selon ce qu'on a, servi en plat unique.",
  [f"500 g|de riz long|{RIZ}|3", f"500 g|de poulet en morceaux (ou bœuf)|{CUISSE}|3", f"2|oignons|{OIG}|2",
   f"3|tomates fraîches, mixées|{TOM}|2", f"3 c. à s.|de concentré de tomate|{CONC}|1", f"3|gousses d'ail|{AIL}|1",
   f"1 morceau|de gingembre|{GING}|1", "1|cube de bouillon|Bouillon cube volaille|1?",
   "1 c. à c.|de piment en poudre (facultatif)|Cayenne / piment en poudre|1?", f"-|huile, sel|{HO}|1",
   f"1|citron vert, en quartiers, pour servir|{CITV}|1"],
  ["**Viande.** Poulet doré dans l'huile, 8 min, réservé.",
   "**Sauce.** Oignons, ail, gingembre revenus 3 min ; tomates mixées, concentré, piment, 10 min à feu moyen "
   "jusqu'à épaissie.",
   "**Riz.** Poulet remis, riz ajouté, eau à hauteur (environ 2 fois le volume de riz), sel, bouillon cube "
   "émietté. Couvert, 20 min à feu doux sans remuer, jusqu'à ce que le riz ait absorbé le liquide.",
   "**Servir.** Avec des quartiers de citron vert et, en option, des légumes sautés à côté."],
  age=2, kids="✓ dès 2 ans, sans le piment.", profil=["acide"],
  credit=C(V("lacuisinedemarina", "7709928375929851169")))
K("kondre_chevre", "Kondré de chèvre", "Kondré", CM, "P", 2, 6, 20, 105, "€€",
  "Cocotte.",
  "Un mijoté camerounais à base de viande de chèvre et de légumes-feuilles, parfumé aux épices maison : un plat "
  "de fête qui demande du temps mais peu de gestes.",
  [f"1 kg|d'épaule ou de gigot de chèvre, en morceaux|Chèvre / cabri|3", f"2|oignons|{OIG}|2",
   f"3|tomates|{TOM}|2", f"3|gousses d'ail|{AIL}|1", f"1 morceau|de gingembre|{GING}|1",
   "1 c. à c.|de piment en poudre|Cayenne / piment en poudre|1?", "500 g|d'épinards ou de légume-feuille local, ciselé|Épinard|2",
   f"-|huile, sel|{HO}|1", f"1|citron vert|{CITV}|1"],
  ["**Viande.** Chèvre dorée dans l'huile, 10 min, réservée.",
   "**Sauce.** Oignons, ail, gingembre revenus 5 min ; tomates mixées, 10 min.",
   "**Mijoter.** Viande remise, eau à hauteur, couvert, 1 h 30 à 2 h à feu doux jusqu'à viande très tendre "
   "(ajoute de l'eau si ça réduit trop).",
   "**Finir.** Légume-feuille ajouté les 10 dernières minutes, juste le temps de fondre. Citron vert à table."],
  age=5, kids="Viande de chèvre : goût plus prononcé, à essayer d'abord en petite quantité.", profil=["epice", "acide"],
  credit=C(V("lacuisinedemarina", "7712102339393359137")))

# ---------------------------------------------------------------- @ammey.food (fusion maison, profil déjà consulté)
K("naan_boeuf_effilohe_raclette", "Naan au bœuf effiloché et raclette", "Beef naan raclette", FR_BASE, "P", 1, 2, 10, 10, "€€",
  "Four ou poêle.",
  "Un naan garni façon sandwich chaud : bœuf effiloché déjà cuit (reste ou préparé à l'avance), fromage à "
  "raclette fondu, pour un repas réconfortant et rapide.",
  [f"2|naans|Naan|2", f"300 g|de bœuf effiloché, cuit (reste de pot-au-feu ou de braisé)|{HACHE}|2",
   "150 g|de fromage à raclette, en tranches|Reblochon / raclette / mont-d'or|2", f"1|oignon, émincé|{OIG}|1",
   f"1 c. à c.|de moutarde, pour tartiner le naan|{DIJON}|1", f"-|poivre|{POIVRE}|1"],
  ["**Oignon.** Émincé, revenu 5 min à feu moyen jusqu'à translucide.",
   "**Garnir.** Naan tartiné de moutarde, bœuf effiloché réparti, oignons par-dessus, fromage en tranches sur le "
   "tout.",
   "**Cuire.** Four à 200 °C, 8 à 10 min jusqu'à fromage fondu et doré par endroits (ou poêle couverte à feu "
   "doux, 5 min).",
   "**Servir.** Chaud, à la main ou à la fourchette."],
  tips=["Pas de reste de bœuf effiloché ? Un reste de rôti ou de braisé émietté à la main fonctionne tout aussi "
        "bien : le principal est qu'il soit déjà cuit et tendre."],
  age=3, kids="✓ dès 3 ans.", cats=["fusion"],
  credit=C(V("ammey.food", "7701757086782311713")))
K("naan_fromage_boeuf", "Naan au fromage et au bœuf", "Cheese beef naan", FR_BASE, "P", 1, 2, 10, 8, "€",
  "Poêle ou four.",
  "Un naan garni simple et généreux : bœuf émincé ou haché, fromage fondant, pour un repas de dépannage qui "
  "plaît à tout âge.",
  [f"2|naans|Naan|2", f"300 g|de bœuf (émincé ou haché)|{HACHE}|2", f"150 g|de fromage râpé (emmental ou raclette)|{GRUY}|2",
   f"1|oignon|{OIG}|1", f"1 c. à c.|de moutarde, pour tartiner le naan|{DIJON}|1", f"-|huile, sel, poivre|{HO}|1"],
  ["**Viande.** Oignon émincé revenu 3 min, bœuf ajouté, saisi 5 à 8 min, salé, poivré.",
   "**Garnir.** Naan tartiné de moutarde, garni de la viande et du fromage râpé.",
   "**Cuire.** Four à 200 °C 8 min, ou poêle couverte à feu doux 5 min, jusqu'à fromage fondu.",
   "**Servir.** Chaud, à la main ou à la fourchette."],
  tips=["Bœuf haché ou émincé très fin cuisent à la même vitesse : choisis selon ce que tu as, le résultat est "
        "proche."],
  age=3, kids="✓ dès 3 ans.", cats=["fusion"],
  credit=C(V("ammey.food", "7702502995681873185")))

# ---------------------------------------------------------------- @armandhasanpapaj (cuisine albanaise, nouveau profil)
K("trilece", "Trileçe (gâteau trois-laits albanais)", "Trileçe", "Europe du Sud › Albanie", "D", 2, 8, 35, 240, "€€",
  "Moule, fouet ou batteur.",
  "Le gâteau trois-laits des Balkans : une génoise légère imbibée d'un mélange crème-lait-lait concentré, nappée "
  "d'un caramel et d'une chantilly, à servir bien frais le lendemain pour qu'elle ait eu le temps de s'imbiber.",
  [f"3|œufs|{OEUF}|3", f"90 g|de sucre|{SUCRE}|2", f"130 g|de farine|{F55}|2",
   f"90 g|de sucre, pour le caramel|{SUCRE}|2", f"15 g|de beurre|{BEURRE}|1", f"65 ml|d'eau chaude|{EAU}|1",
   "65 ml|d'eau froide + 15 g de Maïzena, pour épaissir|Fécule de maïs (maïzena)|1",
   f"300 ml|de crème fleurette liquide|{CL}|2", f"240 ml|de lait entier|{LAIT}|2", "60 g|de lait concentré sucré|Lait concentré sucré / non sucré|2",
   f"200 ml|de crème liquide 30 % pour la chantilly|{CL}|2"],
  ["**Génoise.** Œufs et sucre battus 5 min jusqu'à triplés de volume et bien mousseux ; farine tamisée incorporée "
   "délicatement à la maryse. Cuite 20 à 25 min à 180 °C dans un moule beurré, jusqu'à dorée et qu'un couteau "
   "ressorte sec. Refroidie, puis piquée partout à la fourchette.",
   "**Caramel.** Sucre à sec chauffé jusqu'à ambré, beurre ajouté hors du feu en remuant, puis l'eau chaude "
   "versée prudemment (ça bouillonne). Eau froide et Maïzena délayées, ajoutées, chauffé 1 min jusqu'à épaissi.",
   "**Lait.** Crème fleurette, lait entier et lait concentré mélangés avec le caramel refroidi.",
   "**Imbiber.** Mélange versé lentement sur toute la génoise piquée, en plusieurs fois pour qu'il pénètre "
   "partout. Au frigo au moins 4 h, idéalement toute une nuit.",
   "**Chantilly.** Crème bien froide montée ferme, étalée sur le gâteau imbibé juste avant de servir."],
  tips=["Le gâteau est meilleur le lendemain : le repos au frigo est ce qui lui donne sa texture fondante "
        "caractéristique, pas un détail à sauter."],
  keep="2 jours au frigo.", age=3, kids="✓ dès 3 ans.", profil=["sucre"],
  credit=C(V("armandhasanpapaj", "7715116091575405863")))
K("byrek_courge_feta", "Byrek à la courge et à la feta (Albanie)", "Byrek me kungull", "Europe du Sud › Albanie", "P", 3, 6, 50, 30, "€€",
  "Rouleau à pâtisserie, grand plat à four.",
  "La tourte feuilletée du quotidien albanais, roulée à la main plutôt qu'avec des feuilles toutes prêtes : une "
  "farce de courge et de feta entre des couches de pâte très fine, croustillante une fois cuite.",
  [f"800 g|de farine|{F55}|3", f"10 g|de sel|{SEL}|1", f"450 ml|d'eau tiède|{EAU}|2",
   "600 g|de courge (potimarron ou butternut), cuite et écrasée|Potimarron|3",
   "200 g|de feta, émiettée|Feta|2", f"-|sel, poivre|{SEL}|1", f"10 cl|de crème fleurette, pour la farce et le badigeon|{CL}|1",
   f"-|huile, pour les couches|{HO}|1"],
  ["**Pâte.** Farine, sel et eau tiède pétris 10 min jusqu'à une pâte souple et lisse. Repos 30 min sous un "
   "torchon.",
   "**Farce.** Courge écrasée, feta émiettée, sel, poivre et un peu de crème mélangés.",
   "**Étaler.** Pâte divisée en plusieurs pâtons, chacun étalé le plus finement possible (translucide si "
   "possible), huilé légèrement.",
   "**Monter.** Couches de pâte huilées alternées avec la farce, dans un plat à four huilé, jusqu'à épuisement ; "
   "dernière couche de pâte badigeonnée de crème.",
   "**Cuire.** 40 à 45 min à 180 °C jusqu'à bien doré et croustillant. Tiède ou froid."],
  tips=["Plus la pâte est étalée fine, plus le byrek feuillette à la cuisson : prends ton temps sur cette étape, "
        "c'est elle qui fait la texture."],
  age=3, kids="✓ dès 3 ans.",
  credit=C(V("armandhasanpapaj", "7715486553065196833")))
K("canistrelli", "Canistrelli corses", "Canistrelli", "France › Corse", "G", 1, 10, 20, 0, "€",
  "Plaque, four.",
  "Les biscuits secs du quotidien corse, parfumés au vin blanc et à l'anis : rapides, sans œuf, parfaits à "
  "tremper dans un café ou un vin doux.",
  [f"500 g|de farine|{F55}|3", f"150 g|de sucre|{SUCRE}|2", f"15 cl|d'huile d'olive|{HO}|2", "15 cl|de vin blanc|Vin blanc|2",
   "1 sachet|de levure chimique|Levure chimique|1", "1 c. à c.|de graines d'anis (facultatif)|Carvi / fenouil / anis vert (graines)|1?", f"1 pincée|de sel|{SEL}|1"],
  ["**Pâte.** Tous les ingrédients mélangés jusqu'à une pâte souple qui ne colle plus aux mains (un peu de "
   "farine en plus si besoin).",
   "**Façonner.** Étalée sur 1,5 cm d'épaisseur, découpée en losanges ou en carrés.",
   "**Cuire.** 18 à 20 min à 180 °C jusqu'à dorés.",
   "**Refroidir.** Sur une grille : ils durcissent en refroidissant, ne pas les juger encore mous à la sortie du four."],
  tips=["Sans alcool : remplace le vin blanc par du jus de raisin blanc additionné d'un trait de vinaigre de "
        "cidre."],
  keep="2 semaines dans une boîte hermétique.", age=2, kids="✓ dès 2 ans.",
  var=[("Sans alcool", ["alcohol"], {"Vin blanc": [("Jus de raisin / pomme (pur jus)", 1.0)]}, "Vin blanc → **jus de raisin + 1 c. à c. de vinaigre de cidre**. **À tester**.")],
  credit=C(V("lardoise_porto_vecchio", "7712491930650692903")))

EN_PLUS_2026_12_07 = {
    # Déjà dans ATLAS : vidéo rattachée à la fiche existante, pas de nouvelle fiche.
    "sauce_tartare": [V("doscolafries", "7697668755345739041"), V("doscolafries", "7674587766176664865")],  # Long Fish Quick, Filet-o-Fish : variantes de tartare
    "mayonnaise": [V("ammey.food", "7421948706389380384")],  # Raising Cane's sauce : base mayo + ail, déjà couvert par mayo + herbes
    "poulet_yassa": [V("ammey.food", "7439036993134202144")],
    "tajine_poulet_olives": [V("ammey.food", "7452398735688011030"), V("ammey.food", "7477247753098218774")],
    "poule_au_pot": [V("chesterfoodies", "7714727276365073703")],  # porc dans la farce : poule au pot déjà sans porc dans ATLAS
    "chili_con_carne": [V("chesterfoodies", "7713159022454607143")],  # même titre que la fiche déjà existante
}
