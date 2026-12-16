# kiwi-server

kiwi-server tworzy Kiwi Network i o nią dba. Instaluje maszyny, daje każdej jej aplikacje oraz
pilnuje aktualizacji, kopii zapasowych i szyfrowania dysków.

**Pierwszy raz tutaj? Zacznij od [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/).** Przewodnik (po angielsku) prowadzi od zakupów do pierwszej kopii zapasowej, z
pendrive'em i telefonem albo przeglądarką. Nie potrzebujesz komputera z Linuksem ani terminala.

- Repozytorium: [derlocke-ng/kiwi-server](https://github.com/derlocke-ng/kiwi-server), GPL-3.0-or-later
- Najnowsze wydanie: <span data-release="kiwi-server">[GitHub](https://github.com/derlocke-ng/kiwi-server/releases/latest)</span>

## Cztery sposoby użycia { #ways }

| | |
|---|---|
| **Control page** | w przeglądarce. Działa na twojej własnej maszynie w domu i otwiera się przez twój VPN |
| **Kiwi** | [aplikacja na Androida](https://github.com/derlocke-ng/kiwi-app): VPN, twoje aplikacje i opieka nad siecią |
| **Kiwi Server** | aplikacja na pulpit dla Linuksa |
| `kiwi-server` | to samo w terminalu |

Wszystkie pracują na tej samej sieci. Gdy masz control node, to on przechowuje ustawienia i klucze sieci, a każda zmiana przechodzi
przez niego.

## Czego potrzebujesz { #need }

Małego wynajętego serwera z publicznym adresem IPv4, komputera w domu, który może być stale włączony, pendrive'a i miejsca na kopię twoich
kopii zapasowych. Domena nie jest potrzebna. Rozmiary podaje przewodnik.

## Co robi { #does }

- **Instaluje** Fedora CoreOS, uCore, Debiana i Armbiana bez pytań: z pendrive'a, przez sieć albo u dostawcy netcup.
- **Konfiguruje** wybrane aplikacje: Nextcloud, Immich, Paperless, Vaultwarden, Forgejo, serwer XMPP i inne, razem 37 modułów.
- **Aktualizuje** maszyny i uruchamia je ponownie tylko w godzinach, na które pozwalasz.
- **Robi kopię zapasową** co noc, zaszyfrowaną, z kopią w innym miejscu, i raz w tygodniu sprawdza, czy da się ją odtworzyć.
- **Przywraca** utraconą maszynę razem z jej danymi, także tę, na której działa twoja sieć.
- **Łączy** twoją sieć z inną Kiwi Network, usługa po usłudze.

## O czym pamiętać { #mind }

- **Nośniki instalacyjne kasują dysk.** Maszyna uruchomiona z takiego nośnika zostanie zainstalowana od nowa bez pytania. Opisz swoje pendrive'y.
- **Trzymaj recovery key na papierze.** Bez niego nie otworzy się żadna kopia zapasowa sieci i nikt nie da ci nowego.
- To młody projekt jednego programisty, bez niezależnego audytu. Działa tylko z IPv4 i jest po angielsku.

## Czytaj dalej { #more }

Dokumentacja szczegółowa pochodzi z najnowszego wydania i jest po angielsku:

[Getting started](https://kiwi-network.eu/docs/server/kiwi-server/getting-started/) ·
[Machines](https://kiwi-network.eu/docs/server/kiwi-server/machines/) ·
[Roles and modules](https://kiwi-network.eu/docs/server/kiwi-server/roles/) ·
[Network](https://kiwi-network.eu/docs/server/kiwi-server/network/) ·
[Backups](https://kiwi-network.eu/docs/server/kiwi-server/backups/) ·
[Recovery](https://kiwi-network.eu/docs/server/kiwi-server/recovery/) ·
[Security](https://kiwi-network.eu/docs/server/kiwi-server/security/) ·
[Control node](https://kiwi-network.eu/docs/server/kiwi-server/control/) ·
[Kiwi Server](https://kiwi-network.eu/docs/server/kiwi-server/gui/) ·
[The fleet file](https://kiwi-network.eu/docs/server/kiwi-server/fleet/)
