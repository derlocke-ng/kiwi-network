# Repository’s en status

Op deze pagina staan alle repository’s van het project Kiwi Network: wat erin
zit, wat de nieuwste release is en welke licentie ervoor geldt. Onderaan staat
wat er voor zover bekend nog ontbreekt of niet is getest.

Alle repository’s staan op
[github.com/derlocke-ng](https://github.com/derlocke-ng). Een repository geldt
als uitgebracht zodra hij een versietag heeft, want kiwi-updater installeert
versietags.

## Het netwerk { #the-network }

| Repository | Wat het is | Release | Catalogus | Licentie |
|---|---|---|---|---|
| [kiwi-server](https://github.com/derlocke-ng/kiwi-server) | bouwt en beheert het netwerk: maakt van het fleetbestand installatie-ISO’s en past via SSH op elke machine de bijbehorende rol toe | <span data-release="kiwi-server">v…</span> | ja | GPL-3.0+ |
| [kiwi-modules](https://github.com/derlocke-ng/kiwi-modules) | de 37 modules en het programma dat van één machinebestand een stackbundel genereert | <span data-release="kiwi-modules">v…</span> | nee | GPL-3.0+ |
| [kiwi-stack](https://github.com/derlocke-ng/kiwi-stack) | het deel dat op de machine zelf draait: het zet een bundel op de machine en houdt die in de lucht | <span data-release="kiwi-stack">v…</span> | nee | GPL-3.0+ |
| [kiwi-app](https://github.com/derlocke-ng/kiwi-app) | de Android-app: de VPN, je apps en het onderhoud van het netwerk | <span data-release="kiwi-app">v…</span> | nee | GPL-3.0+ |
| [mullvad-socks5](https://github.com/derlocke-ng/mullvad-socks5) | lijsten en DNS-records van de SOCKS5-proxy’s van Mullvad, elke 6 uur opnieuw opgebouwd | de branch `list` | nee | MIT (README) |

## Mensen { #people }

| Repository | Wat het is | Release | Licentie |
|---|---|---|---|
| [kiwi-framework](https://github.com/derlocke-ng/kiwi-framework) | het framework waarmee gefedereerde communityhubs op nostr worden gebouwd | <span data-release="kiwi-framework">v…</span> | GPL-3.0+ |
| [Armory](https://github.com/derlocke-ng/armory) | de eerste hub die met kiwi-framework is gebouwd, met tien peer-to-peer-webtools ([live](https://derlocke-ng.github.io/armory/)) | volgt `main` (0.1.0) | GPL-3.0+ |
| [kiwi-web-catalog](https://github.com/derlocke-ng/kiwi-web-catalog) | een catalogus van hubs en hun apps | (een lijst) | CC0 (README) |

## De desktop { #the-desktop }

| Repository | Wat het is | Release | Catalogus | Licentie |
|---|---|---|---|---|
| [kiwi-updater](https://github.com/derlocke-ng/kiwi-updater) | installeert apps uit git-catalogi en werkt ze bij | <span data-release="kiwi-updater">v…</span> | ja | GPL-3.0+ |
| [kiwi-catalog](https://github.com/derlocke-ng/kiwi-catalog) | de catalogus met Kiwi-apps | (een lijst) | n.v.t. | niet vermeld |
| [ensconce](https://github.com/derlocke-ng/ensconce) | richt Bluefin-DX in nadat het is geïnstalleerd | <span data-release="ensconce">v…</span> | ja | GPL-3.0+ |
| [kiwi-killswitch](https://github.com/derlocke-ng/kiwi-killswitch) | een VPN-killswitch voor GNOME die fail-closed werkt: valt de VPN-verbinding weg, dan wordt het verkeer geblokkeerd | <span data-release="kiwi-killswitch">v…</span> | ja | GPL-3.0+ |
| [kiwi-proxy](https://github.com/derlocke-ng/kiwi-proxy) | SOCKS5- en VPN-exits in rootless Podman, elk afgesloten in een container die als enige route die verbinding heeft | <span data-release="kiwi-proxy">v…</span> | ja | GPL-3.0+ |
| [kiwi-custodia](https://github.com/derlocke-ng/kiwi-custodia) | boxen (Linux-distributies in containers) waarvan het verkeer alleen via een exit van kiwi-proxy op internet kan komen | <span data-release="kiwi-custodia">v…</span> | ja | GPL-3.0+ |
| [kiwi-fox](https://github.com/derlocke-ng/kiwi-fox) | gescheiden browseridentiteiten die via exits van kiwi-proxy verbinding maken | <span data-release="kiwi-fox">v…</span> | ja | GPL-3.0+ |
| [kiwi-plugin-tor](https://github.com/derlocke-ng/kiwi-plugin-tor) | provider voor kiwi-proxy: Tor | <span data-release="kiwi-plugin-tor">v…</span> | ja | GPL-3.0+ |
| [kiwi-plugin-vpn](https://github.com/derlocke-ng/kiwi-plugin-vpn) | provider voor kiwi-proxy: een VPN via gluetun | <span data-release="kiwi-plugin-vpn">v…</span> | ja | GPL-3.0+ |
| [kiwi-plugin-9proxy](https://github.com/derlocke-ng/kiwi-plugin-9proxy) | provider voor kiwi-proxy: 9proxy | <span data-release="kiwi-plugin-9proxy">v…</span> | ja | GPL-3.0+ |
| [kiwi-plugin-myst](https://github.com/derlocke-ng/kiwi-plugin-myst) | provider voor kiwi-proxy: Mysterium | <span data-release="kiwi-plugin-myst">v…</span> | ja | GPL-3.0+ |
| [gnome-monitor](https://github.com/derlocke-ng/gnome-monitor) | schermindelingen voor GNOME | <span data-release="gnome-monitor">v…</span> | ja | GPL-3.0+ |
| [syncman](https://github.com/derlocke-ng/syncman) | synchroniseert mappen in twee richtingen, als systemd-services voor je eigen gebruiker | <span data-release="syncman">v…</span> | ja | GPL-3.0+ |
| [kiwi-cli-tools-desktop](https://github.com/derlocke-ng/kiwi-cli-tools-desktop) | `pweb`, `select-server`, `tethering`, `torlink` | <span data-release="kiwi-cli-tools-desktop">v…</span> | ja | GPL-3.0+ |
| [kiwi-gen](https://github.com/derlocke-ng/kiwi-gen) | maakt offline in de browser SSH- en TLS-sleutels en certificaten aan ([live](https://derlocke-ng.github.io/kiwi-gen/)) | webpagina | nee | MIT |
| [kiwi-icons](https://github.com/derlocke-ng/kiwi-icons) | de iconen van de apps ([voorbeeld](https://derlocke-ng.github.io/kiwi-icons/)) | geen tags | nee | niet vermeld |
| [kiwi-network](https://github.com/derlocke-ng/kiwi-network) | deze website en documentatie | n.v.t. | n.v.t. | GPL-3.0-or-later, CC BY-SA 4.0 |

## Bekende hiaten { #known-gaps }

Deze hiaten noemen de repository’s zelf:

- **kiwi-server**: niemand buiten het project heeft het gecontroleerd. Alles werkt alleen met IPv4, de pagina en de apps zijn er alleen in het Engels, en
  gehuurde servers zijn alleen bij netcup via de API van de provider te installeren. De handleiding voor een eerste netwerk is van begin tot eind doorlopen op
  virtuele machines, nog niet op echte hardware.
- **kiwi-framework**: een aantal onderdelen moet nog komen, namelijk het blog,
  goedkeuringen bij de moderatie, het volgen van spaces die een hub niet
  meelevert, en signers voor NIP-07 en NIP-46.
- **kiwi-updater**: een gehost register van vertrouwde catalogi is gepland. De
  releasetags van de andere apps zijn nog niet ondertekend. Daarom vraagt het
  deel van kiwi-killswitch dat als root draait om een wachtwoord wanneer het
  wordt bijgewerkt.
- **kiwi-proxy**: de module voor kiwi-server heeft nog niet op een
  machine gedraaid. Exits verwerken alleen TCP en IPv4. De VPN-module bevat per
  machine maar één configuratie.
- **Providermodules**: de modules voor VPN en 9proxy zijn nog niet van begin
  tot eind gevalideerd met een echt account. De module voor Mysterium is dat
  wel, op 7 november 2026.
- **kiwi-custodia**: sommige onderdelen moeten nog op een echte machine worden
  gemeten, namelijk tun2socks in een rootless gateway, en andere compositors dan GNOME.
- **Licenties**: kiwi-icons, kiwi-catalog en mullvad-socks5 hebben geen LICENSE-bestand.
