/* ATLAS — service worker : fonctionnement hors connexion (recettes, audio système, minuteurs)
   et détection des nouvelles versions. VERSION est remplacée à chaque compilation. */
const VERSION = "2026-12-07T13:00:39.021Z";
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
        const all = ["./assets/Apprendre-C3u2LGkZ.js","./assets/Biblio-ocdfcI2s.js","./assets/catalog-C2ueADbY.js","./assets/Catalogue-C0BOq8Hr.js","./assets/Cook-C5Y3k_47.js","./assets/Courses-CW9I6rUW.js","./assets/Credits-C9Dasd88.js","./assets/credits-liSHl3w2.js","./assets/dico-DfI6__yq.js","./assets/Enfants-Rk-iz0GO.js","./assets/engine-BOwrzVZW.js","./assets/Fetes-DejBhvuu.js","./assets/Frigo-DlBn6Qog.js","./assets/Household-CYpXDZyY.js","./assets/images_more-BXL_arQc.js","./assets/imports-B69cGdgM.js","./assets/Imports-BF4qe2fb.js","./assets/index-bts7TO2A.js","./assets/index-BZobv3dF.css","./assets/leftovers-o9qCQrJZ.js","./assets/Marche-CHip-2sZ.js","./assets/Marinades-HWea5ZOo.js","./assets/Menu-Dt2vnS2h.js","./assets/Onboarding-DKuxdxBM.js","./assets/Pains-X0hNtvMp.js","./assets/partage-BY9mN2p5.js","./assets/Partage-IKzn5Z5E.js","./assets/PiqueNique-DWslkW3T.js","./assets/planner-C3w1PrUJ.js","./assets/Profil-DHx58h_p.js","./assets/recipes_detail_0-Bp6zJ7t-.js","./assets/recipes_detail_1-GG0vGz91.js","./assets/recipes_detail_10-C2G4LWYp.js","./assets/recipes_detail_11-DJwKCT3R.js","./assets/recipes_detail_2-CJJV8HBI.js","./assets/recipes_detail_3-ClNGALXd.js","./assets/recipes_detail_4-BxdTQncn.js","./assets/recipes_detail_5-1zHtYesn.js","./assets/recipes_detail_6-JEwSwsaw.js","./assets/recipes_detail_7-CP3l_2YK.js","./assets/recipes_detail_8-BcPuqJBf.js","./assets/recipes_detail_9-DEAqoj4D.js","./assets/recipe_videos-ELQ9-0Aq.js","./assets/Restes-MN7bYOzS.js","./assets/Sauces-Bey47sXr.js","./assets/Semaine-vtnhYtyl.js","./assets/sendLink-BBWJ2k5D.js","./assets/StreetFood-3UE9k0C_.js","./assets/Techniques-BqW3R6yR.js","./assets/worldmap-BN1ZwdeE.js","./assets/ZeroDechet-Bugoxib2.js"].filter((a) => a && !a.startsWith("__")); // liste complète écrite à la compilation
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
