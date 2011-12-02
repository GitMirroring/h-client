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


from __future__ import absolute_import

import os
import urllib
from xml.dom import minidom
import tempfile

import pycurl

from hclient.odict import OrderedDict
from hclient import devices
from hclient import machine


# TODO: remove the directory on exit
_TMP_DIR = tempfile.mkdtemp()


class Mycurl:

	"""A class to carry out HTTP requests using PycURL."""

	_post = None

	def __init__(self,domain):
		"""Set the domain."""
		self.contents = ''
		self.setDomain(domain)

	def getStatus(self):
		return self._status

	def setDomain(self,domain):
		self.domain = domain
		#check if the trailing slash is present
		if len(self.domain) > 1:
			if self.domain[len(self.domain)-1] != '/':
				self.domain += '/'

	def getDomain(self):
		return self.domain

	def setPost(self,post):
		self._post = post

	def body_callback(self, buf):
		self.contents = self.contents + buf

	def perform(self,requestUri = ''):
		"""Perform the HTTP request."""
		self.url = self.domain + requestUri;
		#print self.url
		self.contents = ''
		c = pycurl.Curl()
		c.setopt(c.URL, self.url)
		c.setopt(pycurl.COOKIEFILE, _TMP_DIR + '/cookies.txt')
		c.setopt(pycurl.COOKIEJAR, _TMP_DIR + '/cookies.txt')
		if self._post != None:
			c.setopt(c.POSTFIELDS, urllib.urlencode(self._post))
		c.setopt(c.WRITEFUNCTION, self.body_callback)

		try:
			c.perform()
			result = True
		except:
			result = False

		#print c.getinfo(c.HTTP_CODE)
		#result = False
		#if c.getinfo(c.HTTP_CODE) == 200:
			#result = True

		c.close()
		return result

class Client:

	_status = True
	errors = []

	def __init__(self, url = ""):

		self.request = Mycurl(url)

		#: An `OrderedDict` of distros which the server allows to be
		#: listed as tested with the device.
		self.allowedDistros = OrderedDict((
			('blag_90001','BLAG 90001'),
			('blag_120000','BLAG 120000'),
			('dragora_1_1','Dragora 1.1'),
			('dragora_2_0','Dragora 2.0 Ardi'),
			('dynebolic_2_5_2','Dynebolic 2.5.2 DHORUBA'),
			('dynebolic_3_0_X','Dyne:III 3.0.X MUNIR'),
			('gnewsense_2_3','gNewSense 2.3 Deltah'),
			('gnewsense_3_0','gNewSense 3.0 Metad'),
			('musix_2_0','Musix GNU+Linux 2.0 R0'),
			('parabola','Parabola GNU/Linux'),
			('trisquel_3_5','Trisquel 3.5 Awen'),
			('trisquel_4_0','Trisquel 4.0 Taranis'),
			('trisquel_4_5','Trisquel 4.5 Slaine'),
			('trisquel_5_0','Trisquel 5.0 Dagda'),
			('ututo_xs_2009','UTUTO XS 2009'),
			('ututo_xs_2010','UTUTO XS 2010'),
			('venenux_0_8','VENENUX 0.8'),
			('venenux_0_8_2','VENENUX-EC 0.8.2'))
		)

		# TODO: document how it's organized or use another class for it.

		#: A structure representing devices found on the system.
		self.devices = {}

	def distroIsAllowed(self,distroCode):
		"""Check if a distro code is allowed or not."""
		return distroCode in self.allowedDistros

	# TODO: probably storing whole URL would be more useful (could
	# support e.g. servers using HTTPS or a non-root path).
	@property
	def node(self):
		"""Domain of the h-source server used, followed by a slash."""
		return self.request.getDomain()

	@node.setter
	def node(self, domain):
		"""Change server."""
		self.request.setDomain(domain)

	def login(self, username, password):
		"""Log in."""
		self.request.setPost({'username' : username, 'password' : password})
		result = self.request.perform('users/login/en')
		self.request.setPost(None)
		if result:
			if self.isLogged():
				return True
			else:
				self.errors.append("wrong username or password")
		else:
			self.errors.append("unable to connect to server")

		return False

	def delete_temp_folder(self):
		"""Delete the temporary folder."""
		os.system('rm -fR %s' % _TMP_DIR)

	def logout(self):
		"""Log out."""
		result = self.request.perform('users/logout/en')

		if result:
			return True
		else:
			self.errors.append("unable to connect to server")
			return False

	def getUserInfo(self):
		"""Return info about the user logged."""
		result = self.request.perform('client/userinfo/en')

		if result:
			try:
				xmldoc = minidom.parseString(self.request.contents)
				status = xmldoc.getElementsByTagName("status")[0].childNodes[0].data

				username = ''
				token = ''
				groups = ''

				if status == 'logged':
					username = xmldoc.getElementsByTagName("username")[0].childNodes[0].data
					token = xmldoc.getElementsByTagName("token")[0].childNodes[0].data
					groups = xmldoc.getElementsByTagName("groups")[0].childNodes[0].data

				return {'status':status,'username':username,'token':token,'groups':groups}
			except:
				self.errors.append("the server is not up-to-date: unable to parse the xml database")
				return False
		else:
			self.errors.append("unable to connect to server")
			return False

	def isLogged(self):
		"""Return True if the user is logged, else return False."""
		info = self.getUserInfo()

		if info != False:
			if info['status'] == 'logged':
				return True

		return False

	def getLicenseNotice(self):
		"""Return the license info."""
		result = self.request.perform("client/licenseinfo/en");
		if result:
			try:
				xmldoc = minidom.parseString(self.request.contents)
				notice = xmldoc.getElementsByTagName("license_info")[0].childNodes[0].data.encode('utf-8')
				return notice
			except:
				self.errors.append("unable to connect to server")
				return False
		else:
			self.errors.append("unable to connect to server")
			return False

	def createDevices(self):
		self.devices = machine.createDevices()

	def changeType(self,deviceCode,nType):
		"""Change the type of a device.

		deviceCode: the code of the device
		nType: the new type of the device
		"""
		dev = devices.get_device_for_type(nType)

		if dev != None:
			dev.setModel(self.devices[deviceCode][0].getModel())
			dev.setOtherNames(self.devices[deviceCode][0].getOtherNames())
			dev.kernel = self.devices[deviceCode][0].kernel
			dev.setDistributions(self.devices[deviceCode][0].getDistributions())
			dev.setInterface(self.devices[deviceCode][0].getInterface())
			dev.setYear(self.devices[deviceCode][0].getYear())
			dev.setVendorId(self.devices[deviceCode][0].getVendorId())
			dev.setProductId(self.devices[deviceCode][0].getProductId())
			dev.setHowItWorks(self.devices[deviceCode][0].getHowItWorks())
			dev.setDriver(self.devices[deviceCode][0].getDriver())
			dev.setDescription(self.devices[deviceCode][0].getDescription())
			dev.setSubtype(self.devices[deviceCode][0].getSubtype())
			dev.setItTracksUsers(self.devices[deviceCode][0].getItTracksUsers())
			dev.setIcon(nType+".png")

			Class = devices.get_class_for_type(nType)
			self.devices[deviceCode][0] = dev
			self.devices[deviceCode][1] = Class
		

	def sync(self):
		"""Synchronize with the XML database."""
		#perform an http request
		self.request.contents = ''

		result = self.request.perform('download/all/en')
		#print result
		if result:
			
			#loop the found devices
			for key,dev in self.devices.iteritems():
				#find the class
				#Class = dev[1]
				vendorid_productid = key[2:]

				#reset the device params
				dev[2] = 'insert'
				dev[3] = '0'

				#parse the xml database
				try:
					xmldoc = minidom.parseString(self.request.contents)
					devices = xmldoc.getElementsByTagName("device")
					for device in devices:

						#check it is not a notebook
						deviceType = device.getElementsByTagName("type")[0].childNodes[0].data.encode('utf-8')

						if deviceType != 'notebook':
							code = device.getElementsByTagName("vendorid_productid")[0]
							if code.hasChildNodes():
								if code.childNodes[0].data == vendorid_productid:
									
									interface = device.getElementsByTagName("interface")[0].childNodes[0].data.encode('utf-8')

									if (dev[0].getInterface() == interface and interface == 'USB') or (interface != 'USB' and dev[0].getInterface() != 'USB'):
										
										if deviceType != dev[0].getType():
											self.changeType(key,deviceType)

										modelName = device.getElementsByTagName("model_name")[0].childNodes[0].data.encode('utf-8')
										distribution = device.getElementsByTagName("distribution")[0].childNodes[0].data.encode('utf-8')
										idDevice = device.getElementsByTagName("id")[0].childNodes[0].data.encode('utf-8')

										if deviceType == 'printer' or deviceType == 'scanner':
											works = device.getElementsByTagName("compatibility")[0].childNodes[0].data.encode('utf-8')

											if deviceType == 'printer':
												#set the subtype
												subtype = device.getElementsByTagName("subtype")[0].childNodes[0].data.encode('utf-8')
												dev[0].setSubtype(subtype)

												try:
													it_tracks_users = device.getElementsByTagName("it_tracks_users")[0].childNodes[0].data.encode('utf-8')
													dev[0].setItTracksUsers(it_tracks_users)
												except:
													pass
										else:
											works = device.getElementsByTagName("it_works")[0].childNodes[0].data.encode('utf-8')

										year = device.getElementsByTagName("year")[0].childNodes[0].data.encode('utf-8')

										if device.getElementsByTagName("other_names")[0].hasChildNodes():
											other_names = device.getElementsByTagName("other_names")[0].childNodes[0].data.encode('utf-8')

											dev[0].addOtherNames(other_names)
										else:
											dev[0].setOtherNames([])

										if device.getElementsByTagName("description")[0].hasChildNodes():
											description = device.getElementsByTagName("description")[0].childNodes[0].data.encode('utf-8')
											dev[0].setDescription(dev[0].htmlentitiesDecode(description))
										else:
											dev[0].setDescription('')

										if device.getElementsByTagName("kernel_libre")[0].hasChildNodes():
											kernel_libre = device.getElementsByTagName("kernel_libre")[0].childNodes[0].data.encode('utf-8')
											dev[0].kernel = kernel_libre

										if device.getElementsByTagName("driver")[0].hasChildNodes():
											driver = device.getElementsByTagName("driver")[0].childNodes[0].data.encode('utf-8')
											dev[0].setDriver(driver)
										else:
											dev[0].setDriver('')

										#print modelName
										dev[0].setModel(modelName)
										dev[0].setInterface(interface)
										dev[0].setDistributions([])
										dev[0].addDistributions(distribution)
										dev[0].setHowItWorks(works)
										dev[0].setYear(year)
										dev[2] = 'update'
										dev[3] = idDevice
				except:
					self.errors.append("the server is not up-to-date: unable to parse the xml database")
		else:
			self.errors.append("unable to connect to server")

		return result

	def submit(self,deviceCode = None):
		for key,dev in self.devices.iteritems():
			if key == deviceCode or deviceCode == None:
				dev[0].setPost()
				post = dev[0].getPost()

				#get the node controller
				controller = dev[0].controller

				#get the user info
				info = self.getUserInfo()
				token = info['token']

				post['from_client'] = 'yes'
				
				if dev[2] == 'update':

					post['id_hard'] = dev[3]
					post['updateAction'] = 'update'
					url = controller + '/update/en/' + token

				elif dev[2] == 'insert':

					post['insertAction'] = 'insert'
					url = controller + '/insert/en/' + token

				self.request.setPost(post)
				self.request.perform(url.encode('utf-8'))

				try:
					#parse the response
					xmldoc = minidom.parseString(self.request.contents)
					response = xmldoc.getElementsByTagName("status")[0].childNodes[0].data.encode('utf-8')

					notice = xmldoc.getElementsByTagName("notice")[0].childNodes[1].data.encode('utf-8')
					self.errors.append(notice.lstrip().rstrip())

					if response == 'executed':
						return True
					else:
						return False
				except:
					self.errors.append("wrong request")
					return False

# Local Variables:
# indent-tabs-mode: t
# python-guess-indent: nil
# python-indent: 4
# tab-width: 4
# End:
