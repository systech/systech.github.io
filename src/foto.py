#!/usr/bin/env python3
"""Valmistab foto ette: pöörab õigeks, lõikab, vähendab kuni 2000 px laiuseks ja jätab metaandmed (ka asukoha) maha.
  python3 src/foto.py sisend.jpg pildid/nimi.jpg [x1 y1 x2 y2]"""
import sys
from PIL import Image,ImageOps
im=ImageOps.exif_transpose(Image.open(sys.argv[1])).convert('RGB'); print('algne',im.size)
if len(sys.argv)>=7: im=im.crop(tuple(int(float(x)) for x in sys.argv[3:7]))
if im.width>2000: im=im.resize((2000,round(im.height*2000/im.width)),Image.LANCZOS)
im.save(sys.argv[2],quality=90,optimize=True,progressive=True); print(sys.argv[2],im.size)
