# Kiwi, the Android app

Kiwi is your network on an Android phone. It connects the phone to your VPN, opens your services, and lets you look after the
machines from anywhere.

- Repository: [derlocke-ng/kiwi-app](https://github.com/derlocke-ng/kiwi-app), GPL-3.0-or-later
- Latest release: <span data-release="kiwi-app">[GitHub](https://github.com/derlocke-ng/kiwi-app/releases/latest)</span>
- Needs Android 8 or later. It has been tested on Android 16 and 17
- Everything except the VPN needs a network with a [control node](https://kiwi-network.eu/docs/server/kiwi-server/control/)

## Install { #install }

With [Obtainium](https://github.com/ImranR98/Obtainium): add `https://github.com/derlocke-ng/kiwi-app` as an app. Obtainium installs the
newest release and keeps it up to date.

Or download the newest release yourself:
[kiwi-app.apk](https://github.com/derlocke-ng/kiwi-app/releases/latest/download/kiwi-app.apk). Kiwi is not in an app store yet.

## What it does { #does }

- **The VPN.** Kiwi has WireGuard built in, so the phone needs no other VPN app.
- **Your services.** It lists what your network offers, such as files, photos and passwords, says whether each works, and opens it. Pages
  inside Kiwi need no certificate on the phone. An app of their own, such as Nextcloud's, may ask for the network's CA certificate.
- **The machines**, for whoever runs the network: how they are, what needs a look, updates, backups, restarts and unlocking. The
  control node does the work. Only [unlocking at home](https://kiwi-network.eu/docs/server/kiwi/unlock/) works without it.

## Privacy { #privacy }

Kiwi collects nothing ([privacy policy](https://github.com/derlocke-ng/kiwi-app/blob/main/PRIVACY.md)). Its keys are encrypted with the
Android Keystore. On a phone that manages the network, Kiwi also has a lock: a password, your fingerprint or face, or the phone's screen
lock. Any one that you turn on opens it.
