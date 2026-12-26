"""fetch_photo.py: gets the page scan (public, archive.org) and cuts out the photograph as photo.png. The photograph itself is not kept in this repository."""
import urllib.request,io,os; from PIL import Image
U='https://archive.org/download/sim_railway-locomotives-and-cars_1914-07_88_7/page/leaf4_w3540.jpg'
im=Image.open(io.BytesIO(urllib.request.urlopen(U,timeout=120).read())).convert('L')
if im.width!=3540: im=im.resize((3540,round(im.height*3540/im.width)))
s=im.width/1423; im.crop([int(v*s) for v in (90,1270,1230,1587)]).save(os.path.dirname(os.path.abspath(__file__))+'/photo.png')
