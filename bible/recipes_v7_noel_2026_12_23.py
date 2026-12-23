# -*- coding: utf-8 -*-
"""Enrichissement de la rubrique Noël (23/12/2026, demande du propriétaire) : classiques français encore absents
malgré les 81 fiches déjà taguées « Noël » (chapon, treize desserts provençaux, huîtres, vin chaud sans alcool).
Rédigées par un chef professionnel sur la base de la technique classique française. NON TESTÉES (Tome 7 §2)."""
from recipes_v2_base import *

FR_PROVENCE = "France › Provence-Alpes-Côte d'Azur"; FR_BASE = "France › Cuisine de base"
CHATAIGNE = "Châtaigne (fraîche, crème, purée)"; AMANDE = "Amande (entière, effilée, poudre)"
BLANC_OEUF = "Blanc d'œuf"; GLACE = "Sucre glace"; FLEUR_ORANGER = "Eau de fleur d'oranger / de rose"
JUS_RAISIN = "Jus de pomme / raisin / orange (pur jus)"; BADIANE = "Anis étoilé (badiane)"
CANNELLE = "Cannelle (bâton / poudre)"

K("chapon_farci_marrons", "Chapon de Noël farci aux marrons", "Stuffed capon with chestnuts", FR_BASE, "P", 3, 8, 40, 180, "€€€€",
  "Grand plat à rôtir, thermomètre à viande, ficelle de cuisine.",
  "Le plat central du réveillon dans de nombreuses familles françaises : une volaille plus grasse et plus "
  "savoureuse que la dinde, farcie aux marrons, rôtie lentement et arrosée pour une peau dorée et croustillante.",
  [f"1|chapon de 3,5 à 4 kg, avec son foie et son cou|Chapon|3", f"500 g|de châtaignes cuites, émiettées grossièrement|{CHATAIGNE}|3",
   f"2|échalotes, ciselées|Échalote|2", "100 g|de pain de mie ou de pain rassis, émietté|Pain de mie|2",
   f"10 cl|de lait, pour détremper le pain|{LAIT}|1", f"1|œuf|{OEUF}|1", f"1 bouquet|de persil, ciselé|{PERSIL}|1",
   f"80 g|de beurre mou, pour la farce et pour arroser|{BEURRE}|2", f"20 cl|de bouillon de volaille|Bouillon cube volaille|2",
   f"2 c. à s.|de vinaigre de vin, pour déglacer le jus|Vinaigre de vin rouge / blanc|1", f"-|sel, poivre|{SEL}|1"],
  ["**Farce.** Foie du chapon haché finement, échalotes revenues 3 min au beurre, pain détrempé dans le lait puis "
   "essoré, châtaignes émiettées, œuf, persil, sel, poivre : tout mélangé à la main jusqu'à homogène.",
   "**Farcir et brider.** Chapon salé et poivré à l'intérieur, farce introduite dans la cavité (pas trop tassée : "
   "elle gonfle à la cuisson), cou refermé par une petite incision de peau ou une pique en bois, chapon bridé à la "
   "ficelle pour garder sa forme.",
   "**Badigeonner.** Peau frottée généreusement de beurre mou salé, posé poitrine vers le haut dans le plat avec "
   "le bouillon au fond.",
   "**Rôtir.** Four préchauffé à 180 °C, 2 h 30 à 3 h selon le poids (environ 40 min par kg), arrosé du jus toutes "
   "les 25-30 min ; couvert d'une feuille d'aluminium si la peau dore trop vite. Cuit quand le thermomètre plongé "
   "dans la cuisse indique 74 °C et que le jus qui s'en écoule est clair.",
   "**Reposer.** Au moins 20 min hors du four, couvert de la feuille d'aluminium, avant de découper : la viande "
   "se détend et reste juteuse.",
   "**Jus.** Plat de cuisson déglacé à feu moyen avec le vinaigre de vin, 2 min en grattant les sucs, filtré et "
   "servi à part : l'acidité réveille le gras du chapon et de la farce."],
  tips=["Le chapon se dessèche beaucoup moins vite que la dinde grâce à sa graisse : s'il dore trop vite, couvre-le "
        "plutôt que de baisser le four, pour garder une cuisson régulière.",
        "Pas de chapon chez le volailler ? Une poularde ou une dinde entière de taille équivalente suit la même "
        "méthode, avec un temps de cuisson ajusté à son poids."],
  age=4, kids="✓ dès 4 ans.", fetes=["Noël", "Repas de fête"], profil=["acide"])

