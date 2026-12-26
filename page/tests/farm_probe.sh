#!/bin/bash
# what a browser would find on the farm; changes nothing
pwd; cat /etc/os-release | head -2; for c in node npm chromium google-chrome firefox micromamba pip python3 Xvfb vulkaninfo; do printf '%s: ' $c; command -v $c || echo none; done
ls /usr/share/vulkan/icd.d /etc/vulkan/icd.d /usr/share/glvnd/egl_vendor.d 2>/dev/null; ldconfig -p | grep -i "libEGL_nv\|libGLX_nv\|libnvidia-gl\|libnss3\|libatk-1\|libgbm" | head
env | cut -d= -f1 | grep -i "farm\|cuda\|nvidia" ; curl -sI -m 8 https://registry.npmjs.org/three | head -1; curl -sI -m 8 https://cdn.playwright.dev | head -1; curl -sI -m 8 https://conda.anaconda.org/conda-forge/linux-64/repodata.json.zst | head -1; ls ~/shop /work/shop /opt 2>/dev/null | head -20; df -h . | tail -1
