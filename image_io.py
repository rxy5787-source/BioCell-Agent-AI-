from PIL import Image
import numpy as np

MAX_PIXELS = 4_000_000

def read_image(path):
    with Image.open(path) as im:
        if im.width * im.height > MAX_PIXELS: raise ValueError("Image pixel budget exceeded")
        if getattr(im,"n_frames",1)!=1: raise ValueError("Multi-frame image unsupported")
        if im.mode in ("RGB","RGBA"):
            a=np.asarray(im)[...,:3].astype(float)
            return a @ np.array([0.2126,0.7152,0.0722])
        if im.mode not in ("L","I","F","1","I;16","I;16L","I;16B"):
            raise ValueError("Unsupported image mode")
        return np.asarray(im).copy()
