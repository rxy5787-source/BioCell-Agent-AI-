import argparse, hashlib, json, time
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from skimage import filters, morphology, segmentation, feature, measure, data


def segment(image, min_area=20, dark=False):
    x = np.asarray(image, dtype=float)
    if x.ndim != 2 or not x.size or not np.isfinite(x).all() or min_area < 1:
        raise ValueError('Expected finite nonempty 2D image and positive min_area')
    if np.ptp(x) == 0:
        return np.zeros(x.shape, dtype=np.int32)
    if dark: x = -x
    x = filters.gaussian(x, sigma=1, preserve_range=True)
    fg = morphology.remove_small_objects(x > filters.threshold_otsu(x), max_size=min_area-1)
    dist = ndi.distance_transform_edt(fg)
    peaks = feature.peak_local_max(dist, min_distance=5, labels=fg, exclude_border=False)
    markers = np.zeros(x.shape, dtype=np.int32)
    for i, (r,c) in enumerate(peaks, 1): markers[r,c] = i
    return segmentation.watershed(-dist, markers, mask=fg).astype(np.int32)


def run(image, out, source, dark=False):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter(); labels = segment(image, dark=dark)
    elapsed = time.perf_counter()-start
    np.save(out/'labels.npy', labels)
    x = np.asarray(image, dtype=float); gray = ((x-x.min())/max(float(np.ptp(x)),1e-12)*255).astype('uint8')
    rgb = np.repeat(gray[...,None],3,axis=2); rgb[segmentation.find_boundaries(labels)] = [255,0,0]
    Image.fromarray(rgb).save(out/'overlay.png')
    result = dict(source=source, image_sha256=hashlib.sha256(np.ascontiguousarray(image).tobytes()).hexdigest(), method='otsu_watershed', target='candidate objects (not validated cells)', count=int(np.unique(labels[labels>0]).size), seconds=elapsed, dark=dark, min_area=20, shape=list(x.shape), ground_truth=None)
    (out/'result.json').write_text(json.dumps(result,indent=2),encoding='utf-8'); return result

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--image'); p.add_argument('--sample',action='store_true'); p.add_argument('--out',required=True); p.add_argument('--dark',action='store_true'); a=p.parse_args()
    if bool(a.image)==a.sample: p.error('Choose exactly one of --image or --sample')
    if a.sample: x=data.cell(); source='skimage.data.cell (bundled microscopy sample; no ground truth)'
    else:
        with Image.open(a.image) as im:
            if getattr(im,'n_frames',1)!=1: p.error('Multi-frame images unsupported')
            x=np.asarray(im)
        source=str(a.image)
    print(json.dumps(run(x,a.out,source,a.dark),indent=2))
