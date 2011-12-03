# -*- coding: utf-8 -*-
# Copyright (C) 2011  Michał Masłowski  <mtjm@mtjm.eu>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.


"""Test communication with h-source."""


import unittest


#: A dictionary mapping triplets of domain, request path and post data
#: to response body.
#:
#: The data is obtained from h-node.com and includes only a subset
#: used for tests.
_RESPONSES = {
	('example.org/', 'download/all/en', None): """<?xml version='1.0' encoding='UTF-8'?>
<hardware>
	<general_information>
		<credits>h-node project</credits>
		<link>www.h-node.com</link>
		<date>2011-12-03 03:47:50</date>
		<license>The contents of this page are in the Public Domain. (see the CC0 page at http://creativecommons.org/publicdomain/zero/1.0/ for detailed information). Anyone is free to copy, modify, publish, use, sell, or distribute the text for any purpose, commercial or non-commercial, and by any means.</license>
	</general_information>
	<device>
		<id>8</id>
		<type>wifi</type>
		<model_name>Atheros Communications Inc. AR922X Wireless Network Adapter</model_name>
		<other_names><![CDATA[TP-LINK TL-WN851N
TP-LINK TL-WN861N
D-Link DWA-552 Xtreme N Desktop Adapter]]></other_names>
		<vendorid_productid>168c:0029</vendorid_productid>
		<vendor>Atheros</vendor>
		<kernel_libre>2.6.32-24-generic</kernel_libre>
		<distribution>trisquel_4_0 , trisquel_4_5</distribution>
		<year>2008</year>
		<interface>not-specified</interface>
		<it_works>yes</it_works>
		<driver>ath9k</driver>
		<description><![CDATA[[p]This is an Atheros AR9223 chipset, which uses the officially supported free ath9k Linux driver.[/p]

[p]The [a]http://www.tp-link.com/en/products/prodetail.aspx?id=389|TP-LINK TL-WN851N[/a] is a PCI card.[/p]

[p]The [a]http://www.tp-link.com/en/products/prodetail.aspx?id=717|TP-LINK TL-WN861N[/a] is a Mini-PCI card.[/p]

[p]The [a]http://www.dlink.com/products/?pid=531|D-Link DWA-552 Xtreme N Desktop Adapter[/a] is a PCI card.[/p]

[p]This chipset has been tested with IEEE 802.11g and 802.11n networks, unsecured and secured (WPA2-PSK).[/p]

[code]$ lspci -nnkd 168c:0029
06:02.0 Network controller [0280]: Atheros Communications Inc. AR922X Wireless Network Adapter [168c:0029] (rev 01)
        Subsystem: Atheros Communications Inc. Device [168c:2091]
        Kernel driver in use: ath9k
        Kernel modules: ath9k[/code]]]></description>
		<link>http://www.h-node.com/wifi/view/en/8/Atheros-Communications-Inc--AR922X-Wireless-Network-Adapter</link>
		<created_by>http://www.h-node.com/wifi/history/en/8</created_by>
	</device>
	<device>
		<id>346</id>
		<type>ethernet-card</type>
		<model_name>MCP67 Ethernet  (rev a2)</model_name>
		<other_names><![CDATA[]]></other_names>
		<vendorid_productid>10de:054c</vendorid_productid>
		<vendor>NVIDIA</vendor>
		<kernel_libre>2.6.32-27-generic</kernel_libre>
		<distribution>trisquel_4_0</distribution>
		<year>not-specified</year>
		<interface>not-specified</interface>
		<it_works>yes</it_works>
		<driver>forcedeth</driver>
		<description><![CDATA[]]></description>
		<link>http://www.h-node.com/ethernetcards/view/en/346/MCP67-Ethernet---rev-a2-</link>
		<created_by>http://www.h-node.com/ethernetcards/history/en/346</created_by>
	</device>
	<device>
		<id>380</id>
		<type>videocard</type>
		<model_name>G71 [GeForce 7300 GS]  (rev a1)</model_name>
		<other_names><![CDATA[]]></other_names>
		<vendorid_productid>10de:01df</vendorid_productid>
		<vendor>NVIDIA</vendor>
		<kernel_libre>3.0.3-1</kernel_libre>
		<distribution>parabola</distribution>
		<year>not-specified</year>
		<interface>PCI-E</interface>
		<it_works>works_with_3D</it_works>
		<driver>nouveau</driver>
		<description><![CDATA[KWin OpenGL compositing is slow, some OpenGL using programs might hang the machine, and Nouveau doesn&#039;t recommend reporting bugs for NV4x 3d driver yet. No problems when not using 3d acceleration.]]></description>
		<link>http://www.h-node.com/videocards/view/en/380/G71--GeForce-7300-GS----rev-a1-</link>
		<created_by>http://www.h-node.com/videocards/history/en/380</created_by>
	</device>
	<device>
		<id>101</id>
		<type>soundcard</type>
		<model_name>MCP67 High Definition Audio (rev a1)</model_name>
		<other_names><![CDATA[]]></other_names>
		<vendorid_productid>10de:055c</vendorid_productid>
		<vendor>nVidia-Corporation</vendor>
		<kernel_libre>2.6.32-27-generic</kernel_libre>
		<distribution>trisquel_4_0 </distribution>
		<year>not-specified</year>
		<interface>not-specified</interface>
		<it_works>yes</it_works>
		<driver>HDA Intel</driver>
		<description><![CDATA[[p]It works out of the box with Trisquel 4.o Taranis![/p]

[p][b]lspci -nnk[/b] output[/p]

[p]00:07.0 Audio device [0403]: nVidia Corporation MCP67 High Definition Audio [10de:055c] (rev a1)[/p]
[p]Kernel driver in use: HDA Intel[/p]
[p]Kernel modules: snd-hda-intel[/p]]]></description>
		<link>http://www.h-node.com/soundcards/view/en/101/MCP67-High-Definition-Audio--rev-a1-</link>
		<created_by>http://www.h-node.com/soundcards/history/en/101</created_by>
	</device>
	<device>
		<id>229</id>
		<type>scanner</type>
		<model_name>Canon CanoScan LiDE 110</model_name>
		<other_names><![CDATA[]]></other_names>
		<vendorid_productid>04a9:1909</vendorid_productid>
		<vendor>Canon-Inc.</vendor>
		<kernel_libre>2.6.32-31-generic</kernel_libre>
		<distribution>parabola , trisquel_4_0 </distribution>
		<year>2010</year>
		<interface>USB</interface>
		<compatibility>A-Full</compatibility>
		<driver>genesys (1.0-62)</driver>
		<description><![CDATA[[list]
[*] Supported by SANE: [a]http://www.sane-project.org/sane-mfgs.html[/a][/*]
[*] To install, I followed the instructions here: [a]http://robsworldoftech.blogspot.com/2010/09/canon-canoscan-lide-100-on-ubuntu-or.html[/a][/*]
[*] Note: Just change to product or device id to &quot;1909&quot;[/*]
[*] Also tried it on Ubuntu 9.10 following the same procedure, and it worked[/*]
[*] Hardware buttons don&#039;t work, though[/*]
[/list]

[p]On Parabola GNU/Linux-libre with kernel 2.6.39.3-1 and SANE 1.0.22-2 it needed just unlocking and connecting the device to scan with Skanlite.[/p]]]></description>
		<link>http://www.h-node.com/scanners/view/en/229/Canon-CanoScan-LiDE-110</link>
		<created_by>http://www.h-node.com/scanners/history/en/229</created_by>
	</device>
</hardware>
""",
	}


