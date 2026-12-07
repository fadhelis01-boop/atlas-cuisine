/* ATLAS — service worker : fonctionnement hors connexion (recettes, audio système, minuteurs)
   et détection des nouvelles versions. VERSION est remplacée à chaque compilation. */
const VERSION = "2026-12-07T23:53:27.454Z";
const APP_CACHE = "atlas-app-" + VERSION;
const IMG_CACHE = "atlas-img-v1"; // photos : gardées d'une version à l'autre (elles ne changent pas de nom)
const CORE = ["./", "./index.html", "./manifest.webmanifest", "./icons/icon.svg", "./icons/icon-192.png", "./icons/apple-touch-icon.png"];

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const cache = await caches.open(APP_CACHE);
      await cache.addAll(CORE);
      try {
        const html = await (await fetch("./index.html", { cache: "reload" })).text();
        const assets = [...html.matchAll(/(?:src|href)="(\.\/assets\/[^"]+)"/g)].map((m) => m[1]);
        const all = ["./assets/Apprendre-DxYOugWU.js","./assets/Biblio-BZjb80ji.js","./assets/catalog-DLcGqlE_.js","./assets/Catalogue-BOrj85wf.js","./assets/Cook-C6ez9Mth.js","./assets/Courses-rwmkWWv1.js","./assets/credits-aMHUJxuO.js","./assets/Credits-DM2v1_9C.js","./assets/dico-Cg-8q5sG.js","./assets/Enfants-DIqOvn58.js","./assets/engine-CII0gMbO.js","./assets/Fetes-VBAG6Yh2.js","./assets/Frigo-0apMp2DJ.js","./assets/Household-DQU9ST3i.js","./assets/images_more-D_TJcoFO.js","./assets/imports-CujCWl6q.js","./assets/Imports-Cxoj0xlo.js","./assets/index-BZobv3dF.css","./assets/index-DOxEBSAm.js","./assets/leftovers-C6HPNcCJ.js","./assets/Marche-CmB1dTNi.js","./assets/Marinades-DkU_say_.js","./assets/Menu-Cbbp2akI.js","./assets/Onboarding-D9qSjCzA.js","./assets/Pains-L2Vpm-qf.js","./assets/Partage-BWspH_Tn.js","./assets/partage-Dh94LaO3.js","./assets/PiqueNique-zdovqu8d.js","./assets/planner-DNDDK5TU.js","./assets/Profil-Cr5voCK5.js","./assets/recipes_detail_0-CiHaiGSl.js","./assets/recipes_detail_1-GG0vGz91.js","./assets/recipes_detail_10-C2G4LWYp.js","./assets/recipes_detail_11-DiCGD-g7.js","./assets/recipes_detail_2-CJJV8HBI.js","./assets/recipes_detail_3-CUR3zi4B.js","./assets/recipes_detail_4-BxdTQncn.js","./assets/recipes_detail_5-DCDETdhM.js","./assets/recipes_detail_6-C6I8Q7pX.js","./assets/recipes_detail_7-BEACIa9F.js","./assets/recipes_detail_8-CbAICT01.js","./assets/recipes_detail_9-DEAqoj4D.js","./assets/recipe_videos-Ci2G22IY.js","./assets/Restes-CB5NKSDB.js","./assets/Sauces-Bx23bkyN.js","./assets/Semaine-DYiqevxl.js","./assets/sendLink-CGu19Eo0.js","./assets/StreetFood-mFl7WNZv.js","./assets/Techniques-CnkLPJdp.js","./assets/worldmap-BN1ZwdeE.js","./assets/ZeroDechet-HMNLSjvQ.js"].filter((a) => a && !a.startsWith("__")); // liste complète écrite à la compilation
        await cache.addAll([...new Set([...assets, ...all])]);
      } catch (e) {
        /* hors ligne pendant l'installation */
      }
    })(),
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      for (const k of await caches.keys()) if (k.startsWith("atlas-app-") && k !== APP_CACHE) await caches.delete(k);
      await self.clients.claim();
    })(),
  );
});

self.addEventListener("message", (e) => {
  if (e.data === "skip-waiting") self.skipWaiting();
  if (e.data && e.data.type === "img-max") e.waitUntil(caches.open(IMG_CACHE).then((c) => c.put(CAP_KEY, new Response(String(e.data.value)))));
});

async function networkFirst(req, fallbackUrl) {
  const cache = await caches.open(APP_CACHE);
  try {
    const res = await fetch(req);
    if (res.ok) cache.put(fallbackUrl ?? req, res.clone());
    return res;
  } catch (e) {
    return (await cache.match(fallbackUrl ?? req)) || (await caches.match(req)) || Response.error();
  }
}

// plafond du cache photos (audit dév 🟠 8) : environ 400 images, soit 15 à 25 Mo ; les plus anciennes partent d'abord
// quand la personne a choisi « enregistrer toutes les photos », le plafond est levé (sinon on effacerait ce qu'elle vient de télécharger)
let IMG_MAX = 400;
let imgPuts = 0;
const CAP_KEY = "./__atlas-img-max";
async function currentMax(cache) { const r = await cache.match(CAP_KEY); return r ? Number(await r.text()) || IMG_MAX : IMG_MAX; }
async function trimImages(cache) {
  const max = await currentMax(cache);
  const keys = (await cache.keys()).filter((k) => !k.url.endsWith("__atlas-img-max")); // ordre d'insertion
  for (const k of keys.slice(0, Math.max(0, keys.length - max))) await cache.delete(k);
}

async function imgCache(req) {
  const cache = await caches.open(IMG_CACHE);
  const hit = await cache.match(req);
  if (hit) return hit;
  try {
    const res = await fetch(req);
    if (res.ok) { await cache.put(req, res.clone()); if (++imgPuts % 25 === 0) trimImages(cache); }
    return res;
  } catch (e) {
    return Response.error(); // hors ligne et photo jamais vue : l'appli affiche l'illustration de secours
  }
}

async function cacheFirst(req) {
  const hit = await caches.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok) (await caches.open(APP_CACHE)).put(req, res.clone());
  return res;
}

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return; // liens TikTok, YouTube… : jamais mis en cache
  if (req.mode === "navigate") return event.respondWith(networkFirst(req, "./index.html"));
  if (url.pathname.includes("/assets/")) return event.respondWith(cacheFirst(req));
  if (url.pathname.includes("/img/")) return event.respondWith(imgCache(req));
  event.respondWith(networkFirst(req));
});

// Minuteur arrivé à échéance alors que l'application est en arrière-plan : la page demande l'affichage
self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  event.waitUntil(self.clients.matchAll({ type: "window" }).then((cs) => (cs[0] ? cs[0].focus() : self.clients.openWindow("./"))));
});
