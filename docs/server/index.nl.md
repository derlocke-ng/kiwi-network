# kiwi-server

kiwi-server zet een Kiwi Network op en zorgt ervoor. Het installeert de machines, geeft elke machine haar
apps en regelt updates, back-ups en versleutelde schijven.

**Nieuw hier? Begin met [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/).** De handleiding (in het Engels) loopt van wat je moet kopen tot de eerste back-up, met een
USB-stick en een telefoon of een browser. Je hebt geen Linux-computer en geen terminal nodig.

- Repository: [derlocke-ng/kiwi-server](https://github.com/derlocke-ng/kiwi-server), GPL-3.0-or-later
- Nieuwste versie: <span data-release="kiwi-server">[GitHub](https://github.com/derlocke-ng/kiwi-server/releases/latest)</span>

## Vier manieren om het te gebruiken { #ways }

| | |
|---|---|
| **Control page** | in de browser. Ze draait op je eigen machine thuis en opent via je VPN |
| **Kiwi** | de [Android-app](https://github.com/derlocke-ng/kiwi-app): de VPN, je apps en het onderhoud van het netwerk |
| **Kiwi Server** | de desktop-app voor Linux |
| `kiwi-server` | hetzelfde in een terminal |

Ze werken allemaal aan hetzelfde netwerk. Zodra je een control node hebt, bewaart die de instellingen en sleutels van het netwerk, en
loopt elke wijziging daarlangs.

## Wat je nodig hebt { #need }

Een kleine gehuurde server met een openbaar IPv4-adres, een pc thuis die aan mag blijven, een USB-stick en een plek voor een kopie van
je back-ups. Een domein is niet nodig. In de handleiding staan de groottes.

## Wat het doet { #does }

- **Installeert** Fedora CoreOS, uCore, Debian en Armbian zonder vragen: vanaf een USB-stick, via het netwerk of bij hostingprovider netcup.
- **Richt** de apps **in** die je kiest: Nextcloud, Immich, Paperless, Vaultwarden, Forgejo, een XMPP-server en andere, in totaal 37 modules.
- **Werkt** de machines **bij** en herstart ze alleen in de uren die jij toestaat.
- **Maakt** elke nacht een versleutelde **back-up**, met een kopie op een andere plek, en test één keer per week of een back-up te herstellen is.
- **Haalt** een verloren machine met haar gegevens **terug**, ook de machine waarop je netwerk draait.
- **Verbindt** je netwerk met een ander Kiwi Network, dienst voor dienst.

## Om te onthouden { #mind }

- **Installatiemedia wissen een schijf.** Een machine die ervan opstart, wordt zonder vraag opnieuw geïnstalleerd. Zet een label op je sticks.
- **Bewaar de recovery key op papier.** Zonder die sleutel gaat geen enkele netwerkback-up open, en niemand kan je een nieuwe geven.
- Het is een jong project van één ontwikkelaar, zonder onafhankelijke controle. Het werkt alleen met IPv4 en is in het Engels.

## Verder lezen { #more }

De naslag komt uit de nieuwste versie en is in het Engels:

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
