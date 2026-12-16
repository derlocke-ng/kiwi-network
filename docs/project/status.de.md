# Repositories & Status

Diese Seite führt jedes Repository des Projekts Kiwi Network auf: was es ist,
sein aktuelles Release und seine Lizenz. Am Ende steht, was bekanntermaßen noch
fehlt oder noch nicht getestet ist.

Alle Repositories liegen unter
[github.com/derlocke-ng](https://github.com/derlocke-ng). Als veröffentlicht
gilt ein Repository, sobald es ein Versions-Tag hat, denn kiwi-updater
installiert immer den Stand eines Versions-Tags.

## Das Netzwerk { #the-network }

| Repository | Was es ist | Release | Katalog | Lizenz |
|---|---|---|---|---|
| [kiwi-server](https://github.com/derlocke-ng/kiwi-server) | baut und betreibt das Netzwerk: macht aus der Fleet-Datei Installations-ISOs und richtet jede Maschine per SSH für ihre Rolle ein | <span data-release="kiwi-server">v…</span> | ja | GPL-3.0+ |
| [kiwi-modules](https://github.com/derlocke-ng/kiwi-modules) | die 37 Module und ihr Renderer, der aus einer Maschinendatei ein Stack-Bundle erzeugt | <span data-release="kiwi-modules">v…</span> | nein | GPL-3.0+ |
| [kiwi-stack](https://github.com/derlocke-ng/kiwi-stack) | der Teil, der auf der Maschine läuft: bringt ein Bundle auf die Maschine und hält es am Laufen | <span data-release="kiwi-stack">v…</span> | nein | GPL-3.0+ |
| [kiwi-app](https://github.com/derlocke-ng/kiwi-app) | die Android-App: das VPN, deine Apps und die Pflege des Netzwerks | <span data-release="kiwi-app">v…</span> | nein | GPL-3.0+ |
| [mullvad-socks5](https://github.com/derlocke-ng/mullvad-socks5) | Listen und DNS-Einträge der SOCKS5-Proxys von Mullvad, alle 6 Stunden neu erstellt | der Branch `list` | nein | MIT (README) |

## Hubs { #people }

| Repository | Was es ist | Release | Lizenz |
|---|---|---|---|
| [kiwi-framework](https://github.com/derlocke-ng/kiwi-framework) | das Framework, mit dem föderierte Community-Hubs auf nostr gebaut werden | <span data-release="kiwi-framework">v…</span> | GPL-3.0+ |
| [Armory](https://github.com/derlocke-ng/armory) | der erste Hub, der mit kiwi-framework gebaut wurde, mit zehn Peer-to-Peer-Werkzeugen im Browser ([live](https://derlocke-ng.github.io/armory/)) | folgt `main` (0.1.0) | GPL-3.0+ |
| [kiwi-web-catalog](https://github.com/derlocke-ng/kiwi-web-catalog) | ein Katalog von Hubs und ihren Apps | (eine Liste) | CC0 (README) |

## Der Desktop { #the-desktop }

| Repository | Was es ist | Release | Katalog | Lizenz |
|---|---|---|---|---|
| [kiwi-updater](https://github.com/derlocke-ng/kiwi-updater) | installiert und aktualisiert Apps aus git-Katalogen | <span data-release="kiwi-updater">v…</span> | ja | GPL-3.0+ |
| [kiwi-catalog](https://github.com/derlocke-ng/kiwi-catalog) | der App-Katalog von Kiwi | (eine Liste) | – | keine angegeben |
| [ensconce](https://github.com/derlocke-ng/ensconce) | richtet Bluefin-DX nach der Installation ein | <span data-release="ensconce">v…</span> | ja | GPL-3.0+ |
| [kiwi-killswitch](https://github.com/derlocke-ng/kiwi-killswitch) | ein VPN-Kill-Switch für GNOME, der fail-closed ist: Bricht die VPN-Verbindung ab, wird der Verkehr gesperrt | <span data-release="kiwi-killswitch">v…</span> | ja | GPL-3.0+ |
| [kiwi-proxy](https://github.com/derlocke-ng/kiwi-proxy) | SOCKS5- und VPN-Exits in rootless Podman, jeder in einem eigenen abgeschotteten Container, dessen einzige Route diese Verbindung ist | <span data-release="kiwi-proxy">v…</span> | ja | GPL-3.0+ |
| [kiwi-custodia](https://github.com/derlocke-ng/kiwi-custodia) | Distro-Boxen (Linux-Distributionen in Containern), deren Verkehr nur über einen Exit von kiwi-proxy ins Internet gelangt | <span data-release="kiwi-custodia">v…</span> | ja | GPL-3.0+ |
| [kiwi-fox](https://github.com/derlocke-ng/kiwi-fox) | getrennte Browser-Identitäten, die sich über Exits von kiwi-proxy verbinden | <span data-release="kiwi-fox">v…</span> | ja | GPL-3.0+ |
| [kiwi-plugin-tor](https://github.com/derlocke-ng/kiwi-plugin-tor) | Provider für kiwi-proxy: Tor | <span data-release="kiwi-plugin-tor">v…</span> | ja | GPL-3.0+ |
| [kiwi-plugin-vpn](https://github.com/derlocke-ng/kiwi-plugin-vpn) | Provider für kiwi-proxy: ein VPN über gluetun | <span data-release="kiwi-plugin-vpn">v…</span> | ja | GPL-3.0+ |
| [kiwi-plugin-9proxy](https://github.com/derlocke-ng/kiwi-plugin-9proxy) | Provider für kiwi-proxy: 9proxy | <span data-release="kiwi-plugin-9proxy">v…</span> | ja | GPL-3.0+ |
| [kiwi-plugin-myst](https://github.com/derlocke-ng/kiwi-plugin-myst) | Provider für kiwi-proxy: Mysterium | <span data-release="kiwi-plugin-myst">v…</span> | ja | GPL-3.0+ |
| [gnome-monitor](https://github.com/derlocke-ng/gnome-monitor) | Bildschirmanordnungen für GNOME | <span data-release="gnome-monitor">v…</span> | ja | GPL-3.0+ |
| [syncman](https://github.com/derlocke-ng/syncman) | Ordner-Synchronisation in beide Richtungen, als systemd-Benutzerdienste | <span data-release="syncman">v…</span> | ja | GPL-3.0+ |
| [kiwi-cli-tools-desktop](https://github.com/derlocke-ng/kiwi-cli-tools-desktop) | `pweb`, `select-server`, `tethering`, `torlink` | <span data-release="kiwi-cli-tools-desktop">v…</span> | ja | GPL-3.0+ |
| [kiwi-gen](https://github.com/derlocke-ng/kiwi-gen) | erzeugt SSH- und TLS-Schlüssel und -Zertifikate offline im Browser ([live](https://derlocke-ng.github.io/kiwi-gen/)) | Webseite | nein | MIT |
| [kiwi-icons](https://github.com/derlocke-ng/kiwi-icons) | die App-Icons ([Vorschau](https://derlocke-ng.github.io/kiwi-icons/)) | keine Tags | nein | keine angegeben |
| [kiwi-network](https://github.com/derlocke-ng/kiwi-network) | diese Website und Dokumentation | – | – | GPL-3.0-or-later, CC BY-SA 4.0 |

## Bekannte Lücken { #known-gaps }

Diese Lücken nennen die Repositories selbst:

- **kiwi-server**: Niemand außerhalb des Projekts hat es geprüft. Alles läuft nur mit IPv4, die Seite und die Apps gibt es nur auf Englisch, und
  gemietete Server lassen sich nur bei netcup über die API des Hosters installieren. Die Anleitung für ein erstes Netzwerk wurde von Anfang bis Ende
  auf virtuellen Maschinen durchgespielt, noch nicht auf echter Hardware.
- **kiwi-framework**: Mehrere Teile stehen noch aus, nämlich der Blog, Freigaben
  durch die Moderation, das Folgen von Spaces, die ein Hub nicht mitbringt, und
  Signer nach NIP-07/NIP-46.
- **kiwi-updater**: Ein gehostetes Verzeichnis vertrauenswürdiger Kataloge ist
  geplant. Die Release-Tags der anderen Apps sind noch nicht signiert. Deshalb
  fragt der Teil von kiwi-killswitch, der als root läuft, bei einem Update nach
  einem Passwort.
- **kiwi-proxy**: Sein Modul für kiwi-server ist noch auf keiner Maschine
  gelaufen. Exits übertragen nur TCP und IPv4. Das VPN-Modul nimmt pro Maschine
  eine einzige Konfiguration auf.
- **Provider-Module**: Die Module für VPN und 9proxy wurden noch nicht
  durchgängig mit einem echten Konto geprüft. Das Modul für Mysterium wurde
  am 7. November 2026 geprüft.
- **kiwi-custodia**: Einige Teile müssen noch auf einer echten Maschine
  nachgemessen werden, nämlich tun2socks in einem Rootless-Gateway und andere
  Compositors als GNOME.
- **Lizenzen**: kiwi-icons, kiwi-catalog und mullvad-socks5 haben keine LICENSE-Datei.
