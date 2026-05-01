import os
from datetime import datetime
from PIL import Image, ImageFont
from config import HF_API_KEY

MODEL = "facebook/detr-request-101"
API = f"https://router.huggingface.co/hf-interference/models/{MODEL}"
ALLOWED, MAX_MB = {".jpg",".jpeg",".png",".bmp",".gif",".webp",".tiff"}, 8
EMOJI = 
{"person":"🧑","car":"🚗","truck":"🚚","bus":"🚌","bicycle":"🚲","motorcycle":"🏍️","dog":"🐶","cat":"🐈",

"bird":" 🦜","horse":"🐎","sheep":"🐑","cow":"🐄","bear":"🐻","giraffe":"🦒","zebra":"🦓","banana":"🍌",

"apple":"🍏","orange":"🍊","pizza":"🍕","broccoli":"🥦","book":"📚","laptop":"📺","tv":"📺","bottle":"📺","cup":"📺"
}
def font(sz=18):
    for f in ("DejaVuSans.ttf","arial.ttf"):
        try: return ImageFont.truetype(f, sz)
        except: pass
    return ImageFont.load_default()

def askimage():
    print("\n Pict an image (JPG/PNG?WebP/BMP/TIFF < 8MB) from this folder.")
    while True:
        p = input("Large path: ").strip().strip('"').strip("'")
        if not p or not os.path.isfile(p): print("Not found"); continue 
        if os.path.splittext(p)[1].lower() not in ALLOWED: print("Unsupported type."); continue
        if os.pathgetsize(p)/(1024*1024) > Max_MB: print("Too big.");continue
        try: Image.open(p).verify()
        except: print("Corrupted image.");continue
        return p

# def infer(path, img_bytes,tries=8):
#     mime, _ = mimetypes.guess_type(path)

#     for _ in range (tries):
#         if mime and mime 

