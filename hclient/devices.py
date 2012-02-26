# -*- coding: utf-8 -*-
# h-client, a client for an h-source server (such as http://www.h-node.org/)
# Copyright (C) 2011  Antonio Gallo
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
Classes representing devices for h-client.
"""


from __future__ import absolute_import

import htmlentitydefs

from hclient.machine import userDistribution


class Device(object):

	#: List of options for the howItWorks entry.
	_howItWorksOptions = ['yes','no']

	#: List of subtypes.
	_subtypes = []

	#: list of options for the entry "Does it adopt any technique to track users?"
	_it_tracks_users_options = []
	
	#: Allowed years of commercialization.
	_years = [
		'not-specified',
		'2011',
		'2010',
		'2009',
		'2008',
		'2007',
		'2006',
		'2005',
		'2004',
		'2003',
		'2002',
		'2001',
		'2000',
		'1999',
		'1998',
		'1997',
		'1996',
		'1995',
		'1994',
		'1993',
		'1992'
	]

	#: List of allowed interfaces.
	_interfaces = []

	_status = True

	errors = []

	#: A sequence of device classes used for this type of devices.
	classes = ()

	# TODO: document what the "type name" is, since it's not the class
	# name used in Python.

	#: Type name used for this device.
	type_name = ""

	#: Controller name at h-source.
	controller = ""

	def __init__(self):
		self._post = {}
		self._type = ''
		self._vendor = ''
		self._model = ''
		self._otherNames = []
		self._kernel = ''
		self._distributions = [userDistribution()]
		self._interface = 'not-specified'
		self._year = 'not-specified'
		self._vendorId = ''
		self._productId = ''
		self._howItWorks = ''
		self._driver = ''
		self._description = ''
		self._subtype = 'not-specified'
		self._it_tracks_users = 'not-specified'
		self._icon = 'unknown.png'
		self._subsystemVendor = ''
		self._subsystemName = ''
		self._subVendorId = ''
		self._subProductId = ''
		self._bus = ''

	def setPost(self):
		self._post['model'] = self._model
		#self._post['other_names'] = self._otherNames.replace("\n","\r\n")
		self._post['other_names'] = self.createOtherNamesEntry().replace("\n","\r\n")
		self._post['kernel'] = self._kernel
		self._post['distribution'] = self.createDistroEntry()
		self._post['comm_year'] = self._year
		self._post['pci_id'] = self._vendorId + ':' + self._productId
		self._post['interface'] = self._interface
		self._post['description'] = self._description.replace("\n","\r\n")
		self._post['driver'] = self._driver

	def htmlentitiesDecode(self,string):
		"""Replace HTML entities with UTF-8 characters."""
		for entity,code in htmlentitydefs.name2codepoint.iteritems():
			string = string.replace("&"+entity+";",unichr(code))
			string = string.replace("&#039;","'")
		return string.encode('utf-8')

	def createOtherNamesEntry(self):
		"""Create the other_names entry."""

		if self._bus == "PCI" and self._subVendorId:
			self._otherNames.append("%s:%s\t%s\t%s" % (self._subVendorId,self._subProductId,self._subsystemVendor,self._subsystemName))
		
		cleanNames = []
		for name in self._otherNames:
			if name:
				cleanNames.append(name.strip())

		cleanNames = set(cleanNames)

		names = "\n".join(cleanNames)
		
		return names
		
		
	def createDistroEntry(self):
		"""Create the distribution entry."""
		cleanDistros = []
		for distro in self._distributions:
			cleanDistros.append(distro.lstrip().rstrip())

		#remove duplicates
		cleanDistros = list(set(cleanDistros))
		#sort the elements
		cleanDistros = sorted(cleanDistros)

		dis = ' , '.join(cleanDistros)
		#correct a strange python behaviour
		if dis != '':
			if dis[0] == ' , ':
				dis = dis[3:]
		return dis

	def addDistribution(self,distroName):
		"""Add a distribution."""
		self._distributions.append(distroName)

	def addOtherName(self,newName):
		"""Add a subsystem name."""
		subCode = "%s:%s" % (self._subVendorId,self._subProductId)
		if subCode not in newName:
			self._otherNames.append(newName)

	def addOtherNames(self,otherNamesList):
		"""Add many subsystem names.

		otherNamesList: comma separated list of names (type: string)."""
		otherNames = otherNamesList.split('\n')
		for otherName in otherNames:
			self.addOtherName(otherName)
		
	def addDistributions(self,distroList):
		"""Add many distributions.

		distroList: comma separated list of distros (type: string)."""
		distros = distroList.split(',')
		for distro in distros:
			self.addDistribution(distro)

	def getBus(self):
		return self._bus

	def getSubtype(self):
		return self._subtype

	def getItTracksUsers(self):
		return self._it_tracks_users

	def getItTracksUsersOptions(self):
		return self._it_tracks_users_options
		
	def getSubtypes(self):
		return self._subtypes

	def getHowItWorksOptions(self):
		return self._howItWorksOptions

	def getInterfaces(self):
		return self._interfaces

	def getYears(self):
		return self._years

	def getType(self):
		return self._type

	def getVendor(self):
		return self._vendor

	def getModel(self):
		return self._model

	def getOtherNames(self):
		return self._otherNames

	@property
	def kernel(self):
		"""Version number of first kernel with which the device was tested."""
		return self._kernel

	@kernel.setter
	def kernel(self, value):
		"""Set kernel version."""
		# TODO validate it, since not all values are allowed
		self._kernel = value

	def getDistributions(self):
		return self._distributions

	def getInterface(self):
		return self._interface

	def getYear(self):
		return self._year

	def getVendorId(self):
		return self._vendorId

	def getProductId(self):
		return self._productId

	def getHowItWorks(self):
		return self._howItWorks

	def getDriver(self):
		return self._driver

	def getDescription(self):
		return self._description

	def getIcon(self):
		return self._icon

	def getSubsystemVendor(self):
		return self._subsystemVendor
		
	def getSubsystemName(self):
		return self._subsystemName

	def getSubVendorId(self):
		return self._subVendorId

	def getSubProductId(self):
		return self._subProductId

	def setBus(self,bus):
		self._bus = bus

	def setType(self,ttype):
		self._type = ttype

	def setItTracksUsers(self,it_tracks_users):
		self._it_tracks_users = it_tracks_users

	def setVendor(self,vendor):
		self._vendor = vendor

	def setModel(self,model):
		self._model = model

	def setOtherNames(self,otherNames):
		self._otherNames = otherNames

	def setDistributions(self,distributions):
		self._distributions = distributions

	def setInterface(self,interface):
		self._interface = interface

	def setYear(self,year):
		self._year = year

	def setVendorId(self,vendorId):
		self._vendorId = vendorId

	def setProductId(self,productId):
		self._productId = productId

	def setHowItWorks(self,howItWorks):
		self._howItWorks = howItWorks

	def setDriver(self,driver):
		self._driver = driver

	def setDescription(self,description):
		self._description = description

	def setSubtype(self,subtype):
		self._subtype = subtype

	def setIcon(self,icon):
		self._icon = icon

	def setSubsystemVendor(self,subsystemVendor):
		self._subsystemVendor = subsystemVendor
		
	def setSubsystemName(self,subsystemName):
		self._subsystemName = subsystemName

	def setSubVendorId(self,subVendorId):
		self._subVendorId = subVendorId

	def setSubProductId(self,subProductId):
		self._subProductId = subProductId

	def getStatus(self):
		return self._status

	def getPost(self):
		return self._post

class Videocard(Device):

	_interfaces = ['not-specified','PCI','AGP','PCI-E','ISA','MCA','VLB']
	_howItWorksOptions = ['works_with_3D','works_without_3D','does_not_work']

	classes = (0x0300,)
	type_name = "videocard"
	controller = "videocards"

	def __init__(self):
		super(Videocard, self).__init__()
		self._type = 'videocard'
		self._howItWorks = 'does_not_work'
		self._icon = 'videocard.png'

	def setPost(self):
		super(Videocard, self).setPost()
		self._post['video_card_works'] = self._howItWorks

class Wifi(Device):

	_interfaces = ['not-specified','USB','PCI','PCI-E','mini-PCI','mini-PCI-E','ExpressCard','PC-Card']

	classes = (0x0280,)
	type_name = "wifi"
	controller = "wifi"

	def __init__(self):
		super(Wifi, self).__init__()
		self._type = 'wifi'
		self._howItWorks = 'no'
		self._icon = 'wifi.png'

	def setPost(self):
		super(Wifi, self).setPost()
		self._post['wifi_works'] = self._howItWorks

class Soundcard(Device):

	_interfaces = ['not-specified','PCI','ISA','USB','Firewire','Parallel','PCI-E','PCMCIA']

	classes = (0x0403,)
	type_name = "soundcard"
	controller = "soundcards"

	def __init__(self):
		super(Soundcard, self).__init__()
		self._type = 'soundcard'
		self._howItWorks = 'no'
		self._icon = 'soundcard.png'

	def setPost(self):
		super(Soundcard, self).setPost()
		self._post['sound_card_works'] = self._howItWorks

class Printer(Device):

	_interfaces = ['not-specified','USB','Serial','Parallel','Firewire','SCSI','Ethernet']
	_howItWorksOptions = ['A-Full','B-Partial','C-None']
	_subtypes = ['not-specified','laser','inkjet','other']
	_it_tracks_users_options = ['not-specified','no','yes']

	classes = (0x070100, 0x070101, 0x070102, 0x070103, 0x0701ff)
	type_name = "printer"
	controller = "printers"

	def __init__(self):
		super(Printer, self).__init__()
		self._type = 'printer'
		self._howItWorks = 'C-None'
		self._icon = 'printer.png'

	def setPost(self):
		super(Printer, self).setPost()
		self._post['compatibility'] = self._howItWorks
		self._post['subtype'] = self._subtype
		self._post['it_tracks_users'] = self._it_tracks_users


class Scanner(Device):

	_interfaces = ['not-specified','USB','Serial','Parallel','Firewire','SCSI','Ethernet']
	_howItWorksOptions = ['A-Full','B-Partial','C-None']

	classes = (0x060101,)
	type_name = "scanner"
	controller = "scanners"

	def __init__(self):
		super(Scanner, self).__init__()
		self._type = 'scanner'
		self._howItWorks = 'C-None'
		self._icon = 'scanner.png'

	def setPost(self):
		super(Scanner, self).setPost()
		self._post['compatibility'] = self._howItWorks

class Threegcard(Device):

	_interfaces = ['not-specified','USB','PCI','PCI-E','mini-PCI','mini-PCI-E','ExpressCard','PC-Card']

	classes = (0x020205,)
	type_name = "3G-card"
	controller = "threegcards"

	def __init__(self):
		super(Threegcard, self).__init__()
		self._type = '3G-card'
		self._howItWorks = 'no'
		self._icon = '3G-card.png'

	def setPost(self):
		super(Threegcard, self).setPost()
		self._post['wifi_works'] = self._howItWorks

class Webcam(Device):

	_interfaces = ['not-specified','USB','Firewire','Parallel','Wifi','Serial']

	classes = (0x0e0100, 0xff0100)
	type_name = "webcam"
	controller = "webcams"

	def __init__(self):
		super(Webcam, self).__init__()
		self._type = 'webcam'
		self._howItWorks = 'no'
		self._icon = 'webcam.png'

	def setPost(self):
		super(Webcam, self).setPost()
		self._post['webcam_works'] = self._howItWorks

class Bluetooth(Device):

	_interfaces = ['not-specified','USB','PCI','PCI-E','mini-PCI','mini-PCI-E','ExpressCard','PC-Card']

	classes = (0xe00101,)
	type_name = "bluetooth"
	controller = "bluetooth"

	def __init__(self):
		super(Bluetooth, self).__init__()
		self._type = 'bluetooth'
		self._howItWorks = 'no'
		self._icon = 'bluetooth.png'

	def setPost(self):
		super(Bluetooth, self).setPost()
		self._post['bluetooth_works'] = self._howItWorks

class Acquisitioncard(Device):

	_interfaces = ['not-specified','USB','PCI','PCI-E','mini-PCI','mini-PCI-E','ExpressCard','PC-Card','Firewire','Parallel','Serial']

	classes = (0x0400, 0x0401, 0x0480)
	type_name = "acquisition-card"
	controller = "acquisitioncards"

	def __init__(self):
		super(Acquisitioncard, self).__init__()
		self._type = 'acquisition-card'
		self._howItWorks = 'no'
		self._icon = 'acquisition-card.png'

	def setPost(self):
		super(Acquisitioncard, self).setPost()
		self._post['compatibility'] = self._howItWorks

class Fingerprintreader(Device):

	_interfaces = ['not-specified','USB','PCI','PCI-E','mini-PCI','mini-PCI-E','ExpressCard','PC-Card','Firewire','Parallel','Serial']

	classes = (0x0d0000,)
	type_name = "fingerprint-reader"
	controller = "fingerprintreaders"

	def __init__(self):
		super(Fingerprintreader, self).__init__()
		self._type = 'fingerprint-reader'
		self._howItWorks = 'no'
		self._icon = 'fingerprint-reader.png'

	def setPost(self):
		super(Fingerprintreader, self).setPost()
		self._post['fingerprint_works'] = self._howItWorks


class Ethernetcard(Device):

	_interfaces = ['not-specified','USB','PCI','PCI-E','mini-PCI','mini-PCI-E','ExpressCard','PC-Card','Firewire','Parallel','Serial']

	classes = (0x0200,)
	type_name = "ethernet-card"
	controller = "ethernetcards"

	def __init__(self):
		super(Ethernetcard, self).__init__()
		self._type = 'ethernet-card'
		self._howItWorks = 'no'
		self._icon = 'ethernet-card.png'

	def setPost(self):
		super(Ethernetcard, self).setPost()
		self._post['ethernet_card_works'] = self._howItWorks

class Sdcardreader(Device):

	_interfaces = ['not-specified','USB','PCI','PCI-E','mini-PCI','mini-PCI-E','ExpressCard','PC-Card','Firewire','Parallel','Serial']

	classes = (0x0805,)
	type_name = "sd-card-reader"
	controller = "sdcardreaders"

	def __init__(self):
		super(Sdcardreader, self).__init__()
		self._type = 'sd-card-reader'
		self._howItWorks = 'no'
		self._icon = 'sd-card-reader.png'

	def setPost(self):
		super(Sdcardreader, self).setPost()
		self._post['sd_card_works'] = self._howItWorks

class Unknown(Device):

	_interfaces = ['not-specified','USB']

	classes = (0xffffff),

	type_name = "unknown"
	controller = "unknown"

	def __init__(self):
		super(Unknown, self).__init__()
		self._type = 'unknown'
		self._howItWorks = 'no'
		self._icon = 'unknown.png'


#: Dictionary mapping a device class to a subclass of `Device`.
_CLASS_TO_DEVICE = {}


def _get_device(func):
	"""A decorator returning a `Device` subclass for which the
	decorated function returns `True`.

	The decorated function gets the checked subclass in its first
	argument and the arguments passed to the outer function in the
	rest of its arguments.

	The result is cached.

	If *func* returns `False` for all subclasses of `Device`, then
	`None` is returned.
	"""
	cache = {}

	def inner(*args, **kwargs):
		key = (tuple(args), tuple(sorted(kwargs.iteritems())))
		try:
			return cache[key]()
		except KeyError:
			for subclass in Device.__subclasses__():
				if func(subclass, *args, **kwargs):
					cache[key] = subclass
					return subclass()
		return None

	return inner


@_get_device
def get_device_for_class(subclass, class_):
	"""Return a `Device` object of type used for a class of devices.

	The argument is an `int` specifying the device class.  Its
	typically a two octet number for PCI devices or a three octet
	number for USB devices.

	If no subclass of `Device` handles this device class, `None` is
	returned.
	"""
	return class_ in subclass.classes


@_get_device
def get_device_for_type(subclass, type_):
	"""Return a `Device` subclass of type name specified in argument.

	If no subclass of `Device` handles this type, `None` is returned.
	"""
	return subclass.type_name == type_


def get_types():
	"""Return a sequence of type names used for `Device` subclasses."""
	types = []
	for subclass in Device.__subclasses__():
		types.append(subclass.type_name)
	return types


def get_type_for_class(class_):
	"""Return the type name of specified PCI device class.

	If no type is known to handle this class, `None` is returned.
	"""
	for subclass in Device.__subclasses__():
		if class_ in subclass.classes:
			return subclass.type_name


def get_class_for_type(type_):
	"""Return a PCI device class for specified type name.

	If no class is known to be used for this type, `None` is returned.
	"""
	for subclass in Device.__subclasses__():
		if type_ == subclass.type_name and subclass.classes:
			return subclass.classes[0]


# Local Variables:
# indent-tabs-mode: t
# python-guess-indent: nil
# python-indent: 4
# tab-width: 4
# End:
