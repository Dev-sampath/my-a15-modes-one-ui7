#!/sbin/sh
# Optional pre-install hook. Runs before files are installed.
#
# Interlock example: if `depends` is set in module.prop and the parent module
# is not installed, abort the install with a clear message instead of leaving
# a half-working module behind.
#
#   if [ -n "$DEPENDS" ] && ! magisk --module-id "$DEPENDS" ls 2>/dev/null; then
#       abort "This module requires the '$DEPENDS' module to be installed first."
#   fi

MODPATH="${0%/*}"
