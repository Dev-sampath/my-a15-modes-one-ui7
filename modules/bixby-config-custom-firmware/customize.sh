#!/system/bin/sh
# Interlock (dependency) check.
[ -d /data/adb/modules/bixby-support-long-key-service ] 2>/dev/null || \
    abort "This module requires the 'bixby-support-long-key-service' module to be installed first."
