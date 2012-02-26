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
Classes to manage the l10n
"""


from __future__ import absolute_import

import os
import locale

from hclient.l10n import en_EN


def getEntryHelp(entry,category):
	if category in en_EN.ENTRIES_HELP_TEXT[entry]:
		return en_EN.ENTRIES_HELP_TEXT[entry][category]
	else:
		return en_EN.ENTRIES_HELP_TEXT[entry]["all"]


