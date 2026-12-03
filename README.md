# Onlineskolen – spil

Små klassespil til Onlineskolen, bygget på Supabase-projektet `onlineskole-platform`.

- `/` – elevernes indgang: skriv koden, og man sendes til det rigtige spil.
- `/laerer` – lærerforside: vælg Yatzy, Blackjack, Pakkeleg eller Varulv.
- `/yatzy/` – Yatzy og Maxi Yatzy i grupper. Lærer: `/laerer/yatzy`.
- `/blackjack/` – Blackjack ved borde med computer-dealer. Lærer: `/laerer/blackjack`.
- `/pakkeleg/` – Pakkeleg med terninger på tur, donationsrunde og udpakning. Lærer: `/laerer/pakkeleg`. Lærerens browser styrer spillet; eleverne forbindes via Realtime-kanalen `pakkeleg-<kode>`. Gavebilleder ligger i Storage-bucket `pakkeleg`. Test alene på `/pakkeleg/?demo`.
- `/varulv/` – Varulv (nordisk udgave) med alle 18 roller, Mimers Hoved, Niflheims Tåge og nominering. Lærer (skjald): `/laerer/varulv`. Lærerens browser styrer spillet. Offentlig kanal `varulv-<kode>` bærer kun det, alle må se; hver elev har sin egen kanal `varulv-<kode>-<hemmelighed>`, hvis navn sendes RSA-krypteret til læreren, så rollerne aldrig sendes til alle. Tilstanden gemmes i `varulv_state`. Kortbilleder i `varulv/kort/`. Test alene på `/varulv/?demo`.

Siderne er rene statiske filer og kræver ingen build. Når den samlede Next.js-platform kommer, flyttes de ind i `public/`.
