/* ATLAS — service worker : fonctionnement hors connexion (recettes, audio système, minuteurs)
   et détection des nouvelles versions. VERSION est remplacée à chaque compilation. */
const VERSION = "2026-12-24T02:41:36.922Z";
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
        const all = ["./assets/Apprendre-Cy1M5tJ2.js","./assets/Biblio-s6yeQEc2.js","./assets/catalog-BKpph-KW.js","./assets/Catalogue-CKZqYdQ7.js","./assets/Cook-C61K1XEP.js","./assets/Courses-CHlZucYS.js","./assets/credits-aMHUJxuO.js","./assets/Credits-EqG8vwXr.js","./assets/dico-DPJgiCSe.js","./assets/Enfants-BXZ9-YRR.js","./assets/engine-CzrEDZam.js","./assets/Fetes-Dx9JAPvP.js","./assets/Frigo-CPpHbKel.js","./assets/Household-CgGDhCyp.js","./assets/images_more-D_TJcoFO.js","./assets/imports-CujCWl6q.js","./assets/Imports-DIxmag3s.js","./assets/index-BiSjCq0L.js","./assets/index-Dmwj01TE.css","./assets/leftovers-Bn2rr-OX.js","./assets/Marche-DlDtDiK4.js","./assets/Marinades-W1mX-RJy.js","./assets/Menu-DgUSLklA.js","./assets/Onboarding-BuChk_07.js","./assets/Pains-Zc26_uEN.js","./assets/partage-BbSlcvti.js","./assets/Partage-enNpGrfS.js","./assets/PiqueNique-D5MYn9iZ.js","./assets/planner-3BQq4a4g.js","./assets/Profil-gGHzuX4c.js","./assets/recipes_detail_0-BjyK8Qhi.js","./assets/recipes_detail_1-BkC9E5fw.js","./assets/recipes_detail_10-SExaHYyR.js","./assets/recipes_detail_11-DonvaAxI.js","./assets/recipes_detail_2-DHlGLaSL.js","./assets/recipes_detail_3-Dcjod-x3.js","./assets/recipes_detail_4-uzjj1-N8.js","./assets/recipes_detail_5-BisGNSTq.js","./assets/recipes_detail_6-CwL4w-wx.js","./assets/recipes_detail_7-ChnpNyv2.js","./assets/recipes_detail_8-CyoNMg-2.js","./assets/recipes_detail_9-pliOLgph.js","./assets/recipe_videos-ZMYBMu5O.js","./assets/Restes-DLdv9qGG.js","./assets/Sauces-Drm7w51x.js","./assets/Semaine-C6GPVzGF.js","./assets/sendLink-VvHkCKFo.js","./assets/StreetFood-BfXqMwIM.js","./assets/Techniques-DMCD33kP.js","./assets/worldmap-BN1ZwdeE.js","./assets/ZeroDechet-DJQ0xagg.js"].filter((a) => a && !a.startsWith("__")); // liste complète écrite à la compilation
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
