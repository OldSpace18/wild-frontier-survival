# WILD FRONTIER — SURVIVAL

Első játszható prototípus Android tabletre és iPhone-ra.

## Fájlok
- `index.html` – a játék és a Babylon.js 3D jelenet
- `manifest.webmanifest` – telepíthető webalkalmazás metaadatai
- `sw.js` – alap offline gyorsítótárazás

## Indítás
A projektet HTTPS-en kell közzétenni (például Vercel vagy GitHub Pages), mert a service worker csak biztonságos környezetben működik.
A 3D motor első betöltéskor a Babylon.js CDN-ről töltődik le, ezért az első indításhoz internet szükséges.

## iPhone telepítés
1. Nyisd meg a közzétett HTTPS címet Safariban.
2. Megosztás → Főképernyőhöz adás.
3. Ha megjelenik, kapcsold be a „Megnyitás webalkalmazásként” lehetőséget.
4. Add hozzá a főképernyőhöz.

## Megjegyzés
Ez egy korai prototípus: alap 3D környezet, mobilos mozgás, erőforrásgyűjtés, éhség/szomjúság és nappal-éjszaka ciklus található benne. A mentés, víz, ellenfelek, crafting-rendszer és további játékrendszerek a következő fejlesztési fázisokban készülnek.
