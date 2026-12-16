# How the network works

A Kiwi Network joins the sites, servers and devices of an organisation in one private network that you run yourself. Staff reach the file
server from a branch office or a hotel as they do at their desk, and nobody else reaches it at all. The same software runs an office of
five people, several sites, or a household.

[![An organisation's network as the control page draws it: the master sorbet in the middle with its standby master, a VPN provider and the Internet beside it; above it remote staff, a branch office, an offsite location and a partner's linked network; below it the head office with five machines on one local network. Six numbered ways show where data goes](../assets/pictures/network.svg#only-light)](../assets/pictures/network.svg)
[![The same picture for the dark look](../assets/pictures/network-dark.svg#only-dark)](../assets/pictures/network-dark.svg)

The picture shows a head office, a branch office, an offsite location and staff on the road. The control page and Kiwi Server draw your own
network in the same way.

## One server in the middle

The *master* is a small rented server, `sorbet` in the picture. Every machine and every device opens one encrypted VPN connection to it
(WireGuard) and keeps it open. There is no such connection between two of them: what a laptop sends to the file server goes through the
master (①), and so does the traffic between two sites (⑤).

- **Only the master can be reached from the Internet**, and it answers only to devices that you have added. No site needs an open port in
  its firewall.
- **A site can be anywhere**, behind any router and any provider's line.
- **A standby master** on a second server takes over within minutes when the master fails, and hands back when it returns. While both are
  away, each site keeps working inside its own building.

## Each site keeps its own traffic

Machines at one site talk to each other directly, over the local network. Files opened from a workstation and the backup of every night (②)
never leave the building, and run at the speed of your own cables.

One machine at each site is the *gateway*. Workstations, printers and phones use it without any software of their own: it answers for the
network's names, blocks advertising and tracking, and leads into the VPN. A part of the local network, such as a guest Wi-Fi, can be a group
of its own that reaches none of your services.

## Backups, onsite and offsite

Every machine with data backs up every night, encrypted before the data leaves it:

- **onsite**, to a backup server in the same building (②), for a fast restore;
- **offsite**, to a second backup server at another location (③), or to storage that you rent, for the day the building is gone.

A machine can add to its backups but cannot delete them, so an intruder cannot destroy them. Each machine can test every week whether a
backup can be restored; new networks do. For a service that must not be away for long, a second machine keeps its data current as a *warm standby* (`fig`):
[Backups](https://kiwi-network.eu/docs/server/kiwi-server/backups/).

## The way to the Internet

A device on the VPN sends everything through the master (a *full tunnel*) or only what is for your network (a *split tunnel*). With a full
tunnel, a hotel's or a guest's Wi-Fi sees nothing of what your staff do.

From the master, the traffic can go on through a VPN provider. It then passes two VPNs in a row, yours and the provider's: the **double
hop** (④). Websites see the provider's address, and the provider sees only your rented server. Without a provider, the traffic leaves from
the master's own address: [Which way to choose](https://kiwi-network.eu/docs/server/kiwi-server/network/#which-way-you-reach-the-internet).

## Who may reach what

Every device belongs to a group, and the master lets through only what its group may reach. A new network has five groups: for the
administrators' devices, for everyone who uses the apps, for guests, for a router that brings a whole site, and for security testers. You
add your own, for example for accounting or for contractors, and tick for each one the machines or the single services it may open: [Who may open what](https://kiwi-network.eu/docs/server/kiwi-server/network/#who-may-open-what).

People log in to the services with one account each, with a second factor if you require it:
[Accounts for people](https://kiwi-network.eu/docs/server/kiwi-server/accounts/).

## A partner's network

Two organisations that each run a Kiwi Network can link them (⑥). Each keeps its own master, its own keys and its own administrators. The
other side reaches only the services that you ticked, as `kiwi2` reaches one service on `papaya` in the picture:
[Link another network](https://kiwi-network.eu/docs/server/kiwi-server/network/#link-another-network).

## Names and certificates

Every service has a name, such as `cloud.papaya.home`, with your own ending in place of `home`. The network answers for these names itself,
and every connection is encrypted with a certificate from the network's own authority.

## Looking after it

One machine, the *control node* (`quince`), watches all the others. It installs updates in the hours you allow, tells you when something
is wrong, and unlocks the encrypted disks of the other machines when they restart. You look after everything on one page:
[The control page](https://kiwi-network.eu/docs/server/kiwi-server/control/).

## Go on

- [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/): from the first server to the first backup.
- [Example setups](https://kiwi-network.eu/docs/server/kiwi-server/examples/): from one machine to several sites and linked networks.
- [Security](https://kiwi-network.eu/docs/server/kiwi-server/security/): what protects the network, and where the limits are.
- [The network in detail](https://kiwi-network.eu/docs/server/kiwi-server/network-reference/): addresses, DNS, MTU, VLANs and commands.
