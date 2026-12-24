# Audit « amateur peu à l'aise avec les applications » d'ATLAS (24/12/2026)

Je cuisine avec plaisir mais je ne suis pas à l'aise avec les applications : je tape avec deux doigts, je me perds
vite dans les menus, je n'ai jamais utilisé de « PWA », je ne sais pas ce qu'est un « service worker », et j'ai peur
d'appuyer sur le mauvais bouton et de perdre quelque chose. Cet audit regarde ATLAS avec ces yeux-là — pas le code,
pas le contenu des recettes, pas l'accessibilité au sens handicap (déjà vérifiée et conforme, voir `AUDIT_UI_UX_
2026-11-12.md` et `AUDIT_DEV_UX_2026-10-21.md`) : juste « est-ce que je comprends ce qu'on me demande, et est-ce que
j'ose appuyer ». Parcours réel en ligne (navigateur intégré, écran 375 px), chaque constat vérifié en ouvrant
vraiment l'écran et en lisant le texte ou le code affiché, pas une impression. **Explicitement hors scope** (déjà
traité ailleurs) : la confiance dans le régime alimentaire déclaré (`AUDIT_CUISINIER_AMATEUR_2026-11-21.md`), la
découvrabilité du coin Marinades (`AUDIT_DECOUVRABILITE_MARINADES_2026-11-24.md`), l'architecture et la performance
(`AUDIT_DEV_UX_SENIOR_2026-11-21.md`, `AUDIT_DEV_UX_MARINADES_2026-11-23.md`), le contenu culinaire
(`AUDIT_CHEF_PRO_SENIOR_2026-11-21.md`, `AUDIT_PATISSERIE_AMATEUR_2026-11-22.md`, `AUDIT_MARINADES_CHEF_2026-11-21.
md`, `AUDIT_SAUCES_AMATEUR_2026-11-21.md`). Rien n'a été corrigé : ce document liste les angles morts, par ordre de
gravité.

## 1. Constats mesurés

| # | Angle | Mesure | Gravité |
|---|---|---|---|
| 1 | **Des outils de développement/qualité interne s'affichent comme des fonctions normales, au même niveau visuel que mes favoris** | Trois endroits confirmés en lisant le code affiché : (a) `Profil.tsx:502` « Sur cet appareil » montre une mesure technique brute (« Ouverture d'ATLAS sur ce téléphone : 0,0 s en moyenne », « Ce qui te sert le plus : Profil (2), Accueil (1) ») ; (b) `Profil.tsx:505` « Journal des erreurs » — un titre de section qui sonne comme une alerte alors que son seul message est « Aucune erreur enregistrée » ; (c) `Biblio.tsx:111`, dans **« Mes recettes »**, une section entière « À tester en priorité (0/30) » avec un protocole professionnel complet (« Chronomètre la préparation… vérifie chaque repère… exporte le carnet ») — c'est en réalité l'outil de relecture des recettes par le propriétaire de l'application (Tome 7), mélangé sans distinction à mes vrais favoris, mon carnet et mes menus. Rien ne dit « ceci est pour aider l'équipe d'ATLAS, pas obligatoire pour toi ». | **forte** |
| 2 | **Le cœur du mot-clé « mode strict » m'est donné sans définition, dès le tout premier écran** | L'écran de bienvenue (`Onboarding`) dit : « Tout se change ensuite dans Profil (équipement, **mode strict**). » — aucune explication n'est donnée à ce moment-là. Il faut aller jusqu'à Profil pour lire (`Profil.tsx`, case à cocher) : « Mode strict : en cas de doute (ingrédient « possible »), exclure la recette » — qui, une fois trouvée, est en fait claire. Le problème n'est pas l'explication elle-même (bonne) mais de nommer un réglage technique sur l'écran le plus important de toute l'appli (le premier) sans un mot pour le situer. | moyenne |
| 3 | **Une fiche introuvable (lien périmé, favori renommé partagé par quelqu'un d'autre, faute de frappe dans l'adresse) ne me dit rien et ne propose rien** | Testé en ouvrant `#/recette/<id-inexistant>` : la page affiche seulement le titre « Recette introuvable » et un lien « Retour » — confirmé dans le code, `RecipePage.tsx:331-336` : `{null}` comme contenu. Aucune suggestion, aucun lien vers la recherche, rien. À comparer avec l'état « recherche sans résultat » (`Search.tsx`), qui lui propose des mots-clés de secours et des rubriques — exactement ce qui manque ici. | moyenne |
| 4 | **Le cœur « favoris » n'a aucun mot écrit à côté, sur aucune carte de recette** | Vérifié sur `/recettes` (1656 fiches) : chaque carte a un bouton avec seulement une icône de cœur, dont le texte caché pour les lecteurs d'écran dit « Ajouter … aux favoris » — mais rien n'est visible à l'écran pour quelqu'un qui regarde simplement la page. Ce symbole suppose l'habitude des réseaux sociaux (Instagram, TikTok) ; quelqu'un qui n'a jamais utilisé ce genre d'appli peut hésiter à appuyer, sans savoir si ça va « aimer », « noter », ou faire autre chose. | faible |

## 2. Ce qui est déjà solide (vérifié, pas un point à corriger)

