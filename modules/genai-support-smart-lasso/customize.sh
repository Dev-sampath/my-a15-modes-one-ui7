#!/system/bin/sh
# Interlock (dependency) check.
[ -d /data/adb/modules/genai-support-spot-fixer ] 2>/dev/null || \
    abort "This module requires the 'genai-support-spot-fixer' module to be installed first."
