#!/usr/bin/env python3
"""Draws the site's pictures of who is connected to what and where data goes: docs/assets/pictures/*.svg. Change a picture here, then

    python3 tools/pictures.py            writes all of them
    python3 tools/pictures.py --check    fails when a file is not what this writes

The colours are those of kiwi-server's example setups (docs/images/setup-*.svg): a green box is the master, a white one a machine, a
rounded one a device; a green tube is an encrypted VPN connection, a grey line the home network, a dashed one the open Internet.
"""
import os
import sys
from html import escape

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "assets", "pictures")
STYLE = """
text{font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Ubuntu,Cantarell,"Helvetica Neue",Arial,sans-serif;fill:#1e281b}
.panel{fill:#fafbf7;stroke:#d3d9cd;stroke-width:1.5}.ttl{font-size:22px;font-weight:700}.sub{font-size:14.5px;fill:#536050}
.rl{font-size:11.5px;font-weight:700;fill:#5d6a59;letter-spacing:.07em}.b{font-size:15.5px;font-weight:700}.d{font-size:13px;fill:#38432f}
.w{fill:#fff}.wd{font-size:13px;fill:#edf6e4}.reg{fill:#eef1ea;stroke:#c3cbbd;stroke-width:1.5}.inet{fill:none;stroke:#9aa395;stroke-width:1.5;stroke-dasharray:6 5}
.master{fill:#3d7a1f;stroke:#2a5713;stroke-width:2}.machine{fill:#fff;stroke:#2b3628;stroke-width:2}.device{fill:#fff;stroke:#7f8a7b;stroke-width:1.5}
.out{fill:#fff7e0;stroke:#b98a1d;stroke-width:1.8}.web{fill:#fff;stroke:#9aa395;stroke-width:1.5;stroke-dasharray:5 4}
.tun{fill:none;stroke:#5ea832;stroke-width:9;stroke-linejoin:round;stroke-linecap:round}.tunc{fill:none;stroke:#fff;stroke-width:2;stroke-linejoin:round}
.lan{fill:none;stroke:#7f8a7b;stroke-width:2.4}.net{fill:none;stroke:#7f8a7b;stroke-width:2.4;stroke-dasharray:7 5}
.lb{font-size:13px;fill:#2b3628;paint-order:stroke;stroke:#fafbf7;stroke-width:6px;stroke-linejoin:round}.q{font-size:16px;font-weight:700;fill:#2a5713}
.sep{stroke:#dfe4da;stroke-width:1.2}.no{stroke:#b3372b;stroke-width:3;stroke-linecap:round}
"""


