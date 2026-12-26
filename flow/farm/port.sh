# steady port again with the mended solver
python -u port_slot.py all 2>&1 | grep --line-buffered -v "Warp\|^layer" | cut -c1-900
