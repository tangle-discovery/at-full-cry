# Working contract (for everyone building this repo)
- `machine.json` is the only place a dimension lives. Change it only by adding or correcting with a source and a tag; note the change in decisions.jsonl.
- Axes in CAD: millimetres, origin at rail level on the engine centreline under the MAIN (second) driving axle; +X forward (toward the stack), +Y to the engine's left, +Z up. GLB for the page: metres, same axes rotated to Y up (X forward, Y up, Z to the right).
- Driver axles at x = +83, 0, -83 in. Left-hand crank leads the right by 90 deg. Crank angle theta: 0 = right piston at front dead centre, positive = running forward.
- Every number is tagged published / measured / computed / assumed.
- Ownership: physics/ and page/ = lead; cad/ drawings/ parts.csv = CAD; validation/data sources/ knowledge.md = records; analysis/ tolerances/ = strength. Do not edit another owner's files; tell the lead.
- Commit only your own paths, often: `git add <paths> && git commit -m "..." -- <paths>`. If the index is locked, wait and retry. The author is preset; never add names, emails, or machine addresses.
- Source scans are in ~/src/img (page images) and ~/src/rag, ~/src/ia (OCR text). Pages: k343-k347 = RAG Mech. Ed. July 1914; r110-r115 = March 1915; e_nN = Feb 1914 page N+57; cN = June 1917 page N+281.
- archive.org page image: https://archive.org/download/<ID>/page/n<N>_w2000.jpg (retry, truncates sometimes).
- 8 cores shared by five workers: at most 2 heavy threads each. Keep commands near a minute; run independent ones in parallel.
