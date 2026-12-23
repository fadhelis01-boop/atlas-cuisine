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

## Lot 2 (08/12/2026) : exploration des créateurs restants

- Reprise après le blocage TikTok du lot 1, une fois le CAPTCHA résolu manuellement par l'utilisateur. **49 des 60 profils restants explorés** (onglet « Populaire », 3 à 5 vidéos retenues par créateur pertinent), **46 gardés** (8 écartés : hors-cuisine, compte introuvable, onglet vide), picks ajoutés à `prive/createurs_2026-12-07.txt`. **Nouveau CAPTCHA à `@nutriefficace`/`@ouidad.drss`** (créateur #50) : exploration arrêtée net, jamais résolue par l'IA (règle absolue). **11 profils jamais atteints** : `nutriefficace, ouidad.drss, papintg, recettesouvenir, samlafranceoff, samyrebelle3, scupeats, sewoa.yvonne50tk, soreceitas79, vagabondpablo, valise.diplomatique`.
- **Bug corrigé** : le dict `EN_PLUS_2026_12_07` du lot 1 (défini dans `recipes_v7_tiktok_2026_12_07.py`) n'était jamais fusionné dans `videos_favoris.EN_PLUS` — orphelin depuis le lot 1, sans effet sur l'export. Fusion ajoutée dans `videos_favoris.py` (avec extraction de l'URL depuis les tuples `V()`). Deux ids erronés corrigés au passage : `yassa_poulet` → `poulet_yassa`, `tagine_poulet_olives` → `tajine_poulet_olives`.
- 138 publications classées (`releve_2026_12_07.py`, relancé sans modification). 13 fiches candidates rédigées puis **9 écartées faute de marge budget** (voir ci-dessous), 16 vidéos rattachées à des fiches existantes (`EN_PLUS_2026_12_07_LOT2`, dans `recipes_v7_tiktok_2026_12_07_lot2.py`).
- **Budget de démarrage déjà pile à 400/400 Ko avant ce lot** (zéro marge réelle, confirmé en mesurant le gzip exact : 399,81 Ko) : chaque fiche ajoutée coûte seulement ~70-100 octets gzip en moyenne (le texte se compresse bien contre le reste du catalogue), ce qui est trompeur — retirer une seule fiche ne libère presque rien, il faut en retirer beaucoup pour repasser sous le plafond. **Seulement 2 fiches ont pu être gardées** : pastel à la banane plantain (Côte d'Ivoire, `@aissa_kitchen`) et beurre maison (base, `@cheffe.madelaine`).
- **9 candidats bien sourcés mis de côté par contrainte budget, non inventés, à reprendre dès que l'index aura de la marge** : mafé au bœuf (`@aissa_kitchen`, en réalité déjà un doublon de `mafe_boeuf` existant), dégué au couscous de mil (`@les.delice.d.ines`), lait de poule maison (`@chesterfoodies`), cabri rôti corse (`@lardoise_porto_vecchio`), patate douce-guacamole-œuf (`@armandhasanpapaj`), charlotte à la mousse sans œuf (`@on_est_gourmands`), bûche au flan (`@cuisine.du.monde983`), gâteau au chocolat sans farine/beurre/sucre (`@cheffe.madelaine`), blackout cake sans cuisson (`@cooking_art7`). Les vidéos de gâteau roulé au chocolat et de pâte à tartiner sans sucre ont été rattachées en `EN_PLUS` à des fiches proches existantes (`buche_chocolat`, `pate_tartiner_maison`) plutôt que supprimées.
- **Conclusion pour les lots futurs** : le levier « alléger l'index » (raccourcir le texte des ingrédients) a un effet quasi nul en pratique (gzip compresse déjà très bien le texte répétitif du Tome 3) ; le seul levier qui marche est de réduire le nombre de fiches. Avant le prochain lot, envisager soit d'augmenter un peu le plafond (avec l'accord du propriétaire), soit un audit dédié pour alléger le catalogue existant (1654 fiches) plutôt que de sacrifier systématiquement les nouvelles.

## Lot 3 (23/12/2026) : réintégration des 8 candidats mis de côté

- **Le levier structurel qui marche enfin été trouvé** : `drinksAlcohol`/`drinksNoAlcohol` (accords boissons) déplacés de l'index vers le détail par fiche (`export_app_data.py`, tuple `DETAIL`). Ces deux champs ne sont lus que par la fiche elle-même (`RecipePage.tsx`) et par le composeur de menu (`menu.ts`, route déjà en « détail complet ») — jamais par une liste ou un filtre qui tourne sur l'index seul (vérifié : aucun usage dans `engine.ts`/`verdict`, qui doit au contraire rester dans l'index car appelé par presque tous les écrans de liste). Gain réel mesuré au build : **10 Ko compressés** (400 → 390 Ko), confirmé par les 132 tests toujours au vert. La conclusion du lot 2 (« seul réduire le nombre de fiches marche ») était donc incomplète : alléger le *texte* ne sert à rien (gzip le compresse déjà), mais **déplacer un champ entier, peu utilisé en liste, vers le détail lazy-loadé** fonctionne bien, car `recipes.json` est importé en `?raw` dans `data.ts`, donc inliné tel quel dans le bundle de démarrage.
- **Les 8 candidats du lot 2 sont réintégrés** (`recipes_v7_tiktok_2026_12_23.py`) : dêgê au couscous de mil, lait de poule maison, cabri rôti à la corse, patate douce-guacamole-œuf, charlotte à la mousse au chocolat sans œuf, bûche de Noël au flan, gâteau au chocolat sans farine/beurre/sucre raffiné, blackout cake sans cuisson. Deux entrées ajoutées au Tome 3 (`Biscuits au cacao (type petit-beurre cacaoté)` pour le blackout cake — les biscuits spéculoos existants n'étaient pas le bon produit).
- **Budget après réintégration** : 391/400 Ko (9 Ko de marge restante pour de prochains lots, grâce au seul allègement structurel ci-dessus).
