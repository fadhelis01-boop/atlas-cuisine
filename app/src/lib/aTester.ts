// Protocole d'essai en cuisine (audit gourmet 2026-10-21, recommandation 10). Aucune fiche d'ATLAS n'a été cuisinée :
// on commence par les 30 plats que « Ma semaine » propose le plus souvent (simulation de 26 semaines, test 80), car ce
// sont eux qu'un foyer rencontrera d'abord. Liste à régénérer si le planificateur change (voir la sortie du test 80).
import { RECIPE_BY_ID } from "./data";
import type { Recipe } from "./types";

export const PRIORITE: string[] = [
  "curry_legumes_coco",
  "cassolettes_crevettes_poireaux",
  "choucroute_mer",
  "vermicelles_riz_sautes_legumes",
  "goan_fish_curry",
  "hot_dog_maison",
  "fiskesuppe",
  "nikujaga",
  "curry_pois_chiches_express",
  "laxpudding",
  "dhal_epinards_coco",
  "gratin_chou_fleur_lentilles",
  "pancit_bihon",
  "yasai_kare",
  "fiskefrikadeller",
  "anda_curry",
  "locro_vegetarien",
  "currywurst_volaille",
  "bacalhau_bras",
  "parippu",
  "white_chicken_chili",
  "mafe_vegetarien",
  "thukpa",
  "merlu_beurre_blanc_poireaux",
  "zapiekanka",
  "dal_tadka",
  "eomuk_tang",
  "naan_boeuf_effilohe_raclette",
  "curry_fidjien_legumes",
  "matoke",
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