K("pompe_huile_provencale", "Pompe à l'huile provençale", "Pompe à l'huile", FR_PROVENCE, "D", 2, 8, 20, 90, "€€",
  "Robot ou pétrissage à la main, plaque de four.",
  "La brioche plate à l'huile d'olive et à la fleur d'oranger, premier des treize desserts de Noël provençaux : on "
  "la rompt à la main plutôt qu'on la coupe, en souvenir du pain rompu.",
  [f"500 g|de farine T55|{F55}|3", "10 g|de levure boulangère sèche (ou 30 g fraîche)|Levure boulangère sèche|2",
   f"80 g|de sucre|{SUCRE}|1", f"10 cl|d'huile d'olive|{HO}|2", f"2 c. à s.|d'eau de fleur d'oranger|{FLEUR_ORANGER}|1",
   f"1|zeste d'orange, râpé|Orange|1", f"20 cl|d'eau tiède|{EAU}|1", f"1|pincée de sel|{SEL}|1",
   f"2 c. à s.|d'huile d'olive, pour dorer|{HO}|1"],
  ["**Lever.** Levure délayée dans un peu d'eau tiède sucrée, 10 min jusqu'à mousseuse.",
   "**Pétrir.** Farine, sucre, sel, zeste d'orange, huile d'olive, fleur d'oranger, levure et reste de l'eau "
   "pétris 10 min jusqu'à une pâte souple qui se détache des parois.",
   "**Pousser.** Boule couverte d'un torchon, 1 h 30 à température ambiante jusqu'à doublée de volume.",
   "**Façonner.** Pâte dégazée, étalée en disque plat d'environ 1 cm d'épaisseur sur une plaque, 3 fentes "
   "entaillées au couteau du centre vers les bords (sans aller jusqu'au bout) pour qu'elle garde sa forme plate "
   "en cuisant.",
   "**Pousser à nouveau.** Couverte, 30 min, badigeonnée d'huile d'olive juste avant d'enfourner.",
   "**Cuire.** 15 à 18 min à 200 °C jusqu'à bien dorée. Tiède ou froide, rompue à la main."],
  tips=["La pompe est meilleure tiède, le soir même : elle sèche vite, comme la plupart des brioches sans matière "
        "grasse animale."],
  keep="2 jours à température ambiante, dans un torchon.", age=2, kids="✓ dès 2 ans.", fetes=["Noël"], profil=["sucre"])

K("nougat_blanc_maison", "Nougat blanc maison", "Nougat blanc", FR_PROVENCE, "D", 3, 10, 30, 30, "€€€",
  "Thermomètre à sucre, batteur, feuilles de papier azyme, moule rectangulaire.",
  "Un des treize desserts de Noël provençaux : meringue italienne enrichie au miel, amandes et pistaches grillées "
  "incorporées chaud, pris entre deux feuilles de papier azyme.",
  [f"250 g|de miel liquide (de préférence de lavande ou toutes fleurs)|{MIEL}|3", f"150 g|de sucre|{SUCRE}|2",
   f"50 g|d'eau|{EAU}|1", f"2|blancs d'œufs|{BLANC_OEUF}|2", f"250 g|d'amandes entières, grillées à sec|{AMANDE}|3",
   f"100 g|de pistaches décortiquées, grillées à sec|Pistache|2", "2|feuilles de papier azyme|-|1"],
  ["**Sirop.** Sucre et eau chauffés au thermomètre jusqu'à 145 °C (boule dure).",
   "**Miel.** En parallèle, miel chauffé à part jusqu'à 130 °C.",
   "**Meringue italienne.** Blancs montés en neige ferme ; miel chaud versé en filet dessus en fouettant, puis le "
   "sirop à 145 °C versé de la même façon. Fouetté 5 à 8 min à vitesse soutenue jusqu'à une meringue brillante, "
   "ferme et tiédie.",
   "**Incorporer.** Amandes et pistaches tièdes incorporées à la maryse, rapidement avant que la meringue ne "
   "fige.",
   "**Mouler.** Une feuille d'azyme au fond du moule, nougat versé et tassé, seconde feuille d'azyme sur le "
   "dessus, pressé à plat (une planche et un poids par-dessus).",
   "**Reposer.** Au moins 4 h à température ambiante avant de démouler et de découper en barres ou en cubes."],
  tips=["Le nougat devient vite collant à la découpe : un couteau passé sous l'eau chaude et essuyé entre chaque "
        "coupe glisse beaucoup mieux.",
        "Pas de thermomètre à sucre ? Verse une goutte de sirop dans un verre d'eau froide : à 145 °C, elle forme "
        "une boule dure qui ne s'aplatit pas entre les doigts."],
  keep="2 semaines dans une boîte hermétique, à température ambiante.", age=4, kids="✓ dès 4 ans (attention, colle aux dents des tout-petits).",
  fetes=["Noël"], profil=["sucre"])

