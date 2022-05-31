;; To use this GNU Guix manifest, run 'guix shell' at the root of the
;; checkout.

(specifications->manifest
 (list
  ;; Base utilities.
  "make" "findutils" "which"

  ;; Core dependencies.
  "gdk-pixbuf"
  "gtk+"
  "pciutils"
  "python-wrapper"
  "python-pycurl"
  "python-pygobject"
  "usbutils"

  ;; Documentation.
  "gettext"

  ;; Development.
  "python-coverage"
  "python-pep8"
  "python-pyflakes"
  "python-pylint"))