- **Mode cuisine** (`#/cuisine/<id>`) : testé pas à pas sur une vraie fiche. Chaque étape est numérotée (« ÉTAPE 2/4 »),
  les boutons du bas ont tous un mot écrit (Retour, Lire, Tout lire, À la voix, Suivant — jamais une icône seule), un
  minuteur s'appelle « Lancer 18 à 20 min » en toutes lettres, et surtout un bouton **« Je ne comprends pas un mot »**
  existe sur chaque étape — exactement la réponse à la peur du vocabulaire technique. Rien à corriger ici.
- **Confirmation avant suppression** : le bouton « Tout effacer » (Profil › Mes données) déclenche bien une question
  claire avant d'agir (« Effacer toutes tes données ATLAS sur cet appareil ? »), pas une suppression immédiate ;
  pareil pour « Importer une sauvegarde ». Vérifié dans le code (`Profil.tsx:485,560`).
- **Instructions d'installation sur iPhone** : contrairement à une hypothèse de départ, le bandeau d'installation
  décrit le geste en mots, pas seulement en jargon (« Touche le bouton Partager de Safari (le carré avec une flèche
  vers le haut) », `Home.tsx:233`) — exactement ce qu'il faut pour quelqu'un qui ne connaît pas l'icône par cœur.
- **Recherche sans résultat** : contrairement à la fiche introuvable (constat n°3), une recherche qui ne donne rien
  propose immédiatement des mots de secours et deux autres chemins (Frigo, Toutes les recettes) — un bon modèle à
  reprendre pour le constat n°3.
- **Page de filtres** (`/recettes`) : tous les réglages (Occasion, Région, Trier) sont des mots simples, aucune icône
  seule sans texte, les symboles (●, €, 🧒, ▶) sont toujours accompagnés d'un mot.

## 3. Pourquoi ce sont des angles morts

Le constat n°1 est le plus sérieux parce qu'il touche directement la peur énoncée par cet amateur : voir une section
« Journal des erreurs » ou un protocole de test professionnel au milieu de ses propres favoris donne l'impression
que quelque chose ne va pas, ou que l'appli est « pour les développeurs », alors que ce sont des outils internes au
propriétaire du projet qui n'ont simplement jamais été séparés visuellement du reste. Le constat n°2 montre le même
réflexe à l'envers : un mot técnique nommé tôt, sans attendre le moment où son explication est déjà prête plus loin
dans l'appli. Les constats n°3 et 4 sont plus mineurs mais cohérents : l'application est déjà très soigneuse sur la
plupart des culs-de-sac (recherche vide) et des gestes nouveaux (installation, mode cuisine) — ces deux-là sont
simplement les endroits où le même soin n'est pas encore arrivé.

## 4. Pistes de correction (non appliquées)

- **#1** : regrouper « Sur cet appareil » et « Journal des erreurs » sous une section explicitement nommée quelque
  chose comme « Informations techniques (pour aider à améliorer ATLAS) », repliée par défaut ; dans « Mes
  recettes », déplacer « À tester en priorité » hors de la vue normale (ex. dans Profil › À propos, ou derrière un
  lien « Aider à corriger les fiches ») plutôt que dans la liste que voit tout le monde en ouvrant ses recettes.
- **#2** : sur l'écran de bienvenue, remplacer « mode strict » par une formulation sans ce nom technique (ex. « tu
  pourras aussi choisir d'exclure les recettes douteuses, dans Profil »), et garder le nom « mode strict » pour
  l'endroit où il est déjà bien expliqué.
- **#3** : donner à la page « Recette introuvable » le même traitement que la recherche sans résultat : une phrase
  rassurante (« Cette fiche a peut-être changé de nom ») et des liens vers la recherche et l'accueil, au lieu de
  `{null}`.
- **#4** : ajouter un texte visible à côté du cœur sur la première carte d'une liste (ex. une légende une seule
  fois : « ♥ = garder dans mes favoris »), ou au moins un texte visible au premier contact (ex. dans l'accueil de
  bienvenue), plutôt que de compter uniquement sur le texte caché pour lecteurs d'écran.

## 5. Corrigé (commit 2026-12-24)

- **#1** : `Profil.tsx` — « Sur cet appareil » et « Journal des erreurs » regroupés sous une section « Informations
  techniques », chacun dans un `LazyDetails` (accordéon déjà utilisé ailleurs dans l'appli) replié par défaut,
  intitulé « … (pour aider à améliorer ATLAS, pas obligatoire) ». `Biblio.tsx` — « À tester en priorité » déplacé
  dans une section « Aider à corriger les fiches (optionnel) », repliée par défaut, hors de la vue normale de « Mes
  recettes ».
- **#2** : `Onboarding.tsx` — « mode strict » retiré du tout premier écran, remplacé par « si tu veux exclure aussi
  les recettes douteuses » ; le nom technique reste à sa place déjà claire dans Profil.
- **#3** : `RecipePage.tsx` — la page « Recette introuvable » affiche maintenant « Cette fiche n'existe plus ou a
  changé de nom » avec deux liens de secours (Chercher une recette, Retour à l'accueil), sur le modèle de la
  recherche sans résultat, au lieu de `{null}`.
- **#4** : `ui.tsx` (`RecipeCard`) — une légende visible « ♥ = garder dans mes favoris » s'affiche une seule fois
  dans toute l'appli, sur la toute première carte de recette rencontrée (mémorisée en `localStorage`, jamais
  répétée ensuite).

Vérifié : `npm run build` (132 contrôles, smoke, budget 392/400 Ko) et dans le navigateur (grille de recettes,
fiche introuvable, Profil, Mes recettes).
