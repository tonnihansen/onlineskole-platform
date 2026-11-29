# Onlineskolen – spil

Små klassespil til Onlineskolen, bygget på Supabase-projektet `onlineskole-platform`.

- `/` – elevernes indgang: skriv koden, og man sendes til det rigtige spil.
- `/yatzy/` – Yatzy og Maxi Yatzy i grupper. Lærer: `/laerer`.
- `/blackjack/` – Blackjack ved borde med computer-dealer. Lærer: `/laerer/blackjack`.

Siderne er rene statiske filer og kræver ingen build. Når den samlede Next.js-platform kommer, flyttes de ind i `public/`.
