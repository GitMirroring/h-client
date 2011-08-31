# -*- coding: utf-8 -*-
# h-client, a client for an h-source server (such as http://www.h-node.com)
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


def getKernel():
	"""Return the kernel version."""
	process = subprocess.Popen(("uname", "-r"), stdout=subprocess.PIPE)
	output = process.communicate()[0]
	return output.replace("\n", "")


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


def getDrivers(devices):
	"""Find the driver used by lspci and usb devices"""
	for key,dev in devices.iteritems():
		if key[0] == 'p':
			vendorid_productid = key[2:]
			lspci = subprocess.Popen(['lspci', '-nnk'], stdout=subprocess.PIPE,)

			grep1 = subprocess.Popen(['grep', vendorid_productid, "-A", "2"], stdin=lspci.stdout, stdout=subprocess.PIPE,)

			grep2 = subprocess.Popen(['grep', 'driver'], stdin=grep1.stdout, stdout=subprocess.PIPE,)

			output = grep2.communicate()[0]
			if output:
				output = output.replace("\n","")
				dr = re.match('(.*)\:\s*(.*)',output,re.I)
				if dr:
					dev[0].setDriver(dr.group(2))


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
	Classes = _types.keys()
	if Class in Classes:
		return _types[Class]['controller']
	return None


def createDevices():
	# TODO: don't do it
	from hclient.hlibrary import _TMP_DIR
	devices = {}
	errors = []
	#parse the poutput of the lspci command
	if not os.system('lspci -vmmnn > %s/temp' % _TMP_DIR):
		f = open(_TMP_DIR + '/temp','r')
		while 1:
			row = f.readline()

			if not row:
				break

			#get the slot
			if row.find('Slot') != -1:
				#get the class
				row = f.readline().rstrip("\n")
				if row:
					cl = re.match('Class\:(.*)\[(.*)\]',row,re.I)
					if cl:
						#get the object
						dev = getObject(cl.group(2))
						if dev:
							#set the type attribute of the device object
							dev.setType(getType(cl.group(2)))
							#get the vendorid
							row = f.readline().rstrip("\n")
							if row:
								vn = re.match('Vendor\:(.*)\[(.*)\]',row,re.I)
								if vn:
									dev.setVendorId(vn.group(2).lstrip("\t"))
									#get the productid
									row = f.readline().rstrip("\n")
									if row:
										pr = re.match('Device\:(.*)\[(.*)\]',row,re.I)
										if pr:
											dev.setProductId(pr.group(2).lstrip("\t"))
											dev.setModel(pr.group(1).lstrip("\t"))

											dev.setKernel(getKernel())
											row = f.readline().rstrip("\n")
											if row:
												rv = re.match('Rev\:[\s]*(.*)',row,re.I)
												if not rv:
													row = f.readline().rstrip("\n")
													if row:
														rv = re.match('Rev\:[\s]*(.*)',row,re.I)
														if not rv:
															row = f.readline().rstrip("\n")
															if row:
																rv = re.match('Rev\:[\s]*(.*)',row,re.I)
																if rv:
																	dev.setModel(dev.getModel()+" (rev "+rv.group(1)+")")
														else:
															dev.setModel(dev.getModel()+" (rev "+rv.group(1)+")")
												else:
													dev.setModel(dev.getModel()+" (rev "+rv.group(1)+")")

											devices['p_' + dev.getVendorId() + ':' + dev.getProductId()] = [dev,cl.group(2),'insert','0']

										else:
											errors.append('the lspci -vmmnn output is not a standard output, some products row not found')
								else:
									errors.append('the lspci -vmmnn output is not a standard output, some vendors row not found')
					else:
						errors.append('the lspci -vmmnn output is not a standard output, some class row not found')

		f.close()
	else:
		errors.append('tmp folder not writable')

	#parse the output of the lsusb command
	if not os.system('lsusb -v > %s/temp' % _TMP_DIR):
		f = open(_TMP_DIR + '/temp','r')

		deviceDict = {}

		keyNumber = 0
		usbDeviceIsFound = 'N'

		while 1:
			row = f.readline()
			crow = row.replace("\n","").lstrip().rstrip()

			if not row:
				break

			#clear pid and vid if a new device has been found
			if row.find('Device Descriptor:') != -1 and row.find('HID Device Descriptor:') == -1:
				usbDeviceIsFound = 'N'
				keyNumber = keyNumber + 1
				keyString = str(keyNumber)
				deviceDict[keyString] = {}

			#find the vendor
			if crow.find('idVendor') != -1:
				#print crow
				res = re.match('idVendor(.*)0x([a-zA-Z0-9]{4})(.*)',crow,re.I)
				if res:
					deviceDict[keyString]['vendorId'] = res.group(2).lstrip().rstrip()
					deviceDict[keyString]['vendorName'] = res.group(3).lstrip().rstrip()

			#find the product
			if crow.find('idProduct') != -1:
				#print crow
				res = re.match('idProduct(.*)0x([a-zA-Z0-9]{4})(.*)',crow,re.I)
				if res:
					deviceDict[keyString]['productId'] = res.group(2).lstrip().rstrip()
					deviceDict[keyString]['productName'] = res.group(3).lstrip().rstrip()

			if usbDeviceIsFound == 'N':
				#find the class
				if crow.find('bInterfaceClass') != -1:
					#print crow
					res = re.match('bInterfaceClass([\s]*)([0-9]*)(.*)',crow,re.I)
					if res:
						cl = hex(int(res.group(2).lstrip().rstrip()))
						deviceDict[keyString]['classId'] = addLeadingZero(cl[2:])
						deviceDict[keyString]['className'] = res.group(3).lstrip().rstrip()

				#find the subclass
				if crow.find('bInterfaceSubClass') != -1:
					#print crow
					res = re.match('bInterfaceSubClass([\s]*)([0-9]*)(.*)',crow,re.I)
					if res:
						cl = hex(int(res.group(2).lstrip().rstrip()))
						deviceDict[keyString]['subclassId'] = addLeadingZero(cl[2:])
						deviceDict[keyString]['subclassName'] = res.group(3).lstrip().rstrip()

				#find the protocol
				if crow.find('bInterfaceProtocol') != -1:
					#print crow
					res = re.match('bInterfaceProtocol([\s]*)([0-9]*)(.*)',crow,re.I)
					if res:
						cl = hex(int(res.group(2).lstrip().rstrip()))
						deviceDict[keyString]['protocolId'] = addLeadingZero(cl[2:])
						deviceDict[keyString]['protocolName'] = res.group(3).lstrip().rstrip()

						currentClassCode = str(deviceDict[keyString]['classId'])+str(deviceDict[keyString]['subclassId'])+str(deviceDict[keyString]['protocolId'])

						if getObject(currentClassCode) and currentClassCode != 'ffffff':
							usbDeviceIsFound = 'Y'

		f.close();

		#create the USB devices
		for key,value in deviceDict.iteritems():
			Class = str(value['classId']) + str(value['subclassId']) + str(value['protocolId'])

			#get the USB object
			dev = getObject(Class)
			if dev:
				dev.setType(getType(Class))
				dev.setVendorId(value['vendorId'])
				dev.setInterface('USB')
				dev.setProductId(value['productId'])
				dev.setModel(value['productName'])

				dev.setKernel(getKernel())

				devices['u_' + dev.getVendorId() + ':' + dev.getProductId()] = [dev,Class,'insert','0']

	else:
		errors.append('tmp folder not writable')

	getDrivers(devices)
	return devices, errors


# Local Variables:
# indent-tabs-mode: t
# python-guess-indent: nil
# python-indent: 4
# tab-width: 4
# End:
