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
italian translations
"""


from __future__ import absolute_import



TRANSLATIONS = {}

ENTRIES_HELP_TEXT = {
		"type"	:	{
				"all"	:	"Choose the type of the device if it is wrong. You can change the type only if the device has not been inserted in the detabase yet.",
			},
		"model_name"	:	{
				"all"	:	"Write here the model name obtained by the lspci command (for PCI devices) or lsusb command (for USB devices)",
			},
		"other_names"	:	{
				"all"	:	"Add here the device name as written on the device itself or on the device box. Add it only if it is different from the model name already inserted inside the above entry. Add the new name in such a way that there is one name per row.",
			},
		"distribution"	:	{
				"all"	:	"Choose the GNU/Linux distribution used for the test. Only distributions that are considered fully free can be used to test the hardware that will be submitted to h-node.",
			},
		"it_works"	:	{
				"all"	:	"Does it work with free software?",

				"videocard"	:	"How does it work with free software? You can also specify if the 3D acceleration works or not with the free driver.",

				"printer"	:	"Choose the compatibility with free software.\n\n There are three levels:\n - Class A (Full): all device functions and features are supported\n - Class B (Partial): printing supported but possibly at limited speed or print quality; scanning and/or faxing on some multifunction devices may not be supported\n - Class C (None): the printer does not work with free software",

				"scanner"	:	"Choose the compatibility with free software.\n\n There are three levels:\n - Class A (Full): all device functions and features are supported\n - Class B (Partial): scanning supported but possibly at limited speed or quality; some other features may not be supported\n - Class C (None): the scanner does not work with free software",
			},
		"it_tracks_users"	:	{
				"all"	:	"test it_tracks_users",

				"printer"	:	"test it_tracks_users",

			},
		"vendorid_productid"	:	{
				"all"	:	"test vendorid_productid",

				"printer"	:	"test vendorid_productid",
			},
		"subtype"	:	{
				"all"	:	"test subtype",

				"printer"	:	"test subtype",
			},
		"year"	:	{
				"all"	:	"test comm_year",

				"printer"	:	"test comm_year",
			},
		"interface"	:	{
				"all"	:	"test comm_year",

				"printer"	:	"test comm_year",
			},
		"kernel_libre"	:	{
				"all"	:	"test comm_year",

				"printer"	:	"test comm_year",
			},
		"driver"	:	{
				"all"	:	"test comm_year",

				"printer"	:	"test comm_year",
			},
	}

