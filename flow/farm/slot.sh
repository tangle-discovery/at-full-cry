# plane slot against free-streamline theory; one card
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; cd flow; python slot_test.py all 2>&1 | grep --line-buffered -v Warp
