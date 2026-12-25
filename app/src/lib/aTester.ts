// Protocole d'essai en cuisine (audit gourmet 2026-10-21, recommandation 10). Aucune fiche d'ATLAS n'a été cuisinée :
// on commence par les 30 plats que « Ma semaine » propose le plus souvent (simulation de 26 semaines, test 80), car ce
// sont eux qu'un foyer rencontrera d'abord. Liste à régénérer si le planificateur change (voir la sortie du test 80).
import { RECIPE_BY_ID } from "./data";
import type { Recipe } from "./types";

export const PRIORITE: string[] = [
  "cassolettes_crevettes_poireaux",
  "curry_legumes_coco",
  "choucroute_mer",
  "goan_fish_curry",
  "spaetzle_fromage",
  "fiskesuppe",
  "nikujaga",
  "curry_pois_chiches_express",
  "laxpudding",
  "bacalhau_bras",
  "spaghetti_sautes_crevettes",
  "dhal_epinards_coco",
  "misir_wat",
  "eomuk_tang",
  "moules_normande",
  "parippu",
  "pancit_bihon",
  "linguine_moules_scarole",
  "thukpa",
  "gratin_chou_fleur_lentilles",
  "jajangmyeon",
  "anda_curry",
  "doenjang_jjigae",
  "chop_suey_boeuf",
  "locro_vegetarien",
  "poisson_braise_camerounais",
  "garbanzos_espinacas",
  "curry_fidjien_legumes",
  "dal_tadka",
  "raclette_maison",
];

/** Ce qu'on note à chaque essai, dans « Mon carnet » de la fiche. */
export const PROTOCOLE: string[] = [
  "Suis la fiche à la lettre une première fois, sans corriger en route.",
  "Chronomètre la préparation et la cuisson : écris l'écart avec les temps annoncés.",
  "Vérifie chaque repère (couleur, odeur, texture) : arrive-t-il au moment dit ?",
  "Goûte avant de servir : sel, acidité, piquant. Note ce que tu as dû ajouter.",
  "Note les quantités : restes, assiettes trop justes, ingrédient en trop ou manquant.",
  "Note sur 5 et écris ce qu'il faut changer, puis exporte le carnet.",
];

export const aTester = (): Recipe[] => PRIORITE.map((id) => RECIPE_BY_ID[id]).filter(Boolean);
