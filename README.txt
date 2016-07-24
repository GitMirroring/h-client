
== Introduction ==

h-client, a client for an h-source server (such as https://h-node.org)


== Requirements ==

* a free GNU/Linux distribution
* Python 2.6 or 2.7 (3.x not supported yet)
* Distribute (packaged as python-distribute or python2-distribute)
* PycURL
* PyGTK
* pciutils (for lspci)
* usbutils (for lsusb)

If PycURL is not found, setup.py will install it.

For development these tools are used by included Makefile:

* pyflakes
* pylint
* pep8
* coverage

To make translation files or to use translations when installing from
SVN GNU Make and Gettext are also needed.

== Installation ==

Extract the tarball inside a folder of your filesystem.

Move to the just extracted folder.

Optionally run the following command to prepare translation files:

make

Type the following command to install the package:

python ./setup.py install --user

On Parabola GNU/Linux and other systems where python is Python 3, use
the python2 command instead.

Instead of the --user option installing to ~/.local, you may use
--prefix to specify different path prefix to use.

== Use the client ==

Type the following command:

~/.local/bin/h-client

or add the directory to PATH (e.g. by adding "export
PATH=~/.local/bin:$PATH" to ~/.bashrc) and type "h-client".

You may need to do the following if you receive a "KeyError: 'hclient/mo/.'" error

cd ~/.local/lib/python2.7/site-packages

then unpack content of file hclient-....egg into directory with the same name as file.

== Unit tests ==

To run the unit tests of h-client, type the following command:

python ./setup.py test

or, to also get HTML report of which statements were run:

make check

== Translating ==

To add a translation, add its language code xx_YY (as used in the LANG
environment variable) to the L10N variable in the Makefile.  Run
"make" and edit po/xx_YY.po to include translations.  Run "make" again
to use the translation for running the program or to update it with
texts changed in the program.


h-client, a client for an h-source server (such as https://h-node.com)
Copyright (C) 2011  Antonio Gallo


h-client is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

h-client is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with h-client.  If not, see <http://www.gnu.org/licenses/>.

