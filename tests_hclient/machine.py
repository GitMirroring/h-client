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


#: Output of ``lspci -vmmnnk`` for testing.
_LSPCI_OUTPUT = """Slot:	00:00.0
Class:	RAM memory [0500]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 Memory Controller [0547]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a2

Slot:	00:01.0
Class:	ISA bridge [0601]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 ISA Bridge [0548]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a2

Slot:	00:01.1
Class:	SMBus [0c05]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 SMBus [0542]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a2
Driver:	nForce2_smbus
Module:	i2c-nforce2

Slot:	00:02.0
Class:	USB Controller [0c03]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 OHCI USB 1.1 Controller [055e]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a2
ProgIf:	10
Driver:	ohci_hcd
Module:	ohci-hcd

Slot:	00:02.1
Class:	USB Controller [0c03]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 EHCI USB 2.0 Controller [055f]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a2
ProgIf:	20
Driver:	ehci_hcd
Module:	ehci-hcd

Slot:	00:04.0
Class:	USB Controller [0c03]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 OHCI USB 1.1 Controller [055e]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a2
ProgIf:	10
Driver:	ohci_hcd
Module:	ohci-hcd

Slot:	00:04.1
Class:	USB Controller [0c03]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 EHCI USB 2.0 Controller [055f]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a2
ProgIf:	20
Driver:	ehci_hcd
Module:	ehci-hcd

Slot:	00:06.0
Class:	IDE interface [0101]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 IDE Controller [0560]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a1
ProgIf:	8a
Driver:	pata_amd
Module:	pata_amd
Module:	ata_generic
Module:	pata_acpi
Module:	amd74xx
Module:	ide-pci-generic

Slot:	00:07.0
Class:	Audio device [0403]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 High Definition Audio [055c]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [8345]
Rev:	a1
Driver:	HDA Intel
Module:	snd-hda-intel

Slot:	00:08.0
Class:	PCI bridge [0604]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 PCI Bridge [0561]
Rev:	a2
ProgIf:	01

Slot:	00:09.0
Class:	SATA controller [0106]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 AHCI Controller [0554]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a2
ProgIf:	01
Driver:	ahci
Module:	ahci

Slot:	00:0a.0
Class:	Ethernet controller [0200]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 Ethernet [054c]
SVendor:	ASUSTeK Computer Inc. [1043]
SDevice:	Device [82b3]
Rev:	a2
Driver:	forcedeth
Module:	forcedeth

Slot:	00:0b.0
Class:	PCI bridge [0604]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 PCI Express Bridge [0562]
Rev:	a2
Driver:	pcieport
Module:	shpchp

Slot:	00:0c.0
Class:	PCI bridge [0604]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 PCI Express Bridge [0563]
Rev:	a2
Driver:	pcieport
Module:	shpchp

Slot:	00:0d.0
Class:	PCI bridge [0604]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 PCI Express Bridge [0563]
Rev:	a2
Driver:	pcieport
Module:	shpchp

Slot:	00:0e.0
Class:	PCI bridge [0604]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 PCI Express Bridge [0563]
Rev:	a2
Driver:	pcieport
Module:	shpchp

Slot:	00:0f.0
Class:	PCI bridge [0604]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 PCI Express Bridge [0563]
Rev:	a2
Driver:	pcieport
Module:	shpchp

Slot:	00:10.0
Class:	PCI bridge [0604]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 PCI Express Bridge [0563]
Rev:	a2
Driver:	pcieport
Module:	shpchp

Slot:	00:11.0
Class:	PCI bridge [0604]
Vendor:	nVidia Corporation [10de]
Device:	MCP67 PCI Express Bridge [0563]
Rev:	a2
Driver:	pcieport
Module:	shpchp

Slot:	00:18.0
Class:	Host bridge [0600]
Vendor:	Advanced Micro Devices [AMD] [1022]
Device:	Family 10h Processor HyperTransport Configuration [1200]

Slot:	00:18.1
Class:	Host bridge [0600]
Vendor:	Advanced Micro Devices [AMD] [1022]
Device:	Family 10h Processor Address Map [1201]

Slot:	00:18.2
Class:	Host bridge [0600]
Vendor:	Advanced Micro Devices [AMD] [1022]
Device:	Family 10h Processor DRAM Controller [1202]
Module:	amd64_edac_mod

Slot:	00:18.3
Class:	Host bridge [0600]
Vendor:	Advanced Micro Devices [AMD] [1022]
Device:	Family 10h Processor Miscellaneous Control [1203]
Module:	k10temp

Slot:	00:18.4
Class:	Host bridge [0600]
Vendor:	Advanced Micro Devices [AMD] [1022]
Device:	Family 10h Processor Link Control [1204]

Slot:	01:09.0
Class:	Network controller [0280]
Vendor:	Atheros Communications Inc. [168c]
Device:	AR922X Wireless Network Adapter [0029]
SVendor:	Atheros Communications Inc. [168c]
SDevice:	Device [2091]
Rev:	01
Driver:	ath9k
Module:	ath9k

Slot:	02:00.0
Class:	VGA compatible controller [0300]
Vendor:	nVidia Corporation [10de]
Device:	G71 [GeForce 7300 GS] [01df]
Rev:	a1
Driver:	nouveau
Module:	nouveau
Module:	nvidiafb

"""


