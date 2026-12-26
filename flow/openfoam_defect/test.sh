#!/bin/bash
# bash flow/openfoam_defect/test.sh   builds the mend from source and runs the transpose test three ways. It must FAIL on the package as shipped and pass with either mend; the exit code is 0 only then.
D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); trap 'rm -rf "$W"' EXIT; F=${FOAM:-$HOME/shop/bin/foam}
bash "$D/build.sh" "$D/transposeTest.C" "$W/test" && bash "$D/build.sh" "$D/mend.C" "$W/mend.so" -shared || exit 2
mkdir -p "$W/box/system"; cd "$W/box"
echo 'FoamFile{version 2.0;format ascii;class dictionary;object controlDict;} application x;startFrom startTime;startTime 0;stopAt endTime;endTime 1;deltaT 1;writeControl timeStep;writeInterval 1;' > system/controlDict
echo 'FoamFile{version 2.0;format ascii;class dictionary;object fvSchemes;} ddtSchemes{default none;} gradSchemes{default none;} divSchemes{default none;} laplacianSchemes{default none;} interpolationSchemes{default none;} snGradSchemes{default none;}' > system/fvSchemes
echo 'FoamFile{version 2.0;format ascii;class dictionary;object fvSolution;}' > system/fvSolution
echo 'FoamFile{version 2.0;format ascii;class dictionary;object blockMeshDict;} vertices ((0 0 0)(1 0 0)(1 1 0)(0 1 0)(0 0 1)(1 0 1)(1 1 1)(0 1 1)); blocks (hex (0 1 2 3 4 5 6 7)(4 4 4) simpleGrading (1 1 1)); boundary (walls{type wall;faces ((0 3 2 1)(4 5 6 7)(0 1 5 4)(1 2 6 5)(2 3 7 6)(3 0 4 7));});' > system/blockMeshDict
"$F" blockMesh > mesh.txt 2>&1 || { tail -n 5 mesh.txt; exit 2; }
one() { echo "== $1"; shift; "$@" > out.txt 2>&1; r=$?; grep -E "entry|spin|ERROR|^WRONG|^right" out.txt; return $r; }
export FOAM_AS_SHIPPED=1; one "package as shipped" "$F" "$W/test"; a=$?
one "with mend.C of this folder" "$F" env LD_PRELOAD="$W/mend.so" "$W/test"; b=$?
unset FOAM_AS_SHIPPED; one "with the shop's foam command" "$F" "$W/test"; c=$?
if [ $a = 1 ] && [ $b = 0 ] && [ $c = 0 ]; then echo "defect present in the package, mended by both"; else echo "UNEXPECTED: exit codes $a $b $c, want 1 0 0"; exit 1; fi
