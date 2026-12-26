#!/bin/bash
# freeze.sh: the set of part files the final picture and the page are made from. Stops the fitter's round, copies dense/out to dense/frozen, cuts exactly that set open into dense/out_cut.
. ~/shop/env.sh; cd ~/machine/dense; mkdir -p ~/render/fit frozen; touch ~/render/fit/PAUSE; cp -p out/*.npz frozen/ && python slot.py geo python -u cutset.py --folder frozen --out out_cut
(cd frozen; date -u; md5sum *.npz; du -sh .) | tee frozen/SET.txt
