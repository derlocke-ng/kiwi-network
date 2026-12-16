# kiwi-server

kiwi-server met en place un Kiwi Network et s'en occupe. Il installe les machines, donne à chacune ses
applications, et se charge des mises à jour, des sauvegardes et du chiffrement des disques.

**Vous débutez ? Commencez par [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/).** Ce guide (en anglais) va de ce qu'il faut acheter jusqu'à la première sauvegarde, avec une
clé USB et un téléphone ou un navigateur. Ni ordinateur Linux ni terminal ne sont nécessaires.

- Dépôt: [derlocke-ng/kiwi-server](https://github.com/derlocke-ng/kiwi-server), GPL-3.0-or-later
- Dernière version: <span data-release="kiwi-server">[GitHub](https://github.com/derlocke-ng/kiwi-server/releases/latest)</span>

## Quatre façons de l'utiliser { #ways }

| | |
|---|---|
| **Control page** | dans le navigateur. Elle tourne sur votre propre machine, chez vous, et s'ouvre par votre VPN |
| **Kiwi** | l'[application Android](https://github.com/derlocke-ng/kiwi-app) : le VPN, vos applications et l'entretien du réseau |
| **Kiwi Server** | l'application de bureau pour Linux |
| `kiwi-server` | la même chose dans un terminal |

Toutes travaillent sur le même réseau. Dès que vous avez un control node, il garde les réglages et les clés du réseau, et chaque
modification passe par lui.

## Ce qu'il vous faut { #need }

Un petit serveur loué avec une adresse IPv4 publique, un PC à la maison qui peut rester allumé, une clé USB, et un endroit pour une
copie de vos sauvegardes. Aucun nom de domaine n'est nécessaire. Le guide donne les tailles.

## Ce qu'il fait { #does }

- **Installe** Fedora CoreOS, uCore, Debian et Armbian sans poser de questions : depuis une clé USB, par le réseau ou chez l'hébergeur netcup.
- **Met en place** les applications que vous choisissez : Nextcloud, Immich, Paperless, Vaultwarden, Forgejo, un serveur XMPP et d'autres, 37 modules en tout.
- **Met à jour** les machines et ne les redémarre qu'aux heures que vous autorisez.
- **Sauvegarde** chaque nuit, avec chiffrement et une copie ailleurs, et vérifie une fois par semaine qu'une sauvegarde peut être restaurée.
- **Remplace** une machine perdue et lui rend ses données, y compris celle qui fait tourner votre réseau.
- **Relie** votre réseau à un autre Kiwi Network, service par service.

## Points à garder en tête { #mind }

- **Les supports d'installation effacent un disque.** Une machine qui démarre dessus est réinstallée sans question. Étiquetez vos clés.
- **Gardez la recovery key sur papier.** Sans elle, aucune sauvegarde du réseau ne s'ouvre, et personne ne peut vous en donner une autre.
- C'est un projet jeune, d'un seul développeur, sans audit indépendant. Il fonctionne en IPv4 uniquement, et il est en anglais.

## Pour aller plus loin { #more }

La référence vient de la dernière version et est en anglais :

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
