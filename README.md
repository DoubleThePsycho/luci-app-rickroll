# luci-app-rickroll

A LuCI app for OpenWrt that broadcasts a few open, isolated decoy Wi-Fi networks with rotating
names. Anyone who joins gets a captive-portal page that plays a video you supply.

> **1.0.0, a personal project.** Experimental: use it at your own risk. Issues and pull requests
> are welcome.

## Features

* Up to 8 decoy networks with names from your own list (jokes by default), changed on a schedule.
* Guests get DHCP, DNS and the portal page: no internet, no LAN, no other router services.
* Uses OpenWrt's own dnsmasq, uhttpd and firewall4, and is configured in LuCI (Services -> Rickroll).

## Requirements

* OpenWrt 25.12 or newer (apk) with firewall4 and LuCI, and a radio that can run several access
  points. The package is `noarch`. OpenWrt 24.10 and older (opkg) are not supported.
* Tested on one router only: a Zyxel EX5700-T0 (OpenWrt 25.12.5, 2.4 GHz), with an Android phone
  as the client. iOS and macOS, 5/6 GHz and other hardware are untested, and so is guest isolation
  from a client device.

## Installing

Download the `.apk` and `SHA256SUMS` from the
[Releases page](https://github.com/DoubleThePsycho/luci-app-rickroll/releases) (or
[build it](#building-and-tests)). The package is unsigned.

```sh
sha256sum -c SHA256SUMS
scp -O luci-app-rickroll-*.apk root@192.168.1.1:/tmp/
ssh root@192.168.1.1
apk update && apk upgrade uhttpd uhttpd-mod-ubus
apk add --allow-untrusted /tmp/luci-app-rickroll-*.apk
apk list -I uhttpd uhttpd-mod-ucode    # both must show the same version
```

`apk` does not enforce matching `uhttpd` versions, and a mismatch stops the video from loading.

## Using it

Open **Services -> Rickroll** in LuCI, upload an MP4 or WebM video you have the right to use,
edit the name list if you like (`#` becomes a random digit), and enable it. If the router refuses
a setting, the status block says why (`logread -e rickroll` has the details).

## Upgrading and removing

* **A newer version:** install the new `.apk` as above. Your settings are kept; the decoy networks
  drop off air for a moment.
* **OpenWrt firmware upgrade: disable rickroll first.** An upgrade keeps your configuration but
  not installed packages, so the new system would otherwise broadcast the open networks without
  this package's firewall checks. Reinstall and enable it afterwards.
* **Disabling** (the LuCI switch) removes everything it added and leaves the package installed.
  **`apk del luci-app-rickroll`** removes the package too, but keeps `/etc/config/rickroll` and your
  video, so a reinstall resumes where you were. Delete those yourself for a full purge.
* If the teardown fails, `apk` still removes the package and exits 0, after printing
  `TEARDOWN FAILED`. Fix the cause, then run `sh /etc/rickroll/teardown/apply remove`.

## Known limitations

* **Isolation is checked before broadcasting, at each rotation and at boot**, not continuously. If
  it is missing, the decoy traffic is blocked, though the networks are not necessarily taken off
  air; stopping the firewall in between removes the restrictions until the next check.
* **It needs firewall4** and refuses to run beside a hand-built setup or a zone named `rickroll`.
  Pending `uci` changes made by someone else also block it: commit or revert them. Empty firewall
  chains may stay in the ruleset after removal until the next firewall restart. Nothing uses them.
* **Rotation restarts the radio**, so every network on it, decoy or not, drops for a few seconds.
  Use a longer interval, or give the decoys a radio of their own.
* **Flash wear:** each reload wrote about 1 MB on the tested router (USB-stick overlay): roughly
  38 GB a year at 15 minutes. An interval of 0 avoids scheduled rotation writes, not all writes.
* **Guests need working upstream DNS** to get the sign-in pop-up, and can look up your LAN device
  names (not connect to them). HTTPS is refused on purpose, so guests have no internet.
* One decoy /24 on one bridge, one video, and the names revert to the last saved ones after a
  reboot until the next rotation.

## Privacy and responsible use

The package stores no guest IP or MAC addresses and sends nothing anywhere; it only writes one
syslog line per new device and keeps a visitor counter in RAM (`log_visitors 0` turns both off;
`log_hostnames 1` would add device host names). OpenWrt itself keeps its DHCP lease list, and
guests' DNS lookups leave through your usual resolver. The portal asks for nothing and must never
become a form. Run this only on your own premises, where extra access points are allowed, and
never use names that imitate a real company, venue, ISP or authority.

## Building and tests

```sh
# OpenWrt SDK 25.12+, with its feeds installed (./scripts/feeds update -a && ./scripts/feeds install -a);
# the link must be named luci-app-rickroll
ln -s /path/to/luci-app-rickroll/src package/luci-app-rickroll
make package/luci-app-rickroll/compile

# Tests (Linux; the suite takes 10-20 minutes)
tests/run.sh
node tests/luci-view.test.js && node tests/portal.test.js
```

## License

The Unlicense (public domain); see `LICENSE`. The video you play is your own responsibility.
