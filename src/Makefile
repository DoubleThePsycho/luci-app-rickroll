include $(TOPDIR)/rules.mk

LUCI_TITLE:=Rickroll captive-portal Wi-Fi decoy
LUCI_DEPENDS:=+luci-base +firewall4 +uhttpd +uhttpd-mod-ucode +ucode +ucode-mod-fs +ucode-mod-uci +jsonfilter
LUCI_PKGARCH:=all
LUCI_DESCRIPTION:=Broadcasts a few open, isolated decoy Wi-Fi networks with rotating names. \
	Anyone who joins gets a captive-portal-style page that plays a video you supply. \
	Needs no captive-portal daemon: it only uses the dnsmasq, firewall and uhttpd \
	that are already on the router. The video is NOT included in this package.
# luci.mk would otherwise advertise the LuCI project as maintainer and homepage.
LUCI_MAINTAINER:=DoubleThePsycho <27337177+DoubleThePsycho@users.noreply.github.com>
LUCI_URL:=

PKG_NAME:=luci-app-rickroll
PKG_VERSION:=1.0.0
PKG_RELEASE:=1

PKG_LICENSE:=Unlicense
PKG_MAINTAINER:=DoubleThePsycho <27337177+DoubleThePsycho@users.noreply.github.com>

define Package/$(PKG_NAME)/conffiles
/etc/config/rickroll
endef

# luci.mk's own postinst (reload rpcd, clear the LuCI caches) is repeated here.
define Package/$(PKG_NAME)/postinst
#!/bin/sh
if [ -z "$${IPKG_INSTROOT}" ]; then
	rm -f /tmp/luci-indexcache.*
	rm -rf /tmp/luci-modulecache/
	/etc/init.d/rpcd reload 2>/dev/null
	/etc/init.d/rickroll enable
	/etc/init.d/rickroll-guard enable
	# Start now so procd registers the config-change trigger; with
	# enabled=0 (the default) "apply" does nothing.
	/etc/init.d/rickroll start
fi
exit 0
endef

define Package/$(PKG_NAME)/prerm
#!/bin/sh
if [ -z "$${IPKG_INSTROOT}" ]; then
	if ! /usr/libexec/rickroll/apply remove; then
		# apk deletes the package files even though this script fails, so keep
		# what is needed to finish the teardown later.
		mkdir -p /etc/rickroll/teardown &&
			( cd /usr/libexec/rickroll && cp apply lock.sh isolation.sh /etc/rickroll/teardown/ )
		echo "rickroll: TEARDOWN FAILED: the decoy network is (partly) still configured." >&2
		echo "rickroll: see 'logread -e rickroll', fix the cause, then run:" >&2
		echo "rickroll:     sh /etc/rickroll/teardown/apply remove" >&2
		exit 1
	fi
	/etc/init.d/rickroll disable
	/etc/init.d/rickroll-guard disable
fi
exit 0
endef

include $(TOPDIR)/feeds/luci/luci.mk

# call BuildPackage - OpenWrt buildroot signature
