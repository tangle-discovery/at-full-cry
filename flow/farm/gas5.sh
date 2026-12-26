# moment of opening with exact ring edges, and the orifice taken apart; one card
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun; cd flow
python orifice_look.py 1.2 2>&1 | grep --line-buffered -v "Warp"; python -u gas3d_test.py crack shut 2>&1 | grep --line-buffered -v "Warp"; python orifice_look.py 2 2>&1 | grep --line-buffered -v "Warp"
