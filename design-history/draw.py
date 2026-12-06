"""Draw the two selected subgraphs with Pillow. Set SEAL_FONT for another CJK font."""
import json
import math
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
db = json.loads((root/"data.json").read_text(encoding="utf-8"))
units = {u["id"]:u for u in db["units"]}
relations = {r["id"]:r for r in db["relations"]}
font_path = os.environ.get("SEAL_FONT", "C:/Windows/Fonts/msyh.ttc")
def font(n):
    return ImageFont.truetype(font_path,n)

def draw(name,positions,ids):
    img=Image.new("RGB",(1740,610),"#F5F8F7")
    g=ImageDraw.Draw(img)
    w,h=260,86
    labels=[]
    for rid in ids:
        r=relations[rid]
        x,y=positions[r["from"]]
        tx,ty=positions[r["to"]]
        dx,dy=tx-x,ty-y
        a=min(w/2/abs(dx) if dx else 999,h/2/abs(dy) if dy else 999)
        x1,y1=x+dx*a,y+dy*a
        x2,y2=tx-dx*a,ty-dy*a
        g.line((x1,y1,x2,y2),fill="#377873",width=5)
        ang=math.atan2(dy,dx)
        tip=[(x2,y2)]+[(x2-19*math.cos(ang+z),y2-19*math.sin(ang+z)) for z in [-.48,.48]]
        g.polygon(tip,fill="#377873")
        labels.append(((x1+x2)/2,(y1+y2)/2,r["predicate"]+" · "+rid))
    for x,y,title in labels:
        f=font(24)
        box=g.textbbox((x,y),title,font=f,anchor="mm")
        g.rounded_rectangle((box[0]-8,box[1]-7,box[2]+8,box[3]+7),radius=8,fill="#F5F8F7")
        g.text((x,y),title,font=f,fill="#254B4C",anchor="mm")
    for key,(x,y) in positions.items():
        g.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),radius=12,fill="white",outline="#336C69",width=3)
        g.text((x,y-16),units[key]["title"],font=font(29),anchor="mm",fill="#183E40")
        g.text((x,y+21),key,font=font(23),anchor="mm",fill="#52696A")
    img.save(root/name)

draw("process.png",{"K08":(218,100),"K05":(218,305),"K06":(218,510),"K10":(885,305),"K15":(1510,305)},["R04","R10","R11","R06"])
draw("identity.png",{"K01":(360,157),"K03":(360,455),"K02":(1370,90),"K18":(1370,307),"K04":(1370,525)},["R12","R14","R15","R13"])
