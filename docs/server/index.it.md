# kiwi-server

kiwi-server crea una Kiwi Network e se ne prende cura. Installa le macchine, dà a ciascuna le sue
applicazioni e pensa agli aggiornamenti, ai backup e alla cifratura dei dischi.

**È la prima volta? Inizia da [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/).** La guida (in inglese) va da che cosa comprare fino al primo backup, con una
chiavetta USB e un telefono o un browser. Non servono né un computer Linux né un terminale.

- Repository: [derlocke-ng/kiwi-server](https://github.com/derlocke-ng/kiwi-server), GPL-3.0-or-later
- Ultima versione: <span data-release="kiwi-server">[GitHub](https://github.com/derlocke-ng/kiwi-server/releases/latest)</span>

## Quattro modi di usarlo { #ways }

| | |
|---|---|
| **Control page** | nel browser. Gira sulla tua macchina, a casa, e si apre attraverso la tua VPN |
| **Kiwi** | l'[app per Android](https://github.com/derlocke-ng/kiwi-app): la VPN, le tue applicazioni e la cura della rete |
| **Kiwi Server** | l'app desktop per Linux |
| `kiwi-server` | lo stesso in un terminale |

Tutti lavorano sulla stessa rete. Quando hai un control node, è lui a custodire le impostazioni e le chiavi della rete, e ogni modifica
passa da lì.

## Che cosa ti serve { #need }

Un piccolo server a noleggio con un indirizzo IPv4 pubblico, un PC a casa che possa restare acceso, una chiavetta USB e un posto per una
copia dei tuoi backup. Non serve un dominio. La guida indica le dimensioni.

## Che cosa fa { #does }

- **Installa** Fedora CoreOS, uCore, Debian e Armbian senza fare domande: da una chiavetta USB, via rete o presso il provider netcup.
- **Configura** le applicazioni che scegli: Nextcloud, Immich, Paperless, Vaultwarden, Forgejo, un server XMPP e altre, 37 moduli in tutto.
- **Aggiorna** le macchine e le riavvia solo nelle ore che permetti.
- **Fa il backup** ogni notte, cifrato e con una copia in un altro luogo, e verifica una volta alla settimana che un backup si possa ripristinare.
- **Riporta in funzione** una macchina persa con i suoi dati, anche quella che gestisce la tua rete.
- **Collega** la tua rete a un'altra Kiwi Network, un servizio alla volta.

## Da tenere a mente { #mind }

- **I supporti di installazione cancellano un disco.** Una macchina che si avvia da lì viene reinstallata senza domande. Metti un'etichetta sulle chiavette.
- **Conserva la recovery key su carta.** Senza di essa nessun backup della rete si apre, e nessuno può dartene un'altra.
- È un progetto giovane di un solo sviluppatore, senza una verifica indipendente. Funziona solo con IPv4 ed è in inglese.

## Per continuare { #more }

Il riferimento viene dall'ultima versione ed è in inglese:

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
