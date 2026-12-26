#!/bin/bash
# bash build.sh SOURCE.C OUT [-shared]   compiles against the packaged OpenFOAM 2412
P=${FOAM_ENV:-$HOME/shop/mamba/envs/foam}; I=$P/include/OpenFOAM-2412/src
g++ -std=c++17 -m64 -DOPENFOAM=2412 -DWM_DP -DWM_LABEL_SIZE=32 -O1 -DNoRepository -ftemplate-depth-100 -w -fPIC $3 $(for d in OpenFOAM OSspecific/POSIX finiteVolume meshTools fileFormats surfMesh; do echo -I$I/$d/lnInclude; done) "$1" -L$P/lib -Wl,--unresolved-symbols=ignore-in-shared-libs -Wl,--no-as-needed -lcompressibleTurbulenceModels -lfiniteVolume -lmeshTools -lOpenFOAM -L$P/lib/dummy -lPstream -o "$2"
