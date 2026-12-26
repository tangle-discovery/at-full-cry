#!/bin/bash
# any browser script of the page on the farm, software or card: farm_do.sh SCRIPT ARGS   (GPU=1 for the card)
HERE=$(dirname $0); T=$PWD/tools; ls tools/browsers/chromium-*/chrome-linux*/chrome >/dev/null 2>&1 && [ -x tools/env/bin/python ] || bash $HERE/farm_browser.sh || exit 1
export FONTCONFIG_FILE=$T/env/etc/fonts/fonts.conf LD_LIBRARY_PATH=$T/env/lib PATH=$PATH:$T/node/bin __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json CHROME=$(ls -d $T/browsers/chromium-*/chrome-linux*/chrome | head -1); exec $T/env/bin/python "$@"
