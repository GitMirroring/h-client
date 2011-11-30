# -*- coding: utf-8 -*-
# h-client, a client for an h-source server (such as http://www.h-node.com)
# Copyright (C) 2011  Antonio Gallo
# Copyright (C) 2011  Michał Masłowski  <mtjm@mtjm.eu>
#
#
# h-client is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# h-client is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with h-client.  If not, see <http://www.gnu.org/licenses/>.


"""
Hardware and operating system detection for h-client.
"""


from __future__ import absolute_import

import os
import re
import subprocess
import glob


#: Mapping from codenames used by distros to h-source distro codes.
DISTRO_CODENAMES = {
		'deltah'			:	'gnewsense_2_3',
		'metad'				:	'gnewsense_3_0',
		'awen'				:	'trisquel_3_5',
		'taranis'			:	'trisquel_4_0',
		'slaine'			:	'trisquel_4_5',
		'dagda'				:	'trisquel_5_0',
	}


def getDistroCode(codenameString):
	"""Return the h-source distro code from the codename."""
	codenames = DISTRO_CODENAMES.keys()
	for codename in codenames:
		if codenameString.find(codename) != -1:
			return DISTRO_CODENAMES[codename]
	return ''


def userDistribution():
	"""Return h-source distro code of the user distro."""
	# Parabola GNU/Linux doesn't have useful /etc/*-release, so
	# instead check if the system uses its package manager with its
	# mirror.
	try:
		with open("/etc/pacman.d/mirrorlist") as mirrors:
			if mirrors.read().find("repo.parabolagnulinux.org") != -1:
				return "parabola"
	except IOError:
		pass
	for release in glob.glob("/etc/*-release"):
		with open(release) as release_file:
			for line in release_file:
				if line.find("CODENAME") != -1:
					return getDistroCode(line.rstrip("\n").lower())
	return ""


#: Version string of the currently running kernel.
KERNEL_VERSION = os.uname()[2]

def getObject(Class):
	"""Return a device object."""
	from hclient import devices
	if Class == '0403':
		return devices.Soundcard()
	elif Class == '0280':
		return devices.Wifi()
	elif Class == '0200':
		return devices.Ethernetcard()
	elif Class == '0300':
		return devices.Videocard()
	elif Class == '0400' or Class == '0401' or Class == '0480':
		return devices.Acquisitioncard()
	elif Class == '0805':
		return devices.Sdcardreader()
	elif Class == '070100' or Class == '070101' or Class == '070102' or Class == '070103' or Class == '0701ff':
		return devices.Printer()
	elif Class == '0e0100' or Class == 'ff0100':
		return devices.Webcam()
	elif Class == 'e00101':
		return devices.Bluetooth()
	elif Class == '060101':
		return devices.Scanner()
	elif Class == '0d0000':
		return devices.Fingerprintreader()
	elif Class == '020205':
		return devices.Threegcard()
	elif Class == 'ffffff':
		return devices.Unknown()


def getObjectFromType(Type):
	from hclient import devices
	if Type == 'soundcard':
		return devices.Soundcard()
	elif Type == 'wifi':
		return devices.Wifi()
	elif Type == 'videocard':
		return devices.Videocard()
	elif Type == 'printer':
		return devices.Printer()
	elif Type == 'webcam':
		return devices.Webcam()
	elif Type == 'bluetooth':
		return devices.Bluetooth()
	elif Type == 'scanner':
		return devices.Scanner()
	elif Type == 'acquisition-card':
		return devices.Acquisitioncard()
	elif Type == 'fingerprint-reader':
		return devices.Fingerprintreader()
	elif Type == '3G-card':
		return devices.Threegcard()
	elif Type == 'ethernet-card':
		return devices.Ethernetcard()
	elif Type == 'sd-card-reader':
		return devices.Sdcardreader()


def addLeadingZero(string):
	if len(string) == 1:
		return '0'+string
	else:
		return string


_types = {
	'0403'	: 	{
		'type'		: 'soundcard',
		'controller': 'soundcards'
		},
	'0280'	:	{
		'type'		: 'wifi',
		'controller': 'wifi'
		},
	'0200'	:	{
		'type'		: 'ethernet-card',
		'controller': 'ethernetcards'
		},
	'0300'	: 	{
		'type'		: 'videocard',
		'controller': 'videocards'
		},
	'0400'	: 	{
		'type'		: 'acquisition-card',
		'controller': 'acquisitioncards'
		},
	'0401'	: 	{
		'type'		: 'acquisition-card',
		'controller': 'acquisitioncards'
		},
	'0480'	: 	{
		'type'		: 'acquisition-card',
		'controller': 'acquisitioncards'
		},
	'0805'	: 	{
		'type'		: 'sd-card-reader',
		'controller': 'sdcardreaders'
		},
	'070100'	: 	{
		'type'		: 'printer',
		'controller': 'printers'
		},
	'070101'	: 	{
		'type'		: 'printer',
		'controller': 'printers'
		},
	'070102'	: 	{
		'type'		: 'printer',
		'controller': 'printers'
		},
	'070103'	: 	{
		'type'		: 'printer',
		'controller': 'printers'
		},
	'0701ff'	: 	{
		'type'		: 'printer',
		'controller': 'printers'
		},
	'e00101'	: 	{
		'type'		: 'bluetooth',
		'controller': 'bluetooth'
		},
	'020205'	: 	{
		'type'		: '3G-card',
		'controller': 'threegcards'
		},
	'0e0100'	: 	{
		'type'		: 'webcam',
		'controller': 'webcams'
		},
	'ff0100'	: 	{
		'type'		: 'webcam',
		'controller': 'webcams'
		},
	'060101'	: 	{
		'type'		: 'scanner',
		'controller': 'scanners'
		},
	'0d0000'	: 	{
		'type'		: 'fingerprint-reader',
		'controller': 'fingerprintreaders'
		},
	'ffffff'	: 	{
		'type'		: 'unknown',
		'controller': 'unknown'
		}
	}


def getTypes():
	"""Return the list of types."""
	types = []
	for Class,struct in _types.iteritems():
		if struct['type'] not in types:
			types.append(struct['type'])
	return types


def getType(Class):
	"""Get the type from the Class id."""
	if isinstance(Class, int):
		Class = "%04x" % Class
	Classes = _types.keys()
	if Class in Classes:
		return _types[Class]['type']
	return None


def getClassFromType(Type):
	"""Return the class from the type."""
	for Class,struct in _types.iteritems():
		if struct['type'] == Type:
			return Class


def getController(Class):
	"""Get the controller from the Class id."""
	if isinstance(Class, int):
		Class = "%04x" % Class
	Classes = _types.keys()
	if Class in Classes:
		return _types[Class]['controller']
	return None


#: Regular expression object to parse ``lspci`` output value with
#: string and numeric names.
_CLASS = re.compile(r"^(.+)\s+\[([0-9a-f]+)\]$")


def parse_lspci(lspci_output):
	"""Iterate parsed output of ``lspci -vmmnnk``.

	For each device a dictionary is yielded, with the keys being the
	tags of ``lspci`` output.  The values are strings, except for the
	following keys:

	  ``Class``, ``Vendor``, ``Device``, ``SVendor``, ``SDevice``
	    a tuple of string and numeric names
	  ``Module``
	    a list of strings naming all modules

	See the ``lspci(8)`` man page for description of the tags found.
	"""
	device = {}
	for line in lspci_output.split("\n"):
		if not line:
			if device:
				yield device
				device = {}
			continue
		tag, value = line.split("\t", 1)
		assert tag[-1] == ":"
		tag = tag[:-1]
		if tag != "Module" and tag in device:
			raise AssertionError("duplicated device tag %r" % tag)
		if tag in ("Class", "Vendor", "Device", "SVendor", "SDevice"):
			match = _CLASS.match(value)
			device[tag] = (match.group(1), int(match.group(2), 16))
		elif tag == "Module":
			device.setdefault(tag, []).append(value)
		else:
			device[tag] = value
	if device:
		yield device


def get_lspci_data():
	"""Run ``lspci -vmmnnk`` and return output parsed by `parse_lspci`."""
	process = subprocess.Popen(("lspci", "-vmmnnk"), stdout=subprocess.PIPE,
							   stderr=subprocess.PIPE)
	return parse_lspci(process.communicate()[0])


#: Regular expression matching a row of ``lsusb`` output.
_LSUSB_ROW = re.compile(r"^\s*((?:[a-zA-Z:]+ )*[a-zA-Z:]+)\s+((?:[^\s](?:.*[^\s])?)?)\s*$")
#: Regular expression matching value of ``idVendor`` and similar fields.
_NAMED_USBID = re.compile(r"^0x([a-zA-Z0-9]{4})\s*(.*)\s*$")
#: Regular expression matching value of ``bInterfaceClass`` and similar fields.
_USBCLASS = re.compile(r"^([0-9]+)\s*(.*)\s*$")


def parse_lsusb(lsusb_output):
	"""Iterate parsed output of ``lsusb -v``.

	For each device a dictionary is yielded.
	"""
	device = {}
	for line in lsusb_output.split("\n"):
		line = line.strip()
		if not line:
			continue
		if line.startswith("Bus "):
			if device:
				yield device
			device = {}
			continue
		match = _LSUSB_ROW.match(line)
		if not match:
			continue
		tag, value = match.group(1), match.group(2)
		if tag in ("idVendor", "idProduct"):
			key = tag[2:].lower()
			res = _NAMED_USBID.match(value)
			if res:
				device[key + "Id"] = res.group(1)
				device[key + "Name"] = res.group(2)
		else:
			try:
				key = {"bInterfaceClass": "class",
					   "bInterfaceSubClass": "subclass",
					   "bInterfaceProtocol": "protocol"}[tag]
			except KeyError:
				continue
			else:
				res = _USBCLASS.match(value)
				if res:
					device[key + "Id"] = "%02x" % int(res.group(1))
					device[key + "Name"] = res.group(2).strip()
	if device:
		yield device


def get_lsusb_data():
	"""Run ``lsusb -v`` and return output parsed by `parse_lsusb`."""
	process = subprocess.Popen(("lsusb", "-v"), stdout=subprocess.PIPE,
							   stderr=subprocess.PIPE)
	return parse_lsusb(process.communicate()[0])


def createDevices(pci_devices=None, usb_devices=None):
	"""Return a dictionary of device objects.

	The optional *pci_devices* and *usb_devices* are used if set
	instead of return values of `get_lspci_data` and `get_lsusb_data`.
	"""
	devices = {}
	if pci_devices is None:
		pci_devices = get_lspci_data()
	if usb_devices is None:
		usb_devices = get_lsusb_data()
	for pci_device in pci_devices:
		# TODO it would be more elegant to use ints here 
		device_class = "%04x" % pci_device["Class"][1]
		dev = getObject(device_class)
		if not dev:
			continue
		dev.setType(getType(pci_device["Class"][1]))
		dev.setBus("PCI")
		dev.setVendorId("%04x" % pci_device["Vendor"][1])
		dev.setProductId("%04x" % pci_device["Device"][1])
		if "SVendor" in pci_device:
			dev.setSubVendorId("%04x" % pci_device["SVendor"][1])
			dev.setSubsystemVendor(pci_device["SVendor"][0])
		if "SDevice" in pci_device:
			dev.setSubProductId("%04x" % pci_device["SDevice"][1])
			dev.setSubsystemName(pci_device["SDevice"][0])
		dev.setModel(pci_device["Device"][0])
		dev.kernel = KERNEL_VERSION
		if "Rev" in pci_device:
			dev.setModel("%s (rev %s)" % (dev.getModel(), pci_device["Rev"]))
		if "Driver" in pci_device:
			dev.setDriver(pci_device["Driver"])
		key = "p_%s:%s" % (dev.getVendorId(), dev.getProductId())
		devices[key] = [dev, device_class, "insert", "0"]
	for device in usb_devices:
		classcode = "".join((device["classId"],
							 device["subclassId"],
							 device["protocolId"]))
		#get the USB object
		dev = getObject(classcode)
		if not dev:
			continue
		dev.setType(getType(classcode))
		dev.setBus("USB")
		dev.setVendorId(device["vendorId"])
		dev.setInterface("USB")
		dev.setProductId(device["productId"])
		dev.setModel(device["productName"])
		dev.kernel = KERNEL_VERSION
		key = "u_%s:%s" % (dev.getVendorId(), dev.getProductId())
		devices[key] = [dev, classcode, "insert", "0"]
	return devices


# Local Variables:
# indent-tabs-mode: t
# python-guess-indent: nil
# python-indent: 4
# tab-width: 4
# End:
