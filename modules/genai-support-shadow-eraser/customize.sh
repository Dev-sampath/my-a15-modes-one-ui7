#!/system/bin/sh
# Interlock (dependency) check.
[ -d /data/adb/modules/genai-support-image-clipper ] 2>/dev/null || \
    abort "This module requires the 'genai-support-image-clipper' module to be installed first."
