# Onlineskolen – spil

Små klassespil til Onlineskolen, bygget på Supabase-projektet `onlineskole-platform`.

- `/` – elevernes indgang: skriv koden, og man sendes til det rigtige spil.
- `/laerer` – lærerforside: vælg Yatzy, Blackjack eller Pakkeleg.
- `/yatzy/` – Yatzy og Maxi Yatzy i grupper. Lærer: `/laerer/yatzy`.
- `/blackjack/` – Blackjack ved borde med computer-dealer. Lærer: `/laerer/blackjack`.
- `/pakkeleg/` – Pakkeleg med terninger på tur, donationsrunde og udpakning. Lærer: `/laerer/pakkeleg`. Lærerens browser styrer spillet; eleverne forbindes via Realtime-kanalen `pakkeleg-<kode>`. Gavebilleder ligger i Storage-bucket `pakkeleg`. Test alene på `/pakkeleg/?demo`.

Siderne er rene statiske filer og kræver ingen build. Når den samlede Next.js-platform kommer, flyttes de ind i `public/`.
