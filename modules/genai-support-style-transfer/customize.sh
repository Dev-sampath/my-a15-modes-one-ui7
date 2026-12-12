#!/system/bin/sh
# Interlock (dependency) check.
[ -d /data/adb/modules/genai-support-object-eraser ] 2>/dev/null || \
    abort "This module requires the 'genai-support-object-eraser' module to be installed first."
