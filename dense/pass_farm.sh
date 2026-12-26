#!/bin/bash
# Passages of the cylinders on the farm: exact test, then the grid test of both sides and of the planted hole. Results in farmpass/ and passages.json
mkdir -p farmpass; rm -f passages.json; export SLOT_HELD=1; r=0
python passages.py > farmpass/exact.txt 2>&1 & a=$!
for q in right left planted; do python passages.py flood .1 $q > farmpass/$q.txt 2>&1 & p="$p $!"; done
for k in $a $p; do wait $k || r=1; done; tail -n 3 farmpass/*.txt; cp passages.json farmpass/
need() { for f in "$@"; do [ -s "$f" ] || { echo "RESULT MISSING: $f"; r=1; }; done; }          # a job that ends well has all its results
need farmpass/passages.json
for q in exact right left planted; do need farmpass/$q.txt; grep -q "^passages: clean" farmpass/$q.txt || { echo "no clean end: $q"; r=1; }; done; exit $r
