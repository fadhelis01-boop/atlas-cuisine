# Favoris TikTok — relevé du 07/12/2026

Suite à la demande du propriétaire : récupérer les nouveaux favoris TikTok, intégrer le chicken pulao demandé explicitement, et revisiter les créateurs déjà consultés pour voir s'ils ont publié de nouvelles recettes.

## Méthode

1. Relevé des favoris TikTok ajoutés depuis le dernier relevé connu (20/11/2026) : défilement de la grille Favoris jusqu'au repère connu `@fabulouskitchen_/video/7706515530366160160`.
2. Revisite de 9 créateurs déjà consultés dans des sessions précédentes (ammey.food, chesterfoodies, doscolafries, lacuisinedemarina, lardoise_porto_vecchio, les.delice.d.ines, marcpizza_, williitzmcv ; on_est_gourmands n'avait rien de nouveau).
3. Début d'exploration de nouveaux créateurs (aomydiary456, armandhasanpapaj) — **interrompue par une limitation temporaire de TikTok** (voir « Limites » ci-dessous), avant d'avoir pu explorer les 62 nouveaux profils initialement repérés. Seuls 2 des 62 ont été traités.
4. Collecte des légendes via `recettes-classees/collecte_legendes.py` (appels HTTP, pas de navigateur).
5. Classification via `recettes-classees/releve_2026_12_07.py` (adapté du script du 20/11, étendu pour couvrir à la fois le relevé de favoris et les profils créateurs en une seule passe) : **107 publications classées, 24 écartées** (hors-cuisine : publicités, republications sans recette, etc.).
6. Rédaction de 16 nouvelles fiches dans `bible/recipes_v7_tiktok_2026_12_07.py`, et rattachement de 6 vidéos à des fiches déjà existantes (`EN_PLUS_2026_12_07`) plutôt que de créer des doublons.
7. 4 ingrédients ajoutés au référentiel (`BIBLE_TOME3_REFERENTIEL_INGREDIENTS.md`) et au dictionnaire (`dico_2.py`, `dico_3.py`) : Gorgonzola, Ravioles fraîches, Vin jaune (Jura), Pain d'épices.
8. Export (`export_app_data.py`) puis `npm run build` complet (132 contrôles) jusqu'à obtenir un passage propre, budget de démarrage à 400/400 Ko (pile au plafond, zéro marge).
9. Vérification visuelle locale (fiche pulao, carbonade flamande, trileçe) puis en production après déploiement.

## Nouvelles fiches (16)

- **Pulao de poulet** (Pakistan) — le chicken pulao demandé explicitement. Vidéo source (`@cookwithnabeela`) sans détail de recette dans la légende (hashtags seulement) : fiche rédigée comme une recette de référence authentique pakistanaise, selon le précédent déjà établi pour les sources TikTok sans contenu détaillé. Un faux positif a été écarté (`@don_sido_` « RIZ PILAU » — en réalité un pilaou au bœuf comorien, pas du poulet).
- 4 sauces fast-food (`@doscolafries`) : sauce curry McDo, sauce steakhouse Burger King, sauce ranch Burger King, sauce frites McDo.
- Carbonade flamande, tourte jurassienne au poulet et morilles, soupe de ravioles aux légumes, pâtes au gorgonzola et endives.
- Riz gras camerounais, kondré à la chèvre.
- 2 fiches fusion naan (naan au bœuf effiloché façon raclette, naan au fromage et bœuf).
- Trileçe et byrek à la courge et à la feta (Albanie), canistrelli (Corse).

## Vidéos rattachées à des fiches existantes (6)

`sauce_tartare`, `mayonnaise`, `yassa_poulet`, `tagine_poulet_olives`, `poule_au_pot`, `chili_con_carne` — deux autres fiches avaient été rédigées par erreur avant de découvrir qu'elles dupliquaient des titres déjà au catalogue (sole meunière, chili con carne) ; supprimées et remplacées par ce rattachement.

## Limites et points de vigilance

- **Limitation TikTok** : après une quinzaine de navigations rapides entre profils, TikTok a bloqué temporairement toute la session (y compris le propre profil de l'utilisateur) avec le message « Une erreur est survenue ». L'exploration des nouveaux créateurs s'est arrêtée à 2 profils sur 62 prévus. Les 60 profils restants (liste dans `prive/NOUVEAUX_AUTEURS_a_explorer_2026-12-07.txt`) n'ont pas été vérifiés et devront l'être dans une session future, une fois le blocage levé (quelques heures en général, d'après l'expérience du 20/11).
- **Bug d'auteur corrigé en cours de route** : les 14 nouvelles fiches de plats avaient toutes, au départ, leurs champs `portions`/`actif`/`repos` dans le mauvais ordre (ex. `portions=15` au lieu d'un nombre de parts réaliste), ce qui empêchait silencieusement le calcul des protéines par portion (`proteines.py` ne calcule que si `portions <= 8`). Corrigé une à une, en recoupant avec le texte réel de chaque recette.
- **Budget de démarrage pile au plafond** (400 Ko / 400 Ko) : il ne reste plus de marge. Toute prochaine fiche risque de nécessiter d'alléger l'index avant de pouvoir en ajouter (ne jamais relever le plafond, cf. convention du projet).
- Format `var=` (variantes sans alcool) : à reproduire exactement comme dans `recipes_v7_sauces_2026_11_21.py` — liste de contraintes (`["alcohol"]`), dict de remplacement avec des listes de tuples `(ref, ratio)`.