def make_client(responses):
	"""Return an `hclient.hlibrary.HTTPClient`-like class using
	specified dictionary for responses.
	"""
	from hclient.hlibrary import HTTPClient

	class FixedHTTPClient(HTTPClient):

		"""A replacement for `hclient.hlibrary.HTTPClient` using fixed
		strings as responses.
		"""

		def perform(self, request_path, post=None):
			"""Return a pair of response status code and document body."""
			# Make the post dictionary hashable.
			if post is not None:
				post = tuple(sorted(post.items()))
			try:
				return True, responses[self.domain, request_path, post]
			except KeyError:
				print repr((self.domain, request_path, post))
				return False, ""

	return FixedHTTPClient


class HSourceTestCase(unittest.TestCase):

	"""Tests for communication h-source, using fixed responses."""

	def test_sync(self):
		"""Test synchronization with h-source"""
		from hclient.hlibrary import Client
		from hclient.machine import createDevices, parse_lspci
		from tests_hclient.machine import _LSPCI_OUTPUT

		client = Client("example.org", make_client(_RESPONSES))
		client.devices = createDevices(parse_lspci(_LSPCI_OUTPUT), {})
		client.sync()
		# Check that a device not found on the system is not added by sync.
		self.assertFalse("u_04a9:1909" in client.devices)
		# Check that a device included is considered tested on several distros.
		# TODO just compare whole device dictionary after implementing
		# needed methods in Device
		self.assertEquals(["trisquel_4_0 ", " trisquel_4_5"],
						  client.devices["p_168c:0029"][0].getDistributions())
		# Check that the devices are updated.
		for dev in client.devices.itervalues():
			self.assertEquals("update", dev[2])

	def test_unfound_device(self):
		"""Test that having devices not known to server works"""
		from hclient.hlibrary import Client
		from hclient.devices import Device

		client = Client("example.org", make_client(_RESPONSES))
		device = Device()
		client.devices = {"p_10de:0547": [device, 0x0500, "insert", "0"]}
		client.sync()
		self.assertEquals(client.devices,
						  {"p_10de:0547": [device, 0x0500, "insert", "0"]})

# Local Variables:
# indent-tabs-mode: t
# python-guess-indent: nil
# python-indent: 4
# tab-width: 4
# End:
