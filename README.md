# Onlineskolen – spil

Små klassespil til Onlineskolen, bygget på Supabase-projektet `onlineskole-platform`.

- `/` – elevernes indgang: skriv koden, og man sendes til det rigtige spil.
- `/laerer` – lærerforside: vælg Yatzy, Blackjack, Pakkeleg, Varulv eller The Mind.
- `/yatzy/` – Yatzy og Maxi Yatzy i grupper. Lærer: `/laerer/yatzy`.
- `/blackjack/` – Blackjack ved borde med computer-dealer. Lærer: `/laerer/blackjack`.
- `/pakkeleg/` – Pakkeleg med terninger på tur, donationsrunde og udpakning. Lærer: `/laerer/pakkeleg`. Lærerens browser styrer spillet; eleverne forbindes via Realtime-kanalen `pakkeleg-<kode>`. Gavebilleder ligger i Storage-bucket `pakkeleg`. Test alene på `/pakkeleg/?demo`.
- `/varulv/` – Varulv (nordisk udgave) med alle 18 roller, Mimers Hoved, Niflheims Tåge og nominering. Lærer (skjald): `/laerer/varulv`. Lærerens browser styrer spillet. Offentlig kanal `varulv-<kode>` bærer kun det, alle må se; hver elev har sin egen kanal `varulv-<kode>-<hemmelighed>`, hvis navn sendes RSA-krypteret til læreren, så rollerne aldrig sendes til alle. Tilstanden gemmes i `varulv_state`. Kortbilleder i `varulv/kort/`. Test alene på `/varulv/?demo`.
- `/themind/` – The Mind: samarbejdsspil i hold på 2–4, hvor kortene 1–100 skal lægges i stigende rækkefølge uden at tale sammen. Liv, kastestjerner, belønninger, stop/klar og blind mode. Lærer: `/laerer/themind`. Lærerens browser styrer alle hold; hver elev får kun sine egne kort gennem sin egen kanal `themind-<kode>-<hemmelighed>` (navnet sendes RSA-krypteret som i Varulv). Tilstanden gemmes i `themind_state`. Kortbilleder i `themind/kort/`. Test alene på `/themind/?demo`.

Siderne er rene statiske filer og kræver ingen build. Når den samlede Next.js-platform kommer, flyttes de ind i `public/`.
