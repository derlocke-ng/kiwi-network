#!/usr/bin/env python3
"""Draws the site's pictures of who is connected to what and where data goes: docs/assets/pictures/NAME.svg for the light look and
NAME-dark.svg for the dark one. Change a picture here, then

    python3 tools/pictures.py            writes all of them
    python3 tools/pictures.py --check    fails when a file is not what this writes

They look like the Network map of the control page and of Kiwi Server (kiwi-server, lib/kiwiserver/web.py, ".pic"): cards with a dot, zones
with a dashed outline, the master with the accent's outline, violet for a linked network, in the app's own colours.
"""
import os
import sys
from html import escape

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "assets", "pictures")
# the colours of the app's map (libadwaita's, kiwi-server lib/kiwiserver/web.py), on the site's own page colours
LOOKS = {
    "": dict(panel="#ffffff", edge="#d9dde0", fg="#2e2e33", muted="#6b6b70", card="#ffffff", line="rgba(0,0,6,.18)", zone="rgba(0,0,6,.035)",
             zoneline="rgba(0,0,6,.22)", accent="#0461be", vpn="#007c3d", ok="#2ec27e", lan="#5e5e66", net="#8a8a90", fed="#7a4fd0", off="#9a9a9e",
             out="rgba(229,165,10,.18)", outline="#905400", no="#c30000"),
    "-dark": dict(panel="#1a2026", edge="#2f3740", fg="#ffffff", muted="#aab2bb", card="#262d35", line="rgba(255,255,255,.17)",
                  zone="rgba(255,255,255,.04)", zoneline="rgba(255,255,255,.24)", accent="#81d0ff", vpn="#78e9ab", ok="#26a269", lan="#b4bcc5",
                  net="#8a949f", fed="#a98bf0", off="#77767b", out="rgba(205,147,9,.22)", outline="#ffc252", no="#ff938c"),
}
STYLE = """
text{font:600 15px system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Ubuntu,Cantarell,"Helvetica Neue",Arial,sans-serif;fill:%(fg)s}
text.c{font-weight:400;font-size:12.5px;fill:%(muted)s}text.zl{font-weight:400;font-size:12.5px;fill:%(muted)s}
text.n{font-size:12px;font-weight:700;fill:#fff}text.lg{font-weight:400;font-size:13px;fill:%(muted)s}text.lgb{font-size:13.5px}text.chip{font-size:10px;fill:#fff}
text.lb{font-weight:400;font-size:12px;fill:%(muted)s;paint-order:stroke;stroke:%(panel)s;stroke-width:6px;stroke-linejoin:round}
.panel{fill:%(panel)s;stroke:%(edge)s;stroke-width:1.2}rect.card{fill:%(card)s;stroke:%(line)s;stroke-width:1.2}
rect.zone{fill:%(zone)s;stroke:%(zoneline)s;stroke-dasharray:2 4}rect.away{stroke-dasharray:7 5}rect.fz{stroke:%(fed)s}
rect.master{fill:%(card)s;stroke:%(accent)s;stroke-width:1.6}rect.standby{fill:%(card)s;stroke:%(muted)s;stroke-width:1.2;stroke-dasharray:6 4}rect.chip{fill:%(fed)s}rect.out{fill:%(out)s;stroke:%(outline)s;stroke-width:1.2}
rect.web{fill:%(card)s;stroke:%(net)s;stroke-width:1.2;stroke-dasharray:6 4}rect.linked{fill:%(card)s;stroke:%(fed)s;stroke-width:1.4;stroke-dasharray:2 3}
circle.ring{opacity:.22}circle.m{fill:%(ok)s}circle.d{fill:%(off)s}circle.l{fill:%(fed)s}circle.b{fill:#3584e4}
path{fill:none;stroke-linecap:round;stroke-linejoin:round}
path.vpn{stroke:%(vpn)s;stroke-width:2.2;stroke-opacity:.85}
path.lan{stroke:%(lan)s;stroke-width:1.8}path.net{stroke:%(net)s;stroke-width:1.8;stroke-dasharray:7 5}
path.fed{stroke:%(fed)s;stroke-width:2.2;stroke-dasharray:9 3 2 3}path.fedt{stroke:%(fed)s;stroke-width:1.8;stroke-opacity:.8}path.standby{stroke:%(muted)s;stroke-width:1.5;stroke-dasharray:6 5}path.sep{stroke:%(edge)s;stroke-width:1.2}path.no{stroke:%(no)s;stroke-width:3}
path.ah{stroke:none}path.ah.lan,path.ah.net{fill:%(lan)s}path.ah.tun{fill:%(vpn)s}
"""
DOT = {"machine": "m", "master": "m", "standby": "m", "device": "d", "linked": "l"}


class Picture:
    def __init__(self, name, width, top, bottom, title, desc):
        self.name, self.w, self.top, self.bottom, self.title, self.desc = name, width, top, bottom, title, desc
        self.under, self.lines, self.boxes, self.over = [], [], [], []

    def region(self, x, y, w, h, label, kind="", low=False):
        self.under.append('<rect class="zone %s" x="%d" y="%d" width="%d" height="%d" rx="14"/><text class="zl" x="%d" y="%d">%s</text>'
                          % (kind, x, y, w, h, x + 14, y + h - 12 if low else y + 19, escape(label)))

    def box(self, x, y, w, h, title, lines=(), kind="machine"):
        """A card as the app's: a dot, its name, and under it what it is. The master and what has no dot have their text in the middle."""
        cy = y + h / 2
        cls = kind if kind in ("master", "standby", "out", "web", "linked") else "card"
        self.boxes.append('<rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="12"/>' % (cls, x, y, w, h))
        first = cy - (len(lines) * 17) / 2 + 5
        if kind in DOT:
            self.boxes.append('<circle class="ring %s" cx="%d" cy="%g" r="9"/><circle class="%s" cx="%d" cy="%g" r="5"/>'
                              % (DOT[kind], x + 20, cy, DOT[kind], x + 20, cy))
            tx, anchor, t, c = x + 36, "start", "", "c"
        else:
            tx, anchor = x + w / 2, "middle"
            t, c = "", "c"
        self.boxes.append('<text class="%s" x="%g" y="%g" text-anchor="%s">%s</text>' % (t, tx, first, anchor, escape(title)))
        for i, line in enumerate(lines):
            self.boxes.append('<text class="%s" x="%g" y="%g" text-anchor="%s">%s</text>' % (c, tx, first + 18 + i * 16, anchor, escape(line)))

    def line(self, points, kind="tun", arrow=False):
        d = "M" + " L".join("%g,%g" % p for p in points)
        self.lines.append('<path class="%s" d="%s"/>' % ("vpn" if kind == "tun" else kind, d))
        if arrow:
            (ax, ay), (bx, by) = points[-2], points[-1]
            n = ((bx - ax) ** 2 + (by - ay) ** 2) ** .5 or 1
            ux, uy, s = (bx - ax) / n, (by - ay) / n, 7
            px, py = bx - ux * s * 1.7, by - uy * s * 1.7
            self.lines.append('<path class="ah %s" d="M%g,%g L%g,%g L%g,%g z"/>' % (kind, bx, by, px - uy * s, py + ux * s, px + uy * s, py - ux * s))

    def path(self, d, kind="tun"):
        """A line by its path, for the curves of the tree."""
        self.lines.append('<path class="%s" d="%s"/>' % ("vpn" if kind == "tun" else kind, d))

    def chip(self, x, y, word):
        """The small violet mark on a card that a linked network may reach, as the app sets it."""
        self.over.append('<rect class="chip" x="%d" y="%d" width="%d" height="15" rx="7.5"/><text class="chip" x="%d" y="%d">%s</text>'
                         % (x, y, 12 + len(word) * 6, x + 6, y + 11, escape(word)))

    def badge(self, x, y, n):
        self.over.append('<circle class="b" cx="%g" cy="%g" r="9.5"/><text class="n" x="%g" y="%g" text-anchor="middle">%s</text>' % (x, y, x, y + 4.2, n))

    def text(self, x, y, t, cls="c", anchor="start"):
        self.over.append('<text class="%s" x="%g" y="%g" text-anchor="%s">%s</text>' % (cls, x, y, anchor, escape(t)))

    def raw(self, svg):
        self.over.append(svg)

    def svg(self, look):
        i = self.name + look
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 %d %d %d" role="img" aria-labelledby="%s-t %s-d">\n<title id="%s-t">%s</title>\n'
                '<desc id="%s-d">%s</desc>\n<style>%s</style>\n<rect class="panel" x="1" y="%d" width="%d" height="%d" rx="14"/>\n%s\n</svg>\n'
                % (self.top, self.w, self.bottom - self.top, i, i, i, escape(self.title), i, escape(self.desc), STYLE % LOOKS[look],
                   self.top + 1, self.w - 2, self.bottom - self.top - 2, "\n".join(self.under + self.lines + self.boxes + self.over)))


