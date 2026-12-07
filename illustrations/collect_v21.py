# -*- coding: utf-8 -*-
"""Photos des 85 fiches du Dictionnaire des ingrédients encore sans photo (07/12/2026). Licences libres seulement.
Usage : ATLAS_DB=candidats_v21.json ATLAS_WORKERS=3 .venv/Scripts/python.exe collect_v21.py"""
import collect_v2 as C
Q = {
 # Alcools, arômes & dérivés alcoolisés
 "verjus": ["verjus bottle", "verjuice grape juice bottle"],
 "vin-rouge": ["red wine bottle glass", "red wine pouring glass"],
 "vin-jaune-jura": ["vin jaune jura bottle", "jura yellow wine clavelin"],
 "vin-moelleux-liquoreux": ["sauternes sweet wine bottle", "dessert wine glass"],
 "vermouth": ["vermouth bottle", "vermouth glass ice"],
 "cidre": ["bottle cider apple", "cidre bouteille normandie"],
 "poire-boisson": ["poire williams cider bottle", "pear cider bottle"],
 "calvados": ["calvados bottle", "calvados apple brandy glass"],
 "rhum-ambre-blanc": ["white rum bottle", "amber rum bottle glass"],
 "whisky-bourbon": ["whisky glass bottle", "bourbon glass ice"],
 "vodka": ["vodka bottle glass", "vodka shot glass"],
 "gin-genievre": ["gin bottle glass tonic", "gin juniper berries bottle"],
 "tequila": ["tequila bottle shot", "tequila glass lime"],
 "kirsch-eaux-de-vie-de-fruits": ["kirsch bottle cherry brandy", "eau de vie fruit bottle"],
 "grand-marnier-cointreau-triple-sec": ["grand marnier bottle", "triple sec orange liqueur bottle"],
 "amaretto": ["amaretto bottle glass", "amaretto almond liqueur"],
 "liqueur-de-cafe": ["coffee liqueur bottle", "kahlua bottle glass"],
 "creme-de-whisky-liqueur-cremeuse": ["irish cream liqueur bottle", "baileys bottle glass"],
 "arome-amande-amere-rhum-aromes": ["bitter almond extract bottle", "baking flavoring extract bottle"],
 "cerises-fruits-a-l-eau-de-vie": ["cherries in brandy jar", "brandied cherries jar"],
 # Condiments, sauces du commerce, bouillons & bases
 "moutarde-jaune-americaine-douce": ["yellow mustard bottle american", "french's mustard squeeze bottle"],
 "raifort-creme-ou-rape": ["horseradish cream jar", "grated horseradish jar"],
 "tamari": ["tamari soy sauce bottle", "tamari sauce bottle"],
 "vinaigre-blanc": ["white vinegar bottle", "distilled vinegar bottle"],
 "vinaigre-de-malt": ["malt vinegar bottle", "malt vinegar glass bottle"],
 "jus-de-citron-bouteille": ["lemon juice bottle", "bottled lemon juice"],
 "bouillon-cube-boeuf": ["beef bouillon cube", "beef stock cube wrapped"],
 "fond-de-veau-de-volaille-poudre": ["chicken stock powder jar", "veal demi glace powder"],
 "dashi-instantane": ["dashi powder packet", "instant dashi granules"],
 "fumet-de-poisson-maison": ["fish stock pot", "fish fumet broth pot"],
 "fumee-liquide": ["liquid smoke bottle", "liquid smoke flavoring bottle"],
 # Épices, sels & mélanges
 "poudre-de-vanille": ["vanilla powder jar", "ground vanilla powder"],
 "melange-cajun": ["cajun seasoning spice", "cajun spice blend bowl"],
 "melange-tex-mex-fajitas": ["fajita seasoning spice mix", "tex mex spice blend"],
 "piment-doux-poudre-de-poivron": ["sweet paprika powder bowl", "paprika powder spoon"],
 # Farines, pains, pâtes & pâtes de base
 "farine-d-amande-poudre-d-amande": ["almond flour bowl", "ground almond powder bowl"],
 "pain-de-campagne-complet": ["pain de campagne bread loaf", "rustic country bread loaf"],
 "pain-d-epices": ["pain d'epices gingerbread loaf", "french spice bread loaf"],
 "ravioles-fraiches-du-dauphine-ou-autres": ["ravioles du dauphine", "small french ravioli fresh"],
 "lasagnes": ["lasagna sheets raw", "dried lasagna pasta sheets"],
 # Huiles, graisses, sucrants, chocolat, fruits à coque & graines
 "huile-de-noix-de-noisette": ["walnut oil bottle", "hazelnut oil bottle"],
 "huile-de-pepins-de-raisin-mais": ["grapeseed oil bottle", "corn oil bottle"],
 "beurre-d-amande-noisette": ["almond butter jar", "hazelnut butter jar spread"],
 "graisse-de-canard": ["duck fat jar", "duck fat tin"],
 "graisse-de-boeuf-suif": ["beef tallow jar", "beef suet block"],
 "sucre-blanc-roux-cassonade-vergeoise": ["brown sugar white sugar bowls", "cassonade sugar bowl"],
 "sucre-vanille": ["vanilla sugar packet", "sucre vanille sachet"],
 # Légumes, champignons & algues
 "panais-rutabaga": ["parsnip rutabaga vegetables", "parsnips fresh whole"],
 "truffe-fraiche-ou-pelures": ["fresh black truffle", "truffle shavings"],
 "roquette-mache": ["arugula rocket salad leaves", "mache lamb's lettuce salad"],
 "endive": ["endive belgian chicory", "endive whole vegetable"],
 "capres": ["capers jar", "capers bowl brine"],
 # Œufs & produits laitiers (et alternatives)
 "oeuf-pasteurise-liquide": ["liquid pasteurized egg carton", "liquid egg bottle"],
 "lait-entier-demi-ecreme-ecreme": ["milk bottle glass", "whole milk carton glass"],
 "babeurre": ["buttermilk bottle", "buttermilk carton glass"],
 "lait-concentre-sucre-non-sucre": ["condensed milk can", "sweetened condensed milk tin"],
 "creme-fleurette-liquide": ["liquid cream bottle", "pouring cream carton"],
 "gorgonzola": ["gorgonzola cheese wedge", "blue cheese gorgonzola"],
 # Poissons, crustacés & fruits de mer
 "thon-frais": ["fresh tuna steak", "raw tuna fillet"],
 "hareng": ["herring fish whole", "smoked herring fish"],
 "bar-loup": ["sea bass whole fish", "loup de mer fish"],
 # Porc, charcuterie et alternatives sans porc
 "lardons": ["lardons diced bacon bowl", "diced bacon pieces"],
 "coppa-capocollo": ["coppa capocollo sliced", "capocollo cured meat sliced"],
 "gelatine-alimentaire": ["gelatin sheets leaves", "gelatin powder packet"],
 "os-couenne-de-jambon-bouillon": ["ham bone pot", "ham hock stock pot"],
 "poitrine-de-dinde-fumee": ["smoked turkey bacon sliced", "turkey breast smoked sliced"],
 "jambon-de-dinde-de-poulet": ["turkey ham sliced", "chicken ham sliced deli"],
 "gelatine-de-boeuf-poisson-agar-agar-pectine": ["agar agar powder", "agar agar flakes"],
 "graisse-de-canard-beurre-clarifie": ["clarified butter ghee jar", "ghee jar"],
 "champignons-fumes-tempeh-fume": ["smoked tempeh sliced", "tempeh block sliced"],
 # Produits du monde (par zone)
 "pate-d-arachide": ["peanut paste jar", "groundnut paste jar africa"],
 "cachaca-pisco": ["cachaca bottle", "pisco bottle glass"],
 "colombo-melange-antillais": ["colombo spice blend", "caribbean curry powder colombo"],
 # Viandes & volailles (hors porc)
 "macreuse-gite": ["beef chuck roast raw", "beef shin cut raw"],
 "pied-de-veau-de-boeuf": ["veal trotter raw", "calf's foot raw"],
 "roti-de-veau": ["veal roast raw", "rolled veal roast"],
 "tete-de-veau": ["tete de veau dish", "veal head cooked dish"],
 "ris-de-veau": ["veal sweetbread raw", "ris de veau sweetbread"],
 "rognons-de-veau": ["veal kidney raw", "veal kidneys butcher"],
 "agneau-hache": ["ground lamb raw", "minced lamb meat"],
 "foie-gras-de-canard-cru": ["raw duck foie gras lobe", "foie gras cru"],
 "pigeonneau": ["squab pigeon raw", "young pigeon poultry"],
 "lievre": ["hare game meat raw", "wild hare whole"],
 "faisan": ["pheasant bird whole", "pheasant game bird"],
 "cuisses-de-grenouilles": ["frog legs raw", "frog legs cooking"],
}
C.ALL = {f"ingredient/{k}": v for k, v in Q.items()}
if __name__ == "__main__":
    db, keys = C.collect("")
    C.sheets(db, keys, "v21/")
