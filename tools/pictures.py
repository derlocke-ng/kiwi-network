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
text{font:600 14.5px system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Ubuntu,Cantarell,"Helvetica Neue",Arial,sans-serif;fill:%(fg)s}
text.c{font-weight:400;font-size:12px;fill:%(muted)s}text.zl{font-weight:400;font-size:12px;fill:%(muted)s}
text.n{font-size:12px;font-weight:700;fill:#fff}text.lg{font-weight:400;font-size:12.5px;fill:%(muted)s}text.lgb{font-size:13px}
text.lb{font-weight:400;font-size:12px;fill:%(muted)s;paint-order:stroke;stroke:%(panel)s;stroke-width:6px;stroke-linejoin:round}
.panel{fill:%(panel)s;stroke:%(edge)s;stroke-width:1.2}rect.card{fill:%(card)s;stroke:%(line)s;stroke-width:1.2}
rect.zone{fill:%(zone)s;stroke:%(zoneline)s;stroke-dasharray:2 4}rect.away{stroke-dasharray:7 5}rect.fz{stroke:%(fed)s}
rect.master{fill:%(card)s;stroke:%(accent)s;stroke-width:1.6}rect.out{fill:%(out)s;stroke:%(outline)s;stroke-width:1.2}
rect.web{fill:%(card)s;stroke:%(net)s;stroke-width:1.2;stroke-dasharray:6 4}rect.linked{fill:%(card)s;stroke:%(fed)s;stroke-width:1.4;stroke-dasharray:2 3}
circle.ring{opacity:.22}circle.m{fill:%(ok)s}circle.d{fill:%(off)s}circle.l{fill:%(fed)s}circle.b{fill:#3584e4}
path{fill:none;stroke-linecap:round;stroke-linejoin:round}
path.vpn{stroke:%(vpn)s;stroke-width:2.2;stroke-opacity:.85}
path.lan{stroke:%(lan)s;stroke-width:1.8}path.net{stroke:%(net)s;stroke-width:1.8;stroke-dasharray:7 5}
path.fed{stroke:%(fed)s;stroke-width:2.2;stroke-dasharray:9 3 2 3}path.sep{stroke:%(edge)s;stroke-width:1.2}path.no{stroke:%(no)s;stroke-width:3}
path.ah{stroke:none}path.ah.lan,path.ah.net{fill:%(lan)s}path.ah.tun{fill:%(vpn)s}
"""
DOT = {"machine": "m", "master": "m", "device": "d", "linked": "l"}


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
        cls = kind if kind in ("master", "out", "web", "linked") else "card"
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
    """As the Network map of the control page: the master on top with what is beside it, the places under it as zones, each machine on the
    tree of its place. Added for the docs: the devices, the way out, the home network's own lines, and four numbered ways."""
    p = Picture("network", 800, 0, 478, "Who is connected to whom, and which way your data takes",
                "On top, from left to right: the Internet, a VPN provider, the master sorbet, and kiwi2, a network linked to it. Under the "
                "master three places hang on it, each machine and device by its own VPN connection: at home the machines lime, the gateway, and "
                "papaya; at your parents' the backup server lychee; on the road a phone and a laptop. At home the TV is connected to lime and the PC "
                "to papaya by the home network. Four numbered ways: photos go from the phone through sorbet to papaya; a film on the TV goes through "
                "lime, sorbet and the VPN provider to the Internet, the double hop; files from the PC go to papaya directly; backups go from papaya "
                "through sorbet to lychee.")
    p.region(12, 124, 404, 184, "At home")
    p.region(432, 124, 176, 184, "At your parents'")
    p.region(624, 124, 164, 184, "On the road")
    # the top row: out to the Internet on the left, the linked network on the right
    p.line([(152, 42), (190, 42)], "net"); p.line([(366, 42), (404, 42)]); p.line([(608, 42), (640, 42)], "fed")
    # each place hangs on the master: a trunk down to it, then one stub for each machine
    home = ((450, 72), (450, 98), (225, 98), (225, 124))
    there = ((520, 72), (520, 98), (584, 98), (584, 124))
    road = ((578, 72), (578, 98), (766, 98), (766, 124))
    for (p0, c1, c2, p1), left, rows in ((home, 30, (197, 265)), (there, 450, (197,)), (road, 642, (197, 265))):
        p.path("M%d,%d C%d,%d %d,%d %d,%d L%d,158 L%d,158 L%d,%d" % (p0 + c1 + c2 + p1 + (p1[0], left, left, rows[-1])))
        for y in rows:
            p.path("M%d,%d L%d,%d" % (left, y, left + 16, y))
    # the home network: what stands in one house talks directly
    p.line([(196, 197), (254, 197)], "lan"); p.line([(196, 265), (254, 265)], "lan"); p.line([(121, 224), (121, 238)], "lan")
    p.box(12, 14, 140, 56, "The Internet", ["websites"], "web")
    p.box(190, 14, 176, 56, "VPN provider", ["the second hop"], "web")
    p.box(404, 12, 204, 60, "sorbet", ["master · your rented server"], "master")
    p.box(640, 14, 148, 56, "kiwi2", ["linked network"], "linked")
    p.box(46, 170, 150, 54, "lime", ["the gateway"]); p.box(46, 238, 150, 54, "papaya", ["files, photos"])
    p.box(254, 170, 146, 54, "TV", ["needs no app"], "device"); p.box(254, 238, 146, 54, "PC", ["at home"], "device")
    p.box(466, 170, 130, 54, "lychee", ["backup server"])
    p.box(658, 170, 122, 54, "Phone", ["with Kiwi"], "device"); p.box(658, 238, 122, 54, "Laptop", ["in a hotel"], "device")
    for (x, y), n in ((_on(*home, .3), 1), (_on(*home, .5), 2), (_on(*home, .7), 4), (_on(*road, .5), 1), (_on(*there, .5), 4),
                      ((385, 42), 2), ((171, 42), 2), ((225, 197), 2), ((225, 265), 3)):
        p.badge(x, y, n)
    p.raw('<path class="sep" d="M28,326 L772,326"/>')
    for i, (title, way) in enumerate((("Photos on the road", "Phone → sorbet → papaya"),
                                      ("A film on the TV: the double hop", "TV → lime → sorbet → VPN provider → Internet"),
                                      ("Files from the PC at home", "PC → papaya directly, it never leaves the house"),
                                      ("Backups at night", "papaya → sorbet → lychee, encrypted on papaya"))):
        x, y = (28, 412)[i % 2], 352 + (i // 2) * 44
        p.badge(x + 10, y, i + 1)
        p.text(x + 28, y - 2, title, "lgb"); p.text(x + 28, y + 15, way, "lg")
    y = 450
    p.raw('<path class="vpn" d="M28,%d L64,%d"/>' % (y, y)); p.text(74, y + 4, "VPN, encrypted", "lg")
    p.raw('<path class="lan" d="M222,%d L258,%d"/>' % (y, y)); p.text(268, y + 4, "home network", "lg")
    p.raw('<path class="net" d="M412,%d L448,%d"/>' % (y, y)); p.text(458, y + 4, "open Internet", "lg")
    p.raw('<path class="fed" d="M600,%d L636,%d"/>' % (y, y)); p.text(646, y + 4, "linked network", "lg")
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
