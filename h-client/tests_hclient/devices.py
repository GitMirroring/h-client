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
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.


"""Tests for `hclient.devices`."""


import unittest


class FindSubclassesTestCase(unittest.TestCase):

	"""Tests for functions searching subclasses of `hclient.devices.Device`."""

	def test_class_none(self):
		"""Test getting device objects for an unknown PCI device class"""
		from hclient import devices
		self.assertTrue(devices.get_device_type_for_class(12345) is None)

	def test_class_known(self):
		"""Test getting device objects for an known USB device class"""
		from hclient import devices, devicetypes
		self.assertEquals(devices.get_device_type_for_class(0xffffff),
						  devicetypes.Unknown)

	def test_type_none(self):
		"""Test getting device objects for an unknown device type"""
		from hclient import devices
		self.assertTrue(devices.get_device_type_for_type("kind") is None)

	def test_type_known(self):
		"""Test getting device objects for an known device type"""
		from hclient import devices, devicetypes
		self.assertEquals(devices.get_device_type_for_type("soundcard"),
						  devicetypes.SoundCard)

	def test_types(self):
		"""Test that all type names are listed"""
		from hclient import devices
		self.assertEquals(frozenset(('acquisition-card', 'soundcard', 'bluetooth', 'sd-card-reader', 'printer', 'wifi', 'fingerprint-reader', '3G-card', 'ethernet-card', 'scanner', 'webcam', 'unknown', 'videocard')),
						  frozenset(devices.get_types()))

	def test_types_unique(self):
		"""Test that no type name is listed twice"""
		from hclient import devices
		type_list = devices.get_types()
		self.assertEquals(len(frozenset(type_list)), len(type_list))

	def test_get_type_for_class_known(self):
		"""Test getting type name for a known PCI class"""
		from hclient import devices
		self.assertEquals("printer", devices.get_type_for_class(0x070103))

	def test_get_type_for_class_unknown(self):
		"""Test getting type name for an unknown PCI class"""
		from hclient import devices
		self.assertTrue(devices.get_type_for_class(1234567) is None)

	def test_get_class_for_type_known(self):
		"""Test getting PCI class for a known type"""
		from hclient import devices
		self.assertEquals(0x0400,
						  devices.get_class_for_type("acquisition-card"))

	def test_get_class_for_type_unknown(self):
		"""Test getting PCI class for an unknown type"""
		from hclient import devices
		self.assertTrue(devices.get_class_for_type("debugger") is None)


def _make_devices():
	"""Return a devices dictionary using example ``lspci`` output."""
	from hclient.machine import createDevices, parse_lspci
	from tests_hclient.machine import _LSPCI_OUTPUT

	return createDevices(parse_lspci(_LSPCI_OUTPUT), {})


class DevicesTestCase(unittest.TestCase):

	"""Tests for methods of `Device` and subclasses."""

	def test_othernames_has(self):
		"""Test that other names can be made"""
		device = _make_devices()["p_10de:054c"][0]
		self.assertEquals("1043:82b3	ASUSTeK Computer Inc.	Device",
						  device.createOtherNamesEntry())

	def test_othernames_hasnt(self):
		"""Tests that other names are not made if empty"""
		device = _make_devices()["p_10de:01df"][0]
		self.assertEquals("",
						  device.createOtherNamesEntry())


# Local Variables:
# indent-tabs-mode: t
# python-guess-indent: nil
# python-indent: 4
# tab-width: 4
# End:
