# -*- coding: utf-8 -*-
# h-client, a client for an h-source server (such as http://www.h-node.org/)
# Copyright (C) 2011  Antonio Gallo
# Copyright (C) 2012  Michał Masłowski  <mtjm@mtjm.eu>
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


"""Classes providing information about specific device types.

They are used as singletons, don't instantiate them.
"""


DEFAULT_INTERFACES = ("not-specified", "USB", "PCI", "PCI-E", "mini-PCI",
					"mini-PCI-E", "ExpressCard", "PC-Card")
MOST_INTERFACES = ("not-specified", "USB", "PCI", "PCI-E", "mini-PCI",
				"mini-PCI-E", "ExpressCard", "PC-Card", "Firewire",
				"Parallel", "Serial")


class DeviceType(object):

	"""Base class for device type objects."""

	#: Tuple of options for the "how it works" field.
	how_it_works = ("yes", "no")
	default_how_it_works = "no"
	#: Tuple of device subtypes.
	subtypes = ()
	#: Tuple of options for the "it tracks users" field.
	tracks_users = ()
	#: Tuple of years of commercialization.
	years = tuple([None] + range(2012, 1991, -1))
	#: Tuple of interface types.
	interfaces = ()
	#: A sequence of device classes used for this type of devices.
	classes = ()
	# TODO: document what the "type name" is, since it's not the class
	# name used in Python.
	#: Type name used for this device.
	type_name = ""
	#: Controller name at h-source.
	controller = ""
	#: Icon name.
	icon = "unknown.png"

	def __init__(self):
		"""Error, since this class shouldn't be instantiated."""
		raise TypeError("DeviceType instantiated")

	@classmethod
	def post_data(self, device):
		"""Return additional data to send when reporting a *device* of
		this type."""
		return device


class VideoCard(DeviceType):

	"""Video card."""

	interfaces = ("not-specified", "PCI", "AGP", "PCI-E", "ISA", "MCA", "VLB")
	how_it_works_ = ("works_with_3D", "works_without_3D", "does_not_work")
	default_how_it_works = "does_not_work"
	classes = (0x0300,)
	type_name = "videocard"
	controller = "videocards"
	icon = "videocard.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(VideoCard, self).post_data(device)
		data["video_card_works"] = device._howItWorks
		return data


class Wifi(DeviceType):

	"""Wi-fi card."""

	interfaces = DEFAULT_INTERFACES
	classes = (0x0280,)
	type_name = "wifi"
	controller = "wifi"
	icon = "wifi.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(Wifi, self).post_data(device)
		data["wifi_works"] = device._howItWorks
		return data


class SoundCard(DeviceType):

	"""Sound card."""

	interfaces = ("not-specified", "PCI", "ISA", "USB", "Firewire",
				"Parallel", "PCI-E", "PCMCIA")
	classes = (0x0403,)
	type_name = "soundcard"
	controller = "soundcards"
	icon = "soundcard.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(SoundCard, self).post_data(device)
		data["sound_card_works"] = device._howItWorks
		return data


class Printer(DeviceType):

	"""Printer."""

	interfaces = ("not-specified", "USB", "Serial", "Parallel", "Firewire",
				"SCSI", "Ethernet")
	how_it_works = ("A-Full", "B-Partial", "C-None")
	default_how_it_works = "C-None"
	subtypes = ("not-specified", "laser", "inkjet", "other")
	tracks_users = ("not-specified", "no", "yes")
	classes = (0x070100, 0x070101, 0x070102, 0x070103, 0x0701ff)
	type_name = "printer"
	controller = "printers"
	icon = "printer.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(Printer, self).post_data(device)
		data["compatibility"] = device._howItWorks
		data["subtype"] = device._subtype
		data["it_tracks_users"] = device._it_tracks_users
		return data


class Scanner(DeviceType):

	"""Scanner."""

	interfaces = ("not-specified", "USB", "Serial", "Parallel", "Firewire",
				"SCSI", "Ethernet")
	how_it_works = ("A-Full", "B-Partial", "C-None")
	default_how_it_works = "C-None"
	classes = (0x060101,)
	type_name = "scanner"
	controller = "scanners"
	icon = "scanner.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(Scanner, self).post_data(device)
		data["compatibility"] = device._howItWorks
		return data


class ThreeGCard(DeviceType):

	"""3G Card."""

	interfaces = DEFAULT_INTERFACES
	classes = (0x020205,)
	type_name = "3G-card"
	controller = "threegcards"
	icon = "3G-card.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(ThreeGCard, self).post_data(device)
		data["wifi_works"] = device._howItWorks
		return data


class Webcam(DeviceType):

	"""Web cam."""

	interfaces = ("not-specified", "USB", "Firewire", "Parallel", "Wifi",
				"Serial")
	classes = (0x0e0100, 0xff0100)
	type_name = "webcam"
	controller = "webcams"
	icon = "webcam.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(Webcam, self).post_data(device)
		data["webcam_works"] = device._howItWorks
		return data


class Bluetooth(DeviceType):

	"""Bluetooth."""

	interfaces = DEFAULT_INTERFACES
	classes = (0xe00101,)
	type_name = "bluetooth"
	controller = "bluetooth"
	icon = "bluetooth.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(Webcam, self).post_data(device)
		data["bluetooth_works"] = device._howItWorks
		return data


class AcquisitionCard(DeviceType):

	"""Acquisition card."""

	interfaces = MOST_INTERFACES
	classes = (0x0400, 0x0401, 0x0480)
	type_name = "acquisition-card"
	controller = "acquisitioncards"
	icon = "acquisition-card.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(AcquisitionCard, self).post_data(device)
		data["compatibility"] = device._howItWorks
		return data


class FingerprintReader(DeviceType):

	"""Fingerprint reader."""

	interfaces = MOST_INTERFACES
	classes = (0x0d0000,)
	type_name = "fingerprint-reader"
	controller = "fingerprintreaders"
	icon = "fingerprint-reader.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(FingerprintReader, self).post_data(device)
		data["fingerprint_works"] = device._howItWorks
		return data


class EthernetCard(DeviceType):

	"""Ethernet card."""

	interfaces = MOST_INTERFACES
	classes = (0x0200,)
	type_name = "ethernet-card"
	controller = "ethernetcards"
	icon = "ethernet-card.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(EthernetCard, self).post_data(device)
		data["ethernet_card_works"] = device._howItWorks
		return data


class SDCardReader(DeviceType):

	"""SD card reader."""

	interfaces = MOST_INTERFACES
	classes = (0x0805,)
	type_name = "sd-card-reader"
	controller = "sdcardreaders"
	icon = "sd-card-reader.png"

	@classmethod
	def post_data(self, device):
		"""Add additional data for this device type."""
		data = super(SDCardReader, self).post_data(device)
		data["sd_card_works"] = device._howItWorks
		return data


class Unknown(DeviceType):

	interfaces = ("not-specified", "USB")
	classes = (0xffffff),
	type_name = "unknown"
	controller = "unknown"
	icon = "unknown.png"


# Local Variables:
# indent-tabs-mode: t
# python-guess-indent: nil
# python-indent: 4
# tab-width: 4
# End:
