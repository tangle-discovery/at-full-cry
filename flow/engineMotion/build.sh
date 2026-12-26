#!/bin/bash
# builds libengineMotion.so for the packaged OpenFOAM 2412: bash build.sh OUTDIR
P=${FOAM_ENV:-$HOME/shop/mamba/envs/foam}; I=$P/include/OpenFOAM-2412/src; mkdir -p $1
g++ -std=c++17 -m64 -DOPENFOAM=2412 -DWM_DP -DWM_LABEL_SIZE=32 -O2 -DNoRepository -ftemplate-depth-100 -w -fPIC -shared $(for d in OpenFOAM OSspecific/POSIX finiteVolume meshTools dynamicMesh; do echo -I$I/$d/lnInclude; done) "$(dirname $0)/engineMotion.C" -L$P/lib -ldynamicMesh -lmeshTools -lOpenFOAM -o $1/libengineMotion.so
