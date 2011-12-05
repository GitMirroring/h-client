#!/usr/bin/env python2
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


"""
Script used to install h-client.
"""


from setuptools import setup, find_packages


VERSION = "0.0"
RELEASE = "0.0a0"


setup(
    name="hclient",
    version=RELEASE,
    author="Antonio Gallo",
    author_email="tonicucoz@h-node.com",
    url="https://savannah.nongnu.org/projects/h-client/",
    packages=find_packages(),
    package_data = {
        "": ["*.png", "*.mo"],
        },
    description="A client for an h-source server (such as http://www.h-node.com)",
#    long_description=open("README.txt").read(),
    license="GNU General Public License v3 or later",
    # TODO more classifiers
    classifiers=(
        "Development Status :: 3 - Alpha",
        "License :: OSI Approved :: GNU General Public License v3",
        "Programming Language :: Python",
        ),
    # not useful yet
    test_suite="tests_hclient.__init__",
    use_2to3=True,
    zip_safe=True,
    entry_points = {
        "console_scripts": "h-client = hclient.gtkclient:main",
        },
    install_requires=(
#        "pygtk",  # tries to get an old version
        "pycurl"
        ),
    )
