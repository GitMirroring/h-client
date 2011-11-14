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

				"printer"	:	"Choose the compatibility level with free software.\n\n There are three levels:\n - Class A (Full): all device functions and features are supported\n - Class B (Partial): printing supported but possibly at limited speed or print quality; scanning and/or faxing on some multifunction devices may not be supported\n - Class C (None): the printer does not work with free software",

				"scanner"	:	"Choose the compatibility level with free software.\n\n There are three levels:\n - Class A (Full): all device functions and features are supported\n - Class B (Partial): scanning supported but possibly at limited speed or quality; some other features may not be supported\n - Class C (None): the scanner does not work with free software",
			},
		"it_tracks_users"	:	{
				"all"	:	"entry used only for printers",

				"printer"	:	"Some color laser printer models print yellow tracking dots on their output.\n\nThis is a list in progress of printer models that do or do not print yellow tracking dots on their output:\nhttps://www.eff.org/pages/list-printers-which-do-or-do-not-display-tracking-dots\n\nIn most cases, we are confident that the arrangement of dots is intentional and is intended to track users.\n\nPlease choose not-specified if your printer is not in the list or if you have verified that your printer does not print yellow dots",

			},
		"vendorid_productid"	:	{
				"all"	:	"the vendorid:productid code is a code used to univocally identify a chipset.",
			},
		"subtype"	:	{
				"all"	:	"entry used only for printers",

				"printer"	:	"the type of printing process",
			},
		"year"	:	{
				"all"	:	"write the year of commercialization of your device",
			},
		"interface"	:	{
				"all"	:	"choose the interface used by your device",
			},
		"kernel_libre"	:	{
				"all"	:	"the kernel libre used for the test",
			},
		"driver"	:	{
				"all"	:	"the free driver used",
			},
	}

