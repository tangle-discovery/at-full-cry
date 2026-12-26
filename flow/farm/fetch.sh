# the farm brings back only what a job has changed: copies of what other jobs have written so far
mkdir -p flow/results/now; for f in port_slot.json twogas_one_L0.json twogas_two_L0.json twogas_one_L1.json twogas_two_L1.json $(cd flow/results; ls window_*.npz iso_*.json orifice_*.json poppet_*.json ejector_11_L0.json 2>/dev/null); do [ -f flow/results/$f ] && cp flow/results/$f flow/results/now/$f; done; ls flow/results/now | tr '\n' ' '; date
for s in w r; do [ -f flowrun/e40_$s/series.npz ] && cp flowrun/e40_$s/series.npz flow/results/now/e40_$s.npz; done
ls -la --time-style=+%H:%M flowrun/w*.npz | cut -c20-
