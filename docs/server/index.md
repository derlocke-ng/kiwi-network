# kiwi-server

kiwi-server sets up and looks after a Kiwi Network. It installs the machines, gives each one
its apps, and keeps them updated, backed up and encrypted.

**New here? Start with [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/).** It leads you from what to buy to the first backup, with a
USB stick and a phone or a browser. You need no Linux computer and no terminal.

- Repository: [derlocke-ng/kiwi-server](https://github.com/derlocke-ng/kiwi-server), GPL-3.0-or-later
- Latest release: <span data-release="kiwi-server">[GitHub](https://github.com/derlocke-ng/kiwi-server/releases/latest)</span>

## Four ways to use it { #ways }

| | |
|---|---|
| **Control page** | in the browser. It runs on your own machine at home and opens on your VPN |
| **Kiwi** | the [Android app](https://github.com/derlocke-ng/kiwi-app): the VPN, your apps and the care of the network |
| **Kiwi Server** | the desktop app for Linux |
| `kiwi-server` | the same in a terminal |

They all work on the same network. Once you have a control node, it keeps the network's settings and keys, and every change goes
through it.

## What you need { #need }

A small rented server with a public IPv4 address, a PC at home that may stay on, a USB stick, and a place for a copy of your
backups. You need no domain. The guide has the sizes.

## What it does { #does }

- **Installs** Fedora CoreOS, uCore, Debian and Armbian without questions, from a USB stick, over the network or at the hosting provider netcup.
- **Sets up** the apps you choose: Nextcloud, Immich, Paperless, Vaultwarden, Forgejo, an XMPP server and others, 37 modules in all.
- **Updates** the machines, and restarts them only in the hours you allow.
- **Backs up** every night, encrypted, with a copy at another place, and tests once a week whether a backup can be restored.
- **Brings back** a lost machine with its data, the one that runs your network included.
- **Links** your network to another Kiwi network, one service at a time.

## Keep in mind { #mind }

- **Install media wipe a disk.** A machine that starts from its install media is installed anew without a question. Label your sticks.
- **Keep the recovery key on paper.** Without it no network backup opens, and nobody can give you another one.
- It is a young project by one developer and was not audited independently. It works with IPv4 only, and it is in English.

## Read on { #more }

The reference comes from the newest release and is in English:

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
