# kiwi-server

kiwi-server richtet ein Kiwi Network ein und kümmert sich darum. Es installiert die Maschinen, gibt jeder ihre
Apps und sorgt für Updates, Backups und verschlüsselte Festplatten.

**Neu hier? Fang an mit [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/).** Die Anleitung (auf Englisch) führt vom Einkauf bis zum ersten Backup, mit einem
USB-Stick und einem Handy oder Browser. Du brauchst keinen Linux-Computer und kein Terminal.

- Repository: [derlocke-ng/kiwi-server](https://github.com/derlocke-ng/kiwi-server), GPL-3.0-or-later
- Neueste Version: <span data-release="kiwi-server">[GitHub](https://github.com/derlocke-ng/kiwi-server/releases/latest)</span>

## Vier Wege, es zu benutzen { #ways }

| | |
|---|---|
| **Control page** | im Browser. Sie läuft auf deiner eigenen Maschine zu Hause und öffnet sich über dein VPN |
| **Kiwi** | die [Android-App](https://github.com/derlocke-ng/kiwi-app): das VPN, deine Apps und die Pflege des Netzwerks |
| **Kiwi Server** | die Desktop-App für Linux |
| `kiwi-server` | dasselbe im Terminal |

Alle arbeiten am selben Netzwerk. Sobald du einen Control Node hast, bewahrt er die Einstellungen und Schlüssel des Netzwerks auf, und
jede Änderung geht über ihn.

## Was du brauchst { #need }

Einen kleinen gemieteten Server mit öffentlicher IPv4-Adresse, einen PC zu Hause, der anbleiben darf, einen USB-Stick und einen Ort
für eine Kopie deiner Backups. Eine Domain brauchst du nicht. Die Größen stehen in der Anleitung.

## Was es tut { #does }

- **Installiert** Fedora CoreOS, uCore, Debian und Armbian ohne Rückfragen: vom USB-Stick, über das Netzwerk oder beim Hoster netcup.
- **Richtet** die Apps **ein**, die du auswählst: Nextcloud, Immich, Paperless, Vaultwarden, Forgejo, einen XMPP-Server und andere, insgesamt 37 Module.
- **Aktualisiert** die Maschinen und startet sie nur in den Stunden neu, die du erlaubst.
- **Sichert** jede Nacht verschlüsselt, mit einer Kopie an einem anderen Ort, und prüft einmal pro Woche, ob sich ein Backup wiederherstellen lässt.
- **Bringt** eine verlorene Maschine mit ihren Daten **zurück**, auch die, auf der dein Netzwerk läuft.
- **Verbindet** dein Netzwerk mit einem anderen Kiwi Network, Dienst für Dienst.

## Worauf du achten solltest { #mind }

- **Installationsmedien löschen eine Festplatte.** Eine Maschine, die davon startet, wird ohne Rückfrage neu installiert. Beschrifte deine Sticks.
- **Bewahre den Recovery Key auf Papier auf.** Ohne ihn öffnet sich kein Netzwerk-Backup, und niemand kann dir einen neuen geben.
- Es ist ein junges Projekt eines einzelnen Entwicklers und wurde nicht unabhängig geprüft. Es arbeitet nur mit IPv4, und es ist auf Englisch.

## Weiterlesen { #more }

Die Referenz kommt aus der neuesten Version und ist auf Englisch:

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
