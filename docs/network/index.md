# How the network works

A Kiwi Network makes one private network out of your own machines and devices, wherever they are. Your phone on a train opens the photos on
the PC at home as if you were sitting next to it, and nobody else can.

[![The network as the control page draws it: the master sorbet on top, beside it a VPN provider and the Internet on one side and a linked network on the other; under it the machines at home, at your parents' and the devices on the road. Four numbered ways show where data goes](../assets/pictures/network.svg#only-light)](../assets/pictures/network.svg)
[![The same picture for the dark look](../assets/pictures/network-dark.svg#only-dark)](../assets/pictures/network-dark.svg)

## One server in the middle

The *master* is a small server that you rent, `sorbet` in the picture. Every phone, laptop and machine opens one encrypted VPN connection to
it (WireGuard) and keeps it open. There is no such connection between two of them: what the phone sends to papaya goes through the master
(①). The control page and Kiwi Server draw your own network in the same way.

- **Only the master can be seen from the Internet**, and it answers only to devices that you have added. Your home stays closed.
- **It works from everywhere.** A machine can stand at home, at your parents' or in an office, behind any router.
- **Without the master, nothing reaches your home from outside.** Your machines keep running, and it can be
  [set up again](https://kiwi-network.eu/docs/server/kiwi-server/recovery/#the-master-is-lost) or have a second one beside it.

## At home, the home network does the work

The machines at home are called *nodes*. They run your services. Two things stay inside the house:

- **What is at home talks directly** (③). The PC opens files on papaya over your cable or Wi-Fi, at full speed, and so do two nodes with each
  other. Nothing of it goes to the master.
- **One node can be the gateway** (②). It takes along the things that cannot run an app, such as a TV, and blocks advertising for them. You
  choose which devices use it, or let your router hand it to all of them: [Routers](https://kiwi-network.eu/docs/server/kiwi-server/routers/).

## The way to the Internet

A device on the VPN can send everything through the master (a *full tunnel*) or only what is for your network (a *split tunnel*). With a
full tunnel the Wi-Fi you sit in sees nothing of what you do.

From the master, the traffic can go on through a VPN provider where you have an account, or through Riseup. It then passes two VPNs in a
row, yours and theirs: the **double hop** (②). Websites see the provider's address, and the provider sees only your rented server, not you.
Without a provider, the traffic leaves from the master's own address:
[Which way to choose](https://kiwi-network.eu/docs/server/kiwi-server/network/#which-way-you-reach-the-internet).

## Who may go where

Each device belongs to a group, and the master lets through only what that group may reach:

| Group | For | May open |
|---|---|---|
| `devices` | your own devices | everything |
| `family` | the people of the house | every app, but not what controls the network |
| `guests` | visitors | the machines at home, but no other devices |
| `pentest` | someone who tests the network | nothing |

You change this with a few ticks: [Who may open what](https://kiwi-network.eu/docs/server/kiwi-server/network/#who-may-open-what).

## Names

Every service has a name: the app, the machine, and your network's ending, as in `cloud.papaya.home`. The master answers for these names, and
at home the gateway does. Both block advertising and tracking on the way. Connections are encrypted with a certificate from your network's
own authority.

Machines are named after food by custom: masters after fruit dishes (sorbet, crumble), nodes after fruits (papaya, lychee, lime).

## Linked networks

Two Kiwi networks can open single services to each other, as `kiwi2` in the picture: yours and a friend's. Each keeps its own master, and
nothing is open that was not ticked: [Link another network](https://kiwi-network.eu/docs/server/kiwi-server/network/#link-another-network).

## Go on

- [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/): from what to buy to the first backup.
- [Example setups](https://kiwi-network.eu/docs/server/kiwi-server/examples/): from one machine to two homes and linked networks.
- [The network in detail](https://kiwi-network.eu/docs/server/kiwi-server/network-reference/): addresses, DNS, MTU, VLANs and commands.
