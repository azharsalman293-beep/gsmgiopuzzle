from pathlib import Path
import shutil
from PIL import Image, ImageDraw
root=Path(__file__).resolve().parents[2]
src=root/"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/hints"
targets=[("2021-12-02-another-door-hint.png",src/"2021-12-02-another-door-hint.png"),("2020-01-14-roses-are-red.png",src/"2020-01-14-roses-are-red.png"),("2020-08-02.png",src/"2020-08-02.png"),("2021-12-25-hint.png",src/"2021-12-25-hint.png"),("Naddiseo-puzzle.png",root/"raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png"),("puzzlehunt-puzzle.png",root/"raw/github/puzzlehunt-gsmgio-5btc-puzzle/working/puzzle.png")]
out=root/"experiments/144-rabbit-second-door-native-forensics/artifacts"
out.mkdir(parents=True,exist_ok=True)
images=[]
for name,p in targets:
    if not p.is_file(): raise SystemExit("Missing source: "+str(p))
    shutil.copy2(p,out/name)
    im=Image.open(p).convert("RGB")
    images.append((name,im))
out=root/"experiments/144-rabbit-second-door-native-forensics/artifacts"
out.mkdir(parents=True,exist_ok=True)
images=[]
for name in names:
    p=src/name
    if not p.is_file(): raise SystemExit("Missing source: "+str(p))
    shutil.copy2(p,out/name)
    im=Image.open(p).convert("RGB")
    images.append((name,im))
gap,label=24,28
sheet=Image.new("RGB",(sum(im.width for _,im in images)+gap*(len(images)+1),max(im.height for _,im in images)+label+2*gap),"white")
d=ImageDraw.Draw(sheet); x=gap
for name,im in images:
    d.text((x,gap),name,fill="black")
    sheet.paste(im,(x,gap+label))
    x+=im.width+gap
sheet.save(out/"contact-sheet-native-1x.png",format="PNG")
print("Preserved 4 byte-identical originals and created a 1:1 contact sheet.")