class Picture:
    def __init__(self, name, width, height, title, desc, sub=""):
        self.name, self.w, self.h, self.title, self.desc = name, width, height, title, desc
        self.lines, self.boxes, self.over = [], [], []
        self.over.append('<text class="ttl" x="32" y="46">%s</text>' % escape(title))
        if sub:
            self.over.append('<text class="sub" x="32" y="72">%s</text>' % escape(sub))

    def region(self, x, y, w, h, label, kind="reg"):
        self.lines.insert(0, '<rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="12"/><text class="rl" x="%d" y="%d">%s</text>'
                          % (kind, x, y, w, h, x + 16, y + 24, escape(label.upper())))

    def box(self, x, y, w, h, title, lines=(), kind="machine"):
        """A box with its name and what it does, in the middle of it."""
        r = {"device": 18, "master": 12, "out": 10}.get(kind, 8)
        first = y + h / 2 - (len(lines) * 18) / 2 + 5
        self.boxes.append('<rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="%d"/>' % (kind, x, y, w, h, r))
        white = kind == "master"
        self.boxes.append('<text class="b%s" x="%g" y="%g" text-anchor="middle">%s</text>' % (" w" if white else "", x + w / 2, first, escape(title)))
        for i, t in enumerate(lines):
            self.boxes.append('<text class="%s" x="%g" y="%g" text-anchor="middle">%s</text>'
                              % ("wd" if white else "d", x + w / 2, first + 20 + i * 18, escape(t)))

    def line(self, points, kind="tun", arrow=True, both=False):
        d = "M" + " L".join("%g,%g" % p for p in points)
        if kind == "tun":
            self.lines.append('<path class="tun" d="%s"/><path class="tunc" d="%s"/>' % (d, d))
            if arrow:
                self.lines.append(self.head(points[-2], points[-1], "#2a5713", 11))
            if both:
                self.lines.append(self.head(points[1], points[0], "#2a5713", 11))
        else:
            self.lines.append('<path class="%s" d="%s"/>' % (kind, d))
            if arrow:
                self.lines.append(self.head(points[-2], points[-1], "#5d6a59", 8))
            if both:
                self.lines.append(self.head(points[1], points[0], "#5d6a59", 8))

    @staticmethod
    def head(a, b, colour, size):
        """An arrow's head at b, coming from a."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = (dx * dx + dy * dy) ** .5 or 1
        ux, uy = dx / n, dy / n
        back = (b[0] - ux * size * 1.6, b[1] - uy * size * 1.6)
        return '<path fill="%s" d="M%g,%g L%g,%g L%g,%g z"/>' % (colour, b[0], b[1], back[0] - uy * size, back[1] + ux * size,
                                                                back[0] + uy * size, back[1] - ux * size)

    def text(self, x, y, t, cls="d", anchor="start"):
        self.over.append('<text class="%s" x="%g" y="%g" text-anchor="%s">%s</text>' % (cls, x, y, anchor, escape(t)))

    def rule(self, y):
        self.lines.append('<path class="sep" d="M32,%g L%g,%g"/>' % (y, self.w - 32, y))

    def svg(self):
        i = self.name
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-labelledby="%s-t %s-d">\n<title id="%s-t">%s</title>\n'
                '<desc id="%s-d">%s</desc>\n<style>%s</style>\n<rect class="panel" x="1" y="1" width="%d" height="%d" rx="16"/>\n%s\n</svg>\n'
                % (self.w, self.h, i, i, i, escape(self.title), i, escape(self.desc), STYLE, self.w - 2, self.h - 2,
                   "\n".join(self.lines + self.boxes + self.over)))


def star():
    p = Picture("network", 960, 660, "Everything meets at the master",
                "A star. In the middle is the master, a rented server. A phone and a laptop on the road, the machines papaya and lime at home and the "
                "machine lychee at your parents' each keep one encrypted connection to it. No two of them are connected directly. A TV at home uses "
                "lime, the gateway, and needs no app.",
                "Each device and machine keeps one encrypted connection, to your rented server. There is none between two of them.")
    p.region(24, 130, 236, 250, "On the road")
    p.region(700, 130, 236, 250, "At your parents' home")
    p.region(24, 440, 912, 190, "At home")
    p.line([(236, 206), (352, 226)]); p.line([(236, 318), (352, 262)])
    p.line([(724, 244), (610, 244)])
    p.line([(300, 480), (420, 306)]); p.line([(560, 480), (520, 306)])
    p.line([(770, 530), (672, 530)], "lan"); p.line([(412, 540), (448, 540)], "lan", False)
    p.box(352, 176, 256, 128, "Master", ["your rented server", "passes everything on,", "knows every name"], "master")
    p.box(48, 168, 188, 72, "Phone", ["with Kiwi"], "device")
    p.box(48, 282, 188, 72, "Laptop", ["in a hotel"], "device")
    p.box(724, 208, 188, 72, "lychee", ["keeps your backups"])
    p.box(188, 482, 224, 96, "papaya", ["files, photos, passwords"])
    p.box(448, 482, 224, 96, "lime", ["the gateway: blocks ads,", "takes the home along"])
    p.box(770, 494, 142, 72, "TV", ["needs no app"], "device")
    p.text(480, 124, "the only one the Internet can see", "sub", "middle")
    p.text(48, 610, "Your router at home needs no open port: the machines open the connection themselves.", "sub")
    return p


def flows():
    p = Picture("data-flow", 960, 800, "Where your data goes",
                "Five examples. Photos on the road go from the phone through the master to papaya at home. A website with a full tunnel goes from the "
                "phone through the master and the way out. With a split tunnel the website is opened directly. The TV goes through the gateway lime, "
                "the master and the way out. Backups go from papaya through the master to lychee at your parents' home.")
    rows = [
        ("Photos on the road", "Only papaya can read them: the photo app's own encryption ends there, not at the master.",
         [("Phone", "", "device"), ("Master", "passes it on", "master"), ("papaya", "at home", "machine")], ["tun", "tun"]),
        ("A website, with a full tunnel", "The website sees the address of the way out, not yours. The Wi-Fi you sit in sees nothing.",
         [("Phone", "", "device"), ("Master", "", "master"), ("Way out", "Riseup or a VPN provider", "out"), ("Website", "", "web")], ["tun", "tun", "net"]),
        ("A website, with a split tunnel", "Only your own network goes through the VPN. Everything else takes the usual way.",
         [("Phone", "", "device"), ("Website", "", "web")], ["net"]),
        ("The TV at home", "It needs no app. The gateway takes it along.",
         [("TV", "", "device"), ("lime", "the gateway", "machine"), ("Master", "", "master"), ("Way out", "", "out"), ("Website", "", "web")],
         ["lan", "tun", "tun", "net"]),
        ("Backups at night", "Encrypted before they leave papaya. lychee keeps them and cannot read them.",
         [("papaya", "at home", "machine"), ("Master", "passes it on", "master"), ("lychee", "at your parents'", "machine")], ["tun", "tun"]),
    ]
    y = 78
    for n, (title, what, stops, ways) in enumerate(rows):
        if n:
            p.rule(y)
        p.text(32, y + 28, title, "q")
        p.text(32, y + 128, what, "d")
        w, gap, x = (138, 44, 32) if len(stops) > 4 else (150, 48, 32)
        for i, (name, sub, kind) in enumerate(stops):
            p.box(x, y + 42, w if kind != "out" or not sub else 186, 60, name, [sub] if sub else [], kind)
            here = w if kind != "out" or not sub else 186
            if i < len(ways):
                p.line([(x + here, y + 72), (x + here + gap, y + 72)], ways[i])
            x += here + gap
        y += 142
    return p


def names():
    p = Picture("names", 960, 420, "Who answers when you open cloud.papaya.home",
                "A phone asks the master. A TV at home asks the gateway lime, which asks the master. The master knows every name of your network. Names "
                "of the Internet it asks for through the way out, encrypted, and names of advertising and tracking get no answer.",
                "Your own machines answer for names. They block advertising and tracking on the way.")
    p.line([(212, 150), (372, 172)]); p.line([(212, 296), (252, 296)], "lan"); p.line([(402, 296), (470, 236)])
    p.line([(608, 148), (700, 136)], "lan", False); p.line([(608, 186), (700, 220)], "lan", False); p.line([(608, 214), (700, 304)], "lan", False)
    p.box(32, 116, 180, 68, "Phone", ["on the VPN"], "device")
    p.box(32, 262, 180, 68, "TV", ["at home"], "device")
    p.box(252, 262, 150, 68, "lime", ["the gateway"])
    p.box(372, 116, 236, 118, "Master", ["answers for every name"], "master")
    p.box(700, 104, 228, 66, "cloud.papaya.home", ["yours: it knows where that is"])
    p.box(700, 188, 228, 66, "wikipedia.org", ["asked outside, encrypted"], "web")
    p.box(700, 272, 228, 66, "ads.example.com", ["blocked: no answer"], "out")
    p.text(32, 388, "If the master is away, the gateway keeps answering for your home.", "sub")
    return p


def clients():
    p = Picture("client-networks", 960, 400, "Every client gets a way of its own",
                "Three connections, client A's VPN, client B's proxy and Tor, each end in a container of their own, called an exit. A Linux box, a browser "
                "profile and any other app use exactly one exit each and have no other way out.",
                "What works for client A cannot reach client B, and nothing goes out past its exit.")
    for i, (what, sub, gate, far, fsub) in enumerate((
            ("Linux box", "ssh, ansible, tools", "Exit A", "Client A", "through their VPN"),
            ("Browser profile", "in kiwi-fox", "Exit B", "Client B", "through their proxy"),
            ("Any other app", "curl, mail", "Exit C", "Tor", "for everything else"))):
        y = 104 + i * 94
        p.line([(232, y + 34), (372, y + 34)], "lan"); p.line([(588, y + 34), (728, y + 34)], "net" if "proxy" in fsub else "tun")
        p.box(32, y, 200, 68, what, [sub], "device"); p.box(372, y, 216, 68, gate, ["a container of its own"], "out"); p.box(728, y, 200, 68, far, [fsub], "web")
        p.text(302, y + 24, "only way", "lb", "middle")
    return p


def providers():
    p = Picture("providers", 960, 250, "A provider module",
                "A box, browser or tool uses the gateway. The gateway lets through only connections to the provider's container, over an internal network. The "
                "provider's container has its own way to the Internet.",
                "The module brings the connection. The gateway decides that nothing goes past it.")
    for a, b, k in ((232, 290, "lan"), (470, 528, "lan"), (718, 776, "net")):
        p.line([(a, 152), (b, 152)], k)
    p.box(32, 112, 200, 80, "Box, browser, tool", [], "device"); p.box(290, 112, 180, 80, "Gateway", ["lets only that through"])
    p.box(528, 112, 190, 80, "Provider's container", ["offers one SOCKS5 port"], "out"); p.box(776, 112, 152, 80, "Internet", ["its own way out"], "web")
    return p


def killswitch():
    p = Picture("killswitch", 960, 400, "Who does what in kiwi-killswitch",
                "On the left your session without special rights: the switch in the quick settings, the app and the command. They ask the service on the right "
                "over D-Bus. The service runs as root and is the only one that changes the firewall. Traffic leaves only through the VPN.",
                "You press a switch. One service behind it guards the firewall, and only that one may change it.")
    p.region(24, 100, 300, 270, "Your session, no special rights"); p.region(440, 100, 200, 270, "System service, root")
    for i in range(3):
        p.line([(300, 166 + i * 78), (464, 238)], "lan")
    p.line([(616, 206), (760, 176)]); p.line([(616, 270), (760, 300)], "net", False)
    p.box(48, 138, 252, 58, "Switch in the top bar", []); p.box(48, 216, 252, 58, "The app", []); p.box(48, 294, 252, 58, "The command", [])
    p.box(464, 180, 152, 118, "Kill switch", ["guards the", "firewall and", "the names"], "master")
    p.box(760, 140, 168, 72, "The VPN", ["may pass"]); p.box(760, 264, 168, 72, "Anything else", ["is stopped"], "out")
    p.lines.append('<path class="no" d="M676,274 L700,298 M700,274 L676,298"/>')
    return p


def hubs():
    p = Picture("hubs", 960, 520, "How a hub comes to you, and where your data is",
                "kiwi-framework is the engine, a distribution such as Armory is made from it, and a web server hands out its files. Everything then runs in "
                "your browser, which talks to relays for posts and chats, to media servers for encrypted files, and directly to other browsers for calls "
                "and transfers.",
                "The web server only hands out the app. What is private is encrypted in your browser before it leaves.")
    for a, b in ((248, 296), (512, 560)):
        p.line([(a, 144), (b, 144)], "lan")
    p.line([(668, 184), (668, 216), (480, 216), (480, 252)], "lan")
    for x in (160, 480, 800):
        p.line([(480 + (x - 480) * .32, 344), (x, 408)], "tun", True, False)
    p.box(32, 104, 216, 80, "kiwi-framework", ["the engine"]); p.box(296, 104, 216, 80, "Armory, or your own", ["name, look, apps"])
    p.box(560, 104, 216, 80, "A web server", ["hands out the files"])
    p.box(330, 252, 300, 92, "Your browser", ["everything runs here, and", "encrypts what is private"], "master")
    p.box(48, 410, 224, 76, "Relays", ["posts, chats, lists"], "web"); p.box(368, 410, 224, 76, "Media servers", ["encrypted files"], "web")
    p.box(688, 410, 224, 76, "Other browsers", ["calls, direct transfers"], "device")
    return p


def single():
    p = Picture("single-machine", 960, 250, "From one file to a running machine",
                "machine.yaml says what the machine runs. kiwi-modules makes a bundle of it. You copy the bundle to the machine, and kiwi-stack apply starts "
                "everything as system services.",
                "You write one file. Two programs do the rest.")
    for a in (212, 452, 692):
        p.line([(a, 152), (a + 60, 152)], "lan")
    p.box(32, 112, 180, 80, "machine.yaml", ["what it should run"], "device"); p.box(272, 112, 180, 80, "kiwi-modules", ["makes the bundle"])
    p.box(512, 112, 180, 80, "The bundle", ["one folder to copy"], "device"); p.box(752, 112, 176, 80, "kiwi-stack", ["starts and checks it"], "master")
    return p


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    stale = []
    for make in (star, flows, names, clients, providers, killswitch, hubs, single):
        p = make()
        path, text = os.path.join(OUT, p.name + ".svg"), p.svg()
        if "--check" in sys.argv:
            if not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
                stale.append(p.name)
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
    if stale:
        sys.exit("not what tools/pictures.py writes: " + ", ".join(stale))
