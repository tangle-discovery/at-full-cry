#!/bin/bash
# A browser for the page on the farm, kept in this crew's own folder (./tools); nothing outside it is touched. Fails unless the browser starts.   farm run page-browser --cpus 4 --send page/tests/farm_browser.sh -- bash page/tests/farm_browser.sh
set -e -o pipefail; T=$PWD/tools; mkdir -p $T; export MAMBA_ROOT_PREFIX=$T/mamba PLAYWRIGHT_BROWSERS_PATH=$T/browsers
MM=$(command -v micromamba || ls ~/shop/bin/micromamba)
[ -x $T/env/bin/python ] || $MM create -y -q -r $T/mamba -p $T/env -c conda-forge python=3.12 numpy pillow pip fontconfig font-ttf-dejavu-sans-mono nss nspr atk-1.0 at-spi2-atk at-spi2-core libcups dbus expat libxcb libxkbcommon xorg-libx11 xorg-libxcomposite xorg-libxdamage xorg-libxext xorg-libxfixes xorg-libxrandr alsa-lib pango cairo glib libdrm > $T/env.log 2>&1 || { tail -20 $T/env.log; exit 1; }
again(){ for i in 1 2 3 4; do "$@" && return 0; echo "try $i of 4 failed: $1 $2 $3"; sleep 15; done; return 1; }
again $T/env/bin/python -m pip -q install --root-user-action=ignore playwright==1.49.1 || { echo "NO BROWSER: pip got nothing"; exit 1; }
again $T/env/bin/python -m playwright install chromium > $T/browser.log 2>&1 || true; tail -3 $T/browser.log
C=$(ls -d $T/browsers/chromium-*/chrome-linux*/chrome 2>/dev/null | head -1) || true; [ -n "$C" ] || { echo "NO BROWSER: the download did not come"; exit 1; }
export LD_LIBRARY_PATH=$T/env/lib; ! ldd $C | grep "not found" || { echo "NO BROWSER: libraries missing"; exit 1; }; $C --version
