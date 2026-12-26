# The pictures

Renders of our own solids (Blender 4.2, Cycles). None is a photograph, and nothing shown here has been built in metal. The shape of the engine is what `dense/out` holds. The place, the weather, the dirt and the wear are invented; so is every colour, since the photographs of No. 1737 are black and white.

**Which engine a picture shows.** The final pictures are `side1914`, `quarter` (also laid down as `hero`), `front`, `gear`, `linkage`, `cab`, `cutaway` and `cylinder`, each as `NAME.png` (3840 wide) and `NAME-1600.jpg`. `NAME.json` holds the commit and the fingerprint of the solids. Pictures of earlier engines, the old film and the scripts that made them have been taken out; they stand in the history of the repository. There is no film of the present engine.

## From solids to picture

```
python make.py                                     # in the main folder: dense/out
python renders/make.py                             # every still, 3840 wide, on the cards; or: python renders/make.py quarter cab --w 1920 --spp 128
python renders/make.py --check                     # do the pictures that lie here show the set that stands in dense/out?
```

`renders/make.py` takes the fingerprint of the set (number of pieces, sha256 over all shapes, names and places) before it sends anything, and refuses a picture made from another one. The fingerprint, camera, size and samples stand beside each picture in `NAME.json`. For the cut pictures `dense/cutset.py` runs first, and the fingerprint is that of the whole set they were cut from.

| shot | what it shows |
|---|---|
| `side1914` | from the place of the 1914 photograph, by the camera fitted in `validation/photo` |
| `quarter`, `front` | from ahead, engine's right |
| `gear`, `linkage` | along the rods; the valve gear |
| `cab` | from the tender's footplate |
| `cutaway`, `cylinder` | cut lengthwise; cylinder and valve chest. The water is no piece of the machine: `waterline.py` floods the space between the boiler's own sheets behind the cut, as high as it stands in the gauge glass, one of the solids (that level is assumed) |

### The finals: exactly what to run

```
python renders/make.py hero --commit HASH --solids FOLDER                                      # first: the page waits for hero.png and hero.json
python renders/make.py side1914 front gear linkage cab cutaway cylinder --commit HASH --solids FOLDER --together
python renders/make.py --check --commit HASH --solids FOLDER                                   # every line must say: this set
```

3840 wide, 512 samples. HASH is the full hash of the named commit, FOLDER its fitted solids (`dense/out` if left out). The scripts and tables sent are those of the commit itself, whatever lies in the folders at that moment; that the solids are the ones it builds is vouched for by whoever names them, and their fingerprint is written down. A picture of other solids is refused. Every JSON, PNG and `-1600.jpg` carries the hash. `send.sh` cuts the solids on the farm (`dense/cutset.py`) before `cutaway` and `cylinder`. Each job works in a folder of its own there and clears it (`stage.sh`).

### Prepared, but no result shown

The scripts also hold cameras for the erecting floor (`erecting`), for all pieces laid out (`apart`, `apart_near`) and for films (`rods`, `running`, `valves`, `build`; `film.sh`, `film.py`, `motion.mjs`, `valves.py`, `says.py`). No picture or film of the present engine has been made with them, and the film commands have never been run from start to end in their present form.

### The blind test

`judge.py` lays photographs and pictures side by side under neutral numbers: same width, tones, grain and jpeg, road numbers blurred in both; the key goes to another folder. The photographs are in the public domain or CC0; `judge.json` names each file on Wikimedia Commons. None is in this repository. The test itself has not been held: nobody outside has judged these pictures.

`land_right`, `land_line` and `land_ahead` with `--engine 0` draw the place alone.

Files: `shots.py` cameras; `shot.py` one job; `engine.py` reads the set; `mats.py` surfaces; `land.py` the line; `vapour.py` steam and smoke; `wear.py` runs and flung oil; `waterline.py` water in the cut boiler; `floor.py`, `sequence.py`, `apart.py`, `film.py` for what is only prepared; `finish.py` glow, grain, contrast, a little warmth.

## What the surfaces follow

Tool marks lie along the axis a piece was turned on, or lengthwise when it was planed. Cast pieces have sand skin, unevenness and a parting line, forged ones scale, by the word "made" in `dense/notes`. Threads are cut in the shader, with a run-out. Edges are broken by a shader that costs no triangles. Brown brake dust lies on wheels and trucks, dust thins with height, soot lies behind the stack, water runs go down. These are rules, not copies of the real No. 1737. The boiler jacket is dull because the photograph in *Engineering*, 4 August 1916, p. 98, shows no mirror image in it.

Where a cause can be found among the solids, the mark starts there: lime and dirty water below washout plugs, sand traps, pipe unions and hand rail posts, oil flung in the plane of the crank pins. How much each one weeps is chosen by chance with a fixed seed. Paint is worn to bright iron on hand rails and steps. Lumps in the firebox are rounded and roughened for the picture by up to about a tenth of their size; the solids stay as they are.

In the cab only what a hand is on is bright. Rods are rubbed on the flats and hold old oil in the flutes. The pale circle at the tyre joint and round the hub is in the photograph of No. 1737 in *Engineering*, 4 August 1916, p. 98; that it is paint, and its colour, is assumed.

**Steam and smoke are painted, not computed**: shape, thickness and drift are chosen by eye. Read from the solids is only where they come out. The pump's exhaust leaves by the stack, because its pipe leads into the smokebox.

## The place

Invented: a double track in a bare late autumn wood, no real spot, in sunshine. Skies and ground textures are from Poly Haven (CC0); `found.py` fetches them, `found.json` lists each with address, licence and sha256. Trees, grass, stones, and ties are made by the scripts. Photographs of preserved engines on Wikimedia Commons were looked at for brightness and dirt; none is in the repository.