K("vin_chaud_sans_alcool", "Vin chaud sans alcool (jus de raisin épicé)", "Mulled grape juice", FR_BASE, "B", 1, 6, 10, 20, "€",
  "Grande casserole.",
  "La boisson chaude et épicée des marchés de Noël, dans une version que petits et grands peuvent boire ensemble "
  "sans y toucher : jus de raisin infusé aux agrumes et aux épices de Noël, jamais porté à ébullition pour garder "
  "tout son parfum.",
  [f"1 L|de jus de raisin (pur jus)|{JUS_RAISIN}|3", f"1|orange, en rondelles|Orange|2", f"1|bâton de cannelle|{CANNELLE}|1",
   f"3|clous de girofle|Clou de girofle|1", f"1|étoile de badiane|{BADIANE}|1", f"1 morceau|de gingembre frais, en rondelles|{GING}|1",
   "2 c. à s.|de miel (facultatif, à ajuster selon le jus)|Miel|1?"],
  ["**Infuser.** Jus de raisin, rondelles d'orange, cannelle, girofle, badiane et gingembre réunis dans la "
   "casserole, chauffés à feu doux 15 à 20 min jusqu'à bien parfumé, sans jamais laisser bouillir (ça casse le "
   "goût du jus de raisin).",
   "**Goûter et ajuster.** Miel ajouté si le jus est trop acidulé à ton goût.",
   "**Filtrer et servir.** Épices retirées à la louche (ou filtré au chinois), servi bien chaud dans des tasses, "
   "avec une rondelle d'orange fraîche."],
  tips=["Avec de vrais invités adultes : une partie peut être servie à part, allongée d'un trait de vin rouge ou "
        "de rhum ambré pour ceux qui le souhaitent — jamais mélangé d'office dans le pichet commun."],
  age=1, kids="✓ dès 1 an (tiède, pas brûlant).", fetes=["Noël", "Nouvel An"], profil=["sucre"],
  credit=None)

K("huitres_ouverture_degustation", "Huîtres : les ouvrir et les déguster", "Oysters, shucking and serving", FR_BASE, "E", 2, 6, 20, 0, "€€€",
  "Couteau à huîtres, gant ou torchon épais, glace pilée.",
  "Le classique incontournable du réveillon français : la technique pour les ouvrir sans se blesser, et les deux "
  "façons de les servir, nature ou avec une petite sauce vinaigrée.",
  [f"36|huîtres (6 par personne), bien fermées et lourdes pour leur taille|Huîtres|3", f"-|glace pilée, pour le plateau|{SEL}|1",
   f"1|citron, en quartiers|{CIT}|1", f"2|échalotes, ciselées très fin, pour la mignonnette|Échalote|1",
   f"4 c. à s.|de vinaigre de vin rouge, pour la mignonnette|Vinaigre de vin rouge / blanc|1",
   f"-|poivre du moulin, pour la mignonnette|{POIVRE}|1", f"-|pain de seigle et beurre demi-sel, pour accompagner|{BEURRE}|1?"],
  ["**Vérifier.** Chaque huître tapotée : elle doit sonner plein et rester bien fermée. Une coquille ouverte qui "
   "ne se referme pas au toucher est écartée, jamais consommée.",
   "**Ouvrir.** Huître tenue dans un torchon épais (ou un gant anti-coupure), charnière vers soi, pointe du "
   "couteau à huîtres glissée dans la charnière et tournée d'un quart de tour pour faire levier, puis glissée "
   "le long de la coquille supérieure pour sectionner le muscle. Coquille plate soulevée, chair détachée de la "
   "coquille du dessous à son tour, sans jeter l'eau de mer qu'elle contient.",
   "**Dresser.** Huîtres ouvertes disposées bien à plat sur un lit de glace pilée, pour qu'elles gardent leur eau.",
   "**Mignonnette.** Échalotes, vinaigre et poivre mélangés, servis à part dans une petite coupelle.",
   "**Servir.** Nature avec un filet de citron, ou avec une pointe de mignonnette, accompagnées de pain de seigle "
   "et de beurre demi-sel."],
  tips=["Une huître qui sent fort ou dont l'eau est trouble à l'ouverture doit être écartée, pas juste rincée : "
        "dans le doute, mieux vaut la jeter.",
        "Le gant anti-coupure n'est pas un détail de prudence excessive : la main qui tient l'huître glisse "
        "facilement, et le couteau à huîtres est pointu."],
  age=6, kids="À partir de 6 ans en général, selon le goût de l'enfant pour les fruits de mer.", fetes=["Noël", "Nouvel An"], profil=["acide"])
