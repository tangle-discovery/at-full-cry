#!/bin/bash
# farm run page-rate --gpus 1 --cpus 8 --send page/tests page/trial.html --get 'page-rate*' -- bash page/tests/farm_rate.sh page/trial.html
HERE=$(dirname $0); T=$PWD/tools; ls tools/browsers/chromium-*/chrome-linux*/chrome >/dev/null 2>&1 && [ -x tools/env/bin/python ] || bash $HERE/farm_browser.sh || exit 1   # the machine may have been replaced since: bring the browser again
 export FONTCONFIG_FILE=$T/env/etc/fonts/fonts.conf LD_LIBRARY_PATH=$T/env/lib PLAYWRIGHT_BROWSERS_PATH=$T/browsers __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json; ls /usr/share/glvnd/egl_vendor.d
for a in gl-egl vulkan; do echo "== $a"; ANGLE=$a $T/env/bin/python $HERE/frame_rate.py "$@" && exit 0; done; exit 1
