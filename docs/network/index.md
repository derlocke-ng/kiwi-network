# How the network works

A Kiwi Network makes one private network out of your own machines and devices, wherever they are. Your phone on a train opens the photos on
the PC at home as if you were sitting next to it, and nobody else can.

## Everything meets at one server

![A star: phone, laptop and the machines at two homes each keep one encrypted connection to the master, a rented server](../assets/pictures/network.svg)

The *master* is a small server that you rent. Every phone, laptop and machine opens one encrypted connection to it (WireGuard) and keeps it
open. The master passes on what one of them sends to another.

That has three consequences:

- **Only the master can be seen from the Internet**, and it answers only to devices that you have added. Your home stays closed.
- **It works from everywhere.** A machine can stand at home, at your parents' or in an office, behind any router.
- **Without the master, nothing reaches your home from outside.** Your machines keep running, and it can be
  [set up again](https://kiwi-network.eu/docs/server/kiwi-server/recovery/#the-master-is-lost) or have a second one beside it.

The machines at home are called *nodes*. They run your services. One of them can be the *gateway*: it takes along the things at home that cannot
run an app, such as a TV, and blocks advertising for all of them.

## Where your data goes

![Five examples: photos, a website with a full and with a split tunnel, the TV at home, and backups](../assets/pictures/data-flow.svg)

The green lines are encrypted connections of your VPN. The *way out* is yours to choose: the master's own connection, Riseup, or a VPN provider
where you have an account. [Which way to choose](https://kiwi-network.eu/docs/server/kiwi-server/network/#which-way-you-reach-the-internet).

Two machines in the same home do not need the master to talk to each other. They use your home network.

## Who may go where

Not everyone on your network may open everything. Each device belongs to a group, and the master lets through only what that group may reach:

| Group | For | May open |
|---|---|---|
| `devices` | your own devices | everything |
| `family` | the people of the house | every app, but not what controls the network |
| `guests` | visitors | the machines at home, but no other devices |
| `pentest` | someone who tests the network | nothing |

You change this with a few ticks: [Who may open what](https://kiwi-network.eu/docs/server/kiwi-server/network/#who-may-open-what).

## Names instead of numbers

![The master answers for names: your own, those of the Internet, and none for advertising](../assets/pictures/names.svg)

Every service has a name: the app, the machine, and your network's ending, as in `cloud.papaya.home`. The connection is encrypted with a
certificate from your network's own authority, so the browser shows a lock.

Machines are named after food by custom, not by rule: masters after fruit dishes (sorbet, crumble), nodes after fruits (papaya, lychee, lime).

## Your home, without an app on every device

There are two ways to take a whole home along:

- **A gateway.** One of your machines becomes the way out for the devices you choose, or for all of them.
- **Your router.** An OpenWrt router or a FritzBox can connect to the master itself.

[Routers](https://kiwi-network.eu/docs/server/kiwi-server/routers/) shows both.

## Go on

- [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/): from what to buy to the first backup.
- [Example setups](https://kiwi-network.eu/docs/server/kiwi-server/examples/): from one machine to two homes and linked networks.
- [The network in detail](https://kiwi-network.eu/docs/server/kiwi-server/network-reference/): addresses, DNS, MTU, VLANs and commands.
