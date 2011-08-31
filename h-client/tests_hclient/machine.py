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


"""Tests for `hclient.machine`."""


import unittest


class KernelVersionTestCase(unittest.TestCase):

    """Tests for obtaining kernel version."""

    def test_single_line(self):
        """Check that kernel version takes single line"""
        from hclient.machine import getKernel
        self.assertFalse("\n" in getKernel())

    def test_major_version(self):
        """Check that obtained kernel version looks like Linux version"""
        from hclient.machine import getKernel
        version = getKernel()
        self.assertTrue(version.startswith("2.6.")
                        or version.startswith("3."))

    def test_constant(self):
        """Check that kernel version doesn't change while testing"""
        from hclient.machine import getKernel
        self.assertEqual(getKernel(), getKernel())


class DistroNameTestCase(unittest.TestCase):

    """Tests for obtaining distro name."""

    def test_nonempty(self):
        """Check that distro name is nonempty"""
        from hclient.machine import userDistribution
        self.assertTrue(userDistribution())