_PARSED_LSPCI_OUTPUT = (
    {"Slot": "00:00.0",
     "Class": ("RAM memory", 0x500),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 Memory Controller", 0x0547),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a2"},
    {"Slot": "00:01.0",
     "Class": ("ISA bridge", 0x0601),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 ISA Bridge", 0x0548),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a2"},
    {"Slot": "00:01.1",
     "Class": ("SMBus", 0x0c05),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 SMBus", 0x0542),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a2",
     "Driver": "nForce2_smbus",
     "Module": ["i2c-nforce2"]},
    {"Slot": "00:02.0",
     "Class": ("USB Controller", 0x0c03),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 OHCI USB 1.1 Controller", 0x055e),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a2",
     "ProgIf": "10",
     "Driver": "ohci_hcd",
     "Module": ["ohci-hcd"]},
    {"Slot": "00:02.1",
     "Class": ("USB Controller", 0x0c03),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 EHCI USB 2.0 Controller", 0x055f),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a2",
     "ProgIf": "20",
     "Driver": "ehci_hcd",
     "Module": ["ehci-hcd"]},
    {"Slot": "00:04.0",
     "Class": ("USB Controller", 0x0c03),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 OHCI USB 1.1 Controller", 0x055e),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a2",
     "ProgIf": "10",
     "Driver": "ohci_hcd",
     "Module": ["ohci-hcd"]},
    {"Slot": "00:04.1",
     "Class": ("USB Controller", 0x0c03),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 EHCI USB 2.0 Controller", 0x055f),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a2",
     "ProgIf": "20",
     "Driver": "ehci_hcd",
     "Module": ["ehci-hcd"]},
    {"Slot": "00:06.0",
     "Class": ("IDE interface", 0x0101),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 IDE Controller", 0x0560),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a1",
     "ProgIf": "8a",
     "Driver": "pata_amd",
     "Module": ["pata_amd", "ata_generic", "pata_acpi", "amd74xx",
                "ide-pci-generic"]},
    {"Slot": "00:07.0",
     "Class": ("Audio device", 0x0403),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 High Definition Audio", 0x055c),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x8345),
     "Rev": "a1",
     "Driver": "HDA Intel",
     "Module": ["snd-hda-intel"]},
    {"Slot": "00:08.0",
     "Class": ("PCI bridge", 0x0604),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 PCI Bridge", 0x0561),
     "Rev": "a2",
     "ProgIf": "01"},
    {"Slot": "00:09.0",
     "Class": ("SATA controller", 0x0106),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 AHCI Controller", 0x0554),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a2",
     "ProgIf": "01",
     "Driver": "ahci",
     "Module": ["ahci"]},
    {"Slot": "00:0a.0",
     "Class": ("Ethernet controller", 0x0200),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 Ethernet", 0x054c),
     "SVendor": ("ASUSTeK Computer Inc.", 0x1043),
     "SDevice": ("Device", 0x82b3),
     "Rev": "a2",
     "Driver": "forcedeth",
     "Module": ["forcedeth"]},
    {"Slot": "00:0b.0",
     "Class": ("PCI bridge", 0x0604),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 PCI Express Bridge", 0x0562),
     "Rev": "a2",
     "Driver": "pcieport",
     "Module": ["shpchp"]},
    {"Slot": "00:0c.0",
     "Class": ("PCI bridge", 0x0604),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 PCI Express Bridge", 0x0563),
     "Rev": "a2",
     "Driver": "pcieport",
     "Module": ["shpchp"]},
    {"Slot": "00:0d.0",
     "Class": ("PCI bridge", 0x0604),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 PCI Express Bridge", 0x0563),
     "Rev": "a2",
     "Driver": "pcieport",
     "Module": ["shpchp"]},
    {"Slot": "00:0e.0",
     "Class": ("PCI bridge", 0x0604),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 PCI Express Bridge", 0x0563),
     "Rev": "a2",
     "Driver": "pcieport",
     "Module": ["shpchp"]},
    {"Slot": "00:0f.0",
     "Class": ("PCI bridge", 0x0604),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 PCI Express Bridge", 0x0563),
     "Rev": "a2",
     "Driver": "pcieport",
     "Module": ["shpchp"]},
    {"Slot": "00:10.0",
     "Class": ("PCI bridge", 0x0604),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 PCI Express Bridge", 0x0563),
     "Rev": "a2",
     "Driver": "pcieport",
     "Module": ["shpchp"]},
    {"Slot": "00:11.0",
     "Class": ("PCI bridge", 0x0604),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("MCP67 PCI Express Bridge", 0x0563),
     "Rev": "a2",
     "Driver": "pcieport",
     "Module": ["shpchp"]},
    {"Slot": "00:18.0",
     "Class": ("Host bridge", 0x0600),
     "Vendor": ("Advanced Micro Devices [AMD]", 0x1022),
     "Device": ("Family 10h Processor HyperTransport Configuration", 0x1200)},
    {"Slot": "00:18.1",
     "Class": ("Host bridge", 0x0600),
     "Vendor": ("Advanced Micro Devices [AMD]", 0x1022),
     "Device": ("Family 10h Processor Address Map", 0x1201)},
    {"Slot": "00:18.2",
     "Class": ("Host bridge", 0x0600),
     "Vendor": ("Advanced Micro Devices [AMD]", 0x1022),
     "Device": ("Family 10h Processor DRAM Controller", 0x1202),
     "Module": ["amd64_edac_mod"]},
    {"Slot": "00:18.3",
     "Class": ("Host bridge", 0x0600),
     "Vendor": ("Advanced Micro Devices [AMD]", 0x1022),
     "Device": ("Family 10h Processor Miscellaneous Control", 0x1203),
     "Module": ["k10temp"]},
    {"Slot": "00:18.4",
     "Class": ("Host bridge", 0x0600),
     "Vendor": ("Advanced Micro Devices [AMD]", 0x1022),
     "Device": ("Family 10h Processor Link Control", 0x1204)},
    {"Slot": "01:09.0",
     "Class": ("Network controller", 0x0280),
     "Vendor": ("Atheros Communications Inc.", 0x168c),
     "Device": ("AR922X Wireless Network Adapter", 0x0029),
     "SVendor": ("Atheros Communications Inc.", 0x168c),
     "SDevice": ("Device", 0x2091),
     "Rev": "01",
     "Driver": "ath9k",
     "Module": ["ath9k"]},
    {"Slot": "02:00.0",
     "Class": ("VGA compatible controller", 0x0300),
     "Vendor": ("nVidia Corporation", 0x10de),
     "Device": ("G71 [GeForce 7300 GS]", 0x01df),
     "Rev": "a1",
     "Driver": "nouveau",
     "Module": ["nouveau", "nvidiafb"]}
    )


class LspciParsingTestCase(unittest.TestCase):

    """Tests for getting data about PCI devices."""

    def test_parsing(self):
        """Check if example lspci output is parsed correctly"""
        from hclient.machine import parse_lspci
        self.assertEqual(tuple(parse_lspci(_LSPCI_OUTPUT)),
                         _PARSED_LSPCI_OUTPUT)
