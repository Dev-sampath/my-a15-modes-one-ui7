#!/system/bin/sh
MODDIR=${0%/*}

# Overlay the /optics vendor-optics backing mounted by the module.
# The optics_new folder must contain the modified optics contents.
mount --bind $MODDIR/optics_new /optics