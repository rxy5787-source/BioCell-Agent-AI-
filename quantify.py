import numpy as np
from skimage.measure import regionprops
from skimage.segmentation import relabel_sequential
from validation import border_ids

def quantify(labels):
    a=np.asarray(labels)
    if a.ndim!=2 or not a.size or not np.issubdtype(a.dtype,np.integer) or np.any(a<0):
        raise ValueError("Expected nonnegative integer 2D labels")
    dense,_,inverse=relabel_sequential(a)
    edges=set(border_ids(dense))
    rows=[]
    for p in regionprops(dense):
        area=float(p.area); perimeter=float(p.perimeter)
        rows.append(dict(label=int(inverse[p.label]),area_px2=area,perimeter_px=perimeter,circularity=float(4*np.pi*area/perimeter**2) if perimeter else None,border=p.label in edges))
    return rows,dict(count=len(rows),coverage=float(np.count_nonzero(a)/a.size))