def _on(p0, c1, c2, p1, t):
    """The point at t of a curve, to set a number on it."""
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, c1, c2, p1))


def network():
    """An organisation's network, drawn as the Network map of the control page draws one: the master in the middle with what is beside it,
    every site and group of devices as a zone on its tree, and the head office with its local network. Six numbered ways."""
    p = Picture("network", 980, 0, 716, "An organisation's network: who is connected to whom, and which way the data takes",
                "In the middle is the master sorbet, a rented server, with its standby master beside it; on its other side a VPN provider and the "
                "Internet. Above it four zones hang on it by VPN: remote staff with laptops and phones, a branch office with its gateway guava and "
                "its workstations, an offsite location with the backup server damson and a warm standby, and the linked network of a partner. "
                "Below it is the head office: the machines lime, papaya, medlar, quince and lychee, each on the VPN, and all on one local network "
                "with the workstations, printers and a guest Wi-Fi that reaches none of the services. Six numbered ways: remote work, the nightly onsite backup on the local "
                "network, the offsite backup, the way to the Internet through two VPNs, traffic between the sites, and a partner's access to one "
                "service.")
    top = (236, 213, 190, 178)                                  # the master's upper edge, the bend, a zone's lower edge, its bar
    zones = (("Remote staff", 12, 420, (71, 139), "tun"), ("Branch office", 255, 470, (71,), "tun"),
             ("Offsite", 498, 520, (71, 139), "tun"), ("Partner network · linked", 741, 570, (71,), "fedt"))
    curves = {}
    for label, zx, mx, rows, kind in zones:
        p.region(zx, 14, 227, 176, label, "fz" if kind == "fedt" else "")
        cx, left = zx + 113, zx + 18
        curves[label] = ((mx, top[0]), (mx, top[1]), (cx, top[1]), (cx, top[2]))
        p.path("M%d,%d C%d,%d %d,%d %d,%d L%d,%d L%d,%d L%d,%d" % (mx, top[0], mx, top[1], cx, top[1], cx, top[2], cx, top[3], left, top[3], left, rows[0]), kind)
        for y in rows:
            p.path("M%d,%d L%d,%d" % (left, y, left + 16, y), kind)
    p.line([(368, 98), (368, 112)], "lan")                                              # the branch's own local network
    p.box(46, 44, 180, 54, "12 laptops", ["staff on the road"], "device"); p.box(46, 112, 180, 54, "20 phones", ["with Kiwi"], "device")
    p.box(289, 44, 180, 54, "guava", ["gateway"]); p.box(289, 112, 180, 54, "8 workstations", ["on its local network"], "device")
    p.box(532, 44, 180, 54, "damson", ["offsite backups"]); p.box(532, 112, 180, 54, "fig", ["warm standby"])
    p.box(775, 44, 180, 54, "kiwi2", ["shares one service"], "linked")
    # the middle row: the way out on the left, the standby master on the right
    p.line([(140, 266), (170, 266)], "net"); p.line([(336, 266), (376, 266)]); p.line([(596, 266), (640, 266)], "standby")
    p.box(12, 238, 128, 56, "The Internet", ["websites"], "web")
    p.box(170, 238, 166, 56, "VPN provider", ["the second hop"], "web")
    p.box(376, 236, 220, 60, "sorbet", ["master · rented server"], "master")
    p.box(640, 238, 172, 56, "sorbet-b", ["standby master"], "standby")
    # the head office: every machine on the VPN from above, and all of them on one local network below
    p.region(12, 342, 956, 212, "Head office")
    machines = ((42, "lime", "gateway · DNS"), (226, "papaya", "files, accounts"), (410, "medlar", "git, chat"),
                (594, "quince", "control node"), (778, "lychee", "backup server"))
    p.path("M490,296 L490,372"); p.path("M122,372 L858,372")
    p.line([(122, 462), (858, 462)], "lan")
    for x, name, what in machines:
        p.path("M%d,372 L%d,386" % (x + 80, x + 80)); p.line([(x + 80, 440), (x + 80, 462)], "lan")
        p.box(x, 386, 160, 54, name, [what])
    for x, name, what in ((122, "24 workstations", "managed desktops"), (390, "Printers, phones", "need no app"), (658, "Guest Wi-Fi", "reaches no service")):
        p.line([(x + 100, 462), (x + 100, 484)], "lan")
        p.box(x, 484, 200, 54, name, [what], "device")
    p.chip(334, 379, "kiwi2")
    for (x, y), n in ((_on(*curves["Remote staff"], .5), 1), ((582, 462), 2), (_on(*curves["Offsite"], .5), 3), ((356, 266), 4), ((155, 266), 4),
                      ((222, 473), 4), (_on(*curves["Branch office"], .5), 5), (_on(*curves["Partner network · linked"], .5), 6)):
        p.badge(x, y, n)
    p.raw('<path class="sep" d="M28,572 L952,572"/>')
    for i, (title, way) in enumerate((("Remote work", "Laptop → sorbet → papaya"),
                                      ("Onsite backup, every night", "papaya → lychee, on the local network"),
                                      ("Offsite backup", "papaya → sorbet → damson, encrypted"),
                                      ("Internet: the double hop", "Workstation → lime → sorbet → provider"),
                                      ("Between the sites", "Branch → guava → sorbet → head office"),
                                      ("A partner's access", "kiwi2 → sorbet → one service only"))):
        x, y = (28, 346, 664)[i % 3], 598 + (i // 3) * 44
        p.badge(x + 10, y, i + 1)
        p.text(x + 28, y - 2, title, "lgb"); p.text(x + 28, y + 15, way, "lg")
    y = 690
    for x, kind, word in ((28, "vpn", "VPN, encrypted"), (236, "lan", "local network"), (438, "net", "open Internet"),
                          (640, "fed", "linked network"), (812, "standby", "standby")):
        p.raw('<path class="%s" d="M%d,%d L%d,%d"/>' % (kind, x, y, x + 36, y)); p.text(x + 46, y + 4, word, "lg")
    return p


def clients():
    p = Picture("client-networks", 960, 88, 376, "Every client gets a way of its own",
                "Three connections, client A's VPN, client B's proxy and Tor, each end in a container of their own, called an exit. A Linux box, a browser "
                "profile and any other app use exactly one exit each and have no other way out.")
    for i, (what, sub, gate, far, fsub) in enumerate((
            ("Linux box", "ssh, ansible, tools", "Exit A", "Client A", "through their VPN"),
            ("Browser profile", "in kiwi-fox", "Exit B", "Client B", "through their proxy"),
            ("Any other app", "curl, mail", "Exit C", "Tor", "for everything else"))):
        y = 104 + i * 94
        p.line([(232, y + 34), (372, y + 34)], "lan", True); p.line([(588, y + 34), (728, y + 34)], "net" if "proxy" in fsub else "tun", True)
        p.box(32, y, 200, 68, what, [sub], "device"); p.box(372, y, 216, 68, gate, ["a container of its own"], "out"); p.box(728, y, 200, 68, far, [fsub], "web")
        p.text(296, y + 24, "only way", "lb", "middle")
    return p


def providers():
    p = Picture("providers", 960, 96, 208, "A provider module",
                "A box, browser or tool uses the gateway. The gateway lets through only connections to the provider's container, over an internal network. The "
                "provider's container has its own way to the Internet.")
    for a, b, k in ((232, 290, "lan"), (470, 528, "lan"), (718, 776, "net")):
        p.line([(a, 152), (b, 152)], k, True)
    p.box(32, 112, 200, 80, "Box, browser, tool", [], "device"); p.box(290, 112, 180, 80, "Gateway", ["lets only that through"])
    p.box(528, 112, 190, 80, "Provider's container", ["offers one SOCKS5 port"], "out"); p.box(776, 112, 152, 80, "Internet", ["its own way out"], "web")
    return p


def hubs():
    p = Picture("hubs", 960, 88, 502, "How a hub comes to you, and where your data is",
                "kiwi-framework is the engine, a distribution such as Armory is made from it, and a web server hands out its files. Everything then runs in "
                "your browser, which talks to relays for posts and chats, to media servers for encrypted files, and directly to other browsers for calls "
                "and transfers.")
    for a, b in ((248, 296), (512, 560)):
        p.line([(a, 144), (b, 144)], "lan", True)
    p.line([(668, 184), (668, 216), (480, 216), (480, 252)], "lan", True)
    for x in (160, 480, 800):
        p.line([(480 + (x - 480) * .32, 344), (x, 408)], "tun", True)
    p.box(32, 104, 216, 80, "kiwi-framework", ["the engine"]); p.box(296, 104, 216, 80, "Armory, or your own", ["name, look, apps"])
    p.box(560, 104, 216, 80, "A web server", ["hands out the files"])
    p.box(330, 252, 300, 92, "Your browser", ["everything runs here, and", "encrypts what is private"], "master")
    p.box(48, 410, 224, 76, "Relays", ["posts, chats, lists"], "web"); p.box(368, 410, 224, 76, "Media servers", ["encrypted files"], "web")
    p.box(688, 410, 224, 76, "Other browsers", ["calls, direct transfers"], "device")
    return p


def single():
    p = Picture("single-machine", 960, 96, 208, "From one file to a running machine",
                "machine.yaml says what the machine runs. kiwi-modules makes a bundle of it. You copy the bundle to the machine, and kiwi-stack apply starts "
                "everything as system services.")
    for a in (212, 452, 692):
        p.line([(a, 152), (a + 60, 152)], "lan", True)
    p.box(32, 112, 180, 80, "machine.yaml", ["what it should run"], "device"); p.box(272, 112, 180, 80, "kiwi-modules", ["makes the bundle"])
    p.box(512, 112, 180, 80, "The bundle", ["one folder to copy"], "device"); p.box(752, 112, 176, 80, "kiwi-stack", ["starts and checks it"], "master")
    return p


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    made, stale = set(), []
    for make in (network, clients, providers, hubs, single):
        p = make()
        for look in LOOKS:
            name = p.name + look + ".svg"
            path, text = os.path.join(OUT, name), p.svg(look)
            made.add(name)
            if "--check" in sys.argv:
                if not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
                    stale.append(name)
            else:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
    left = sorted(set(os.listdir(OUT)) - made)
    if "--check" in sys.argv:
        if stale or left:
            sys.exit("not what tools/pictures.py writes: " + ", ".join(stale + left))
    else:
        for name in left:
            os.remove(os.path.join(OUT, name))
