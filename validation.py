import numpy as np
from scipy import ndimage as ndi
from scipy.optimize import linear_sum_assignment
from pathlib import Path
from PIL import Image

def quality(image):
    x=np.asarray(image,dtype=float)
    if x.ndim!=2 or not x.size or not np.isfinite(x).all():
        raise ValueError('Expected finite nonempty grayscale image')
    lo,hi=np.percentile(x,[1,99]); span=float(hi-lo)
    normalized=(x-lo)/span if span else np.zeros_like(x)
    return {'constant':bool(np.ptp(x)==0),'percentile_span':span,'laplacian_variance':float(ndi.laplace(normalized).var()),'extreme_fraction':float(np.mean((x==x.min())|(x==x.max()))),'shape':list(x.shape)}

def load_masks(folder,shape):
    paths=sorted(Path(folder).glob('*.png'))
    if not paths: raise ValueError('No annotation masks')
    labels=np.zeros(shape,dtype=np.int32)
    for i,p in enumerate(paths,1):
        with Image.open(p) as im: m=np.asarray(im)
        if m.shape!=shape or not np.any(m) or np.any((m!=0)&(labels!=0)):
            raise ValueError(f'Invalid or overlapping mask: {p.name}')
        labels[m!=0]=i
    return labels

def evaluate(pred,truth,threshold=0.5):
    p,t=np.asarray(pred),np.asarray(truth)
    if p.shape!=t.shape or p.ndim!=2 or not p.size or not 0<threshold<=1: raise ValueError('Invalid shapes or threshold')
    for a in (p,t):
        if not np.issubdtype(a.dtype,np.integer) or np.any(a<0): raise ValueError('Expected nonnegative integer labels')
    pi,pc=np.unique(p[p>0],return_counts=True); ti,tc=np.unique(t[t>0],return_counts=True)
    iou=np.zeros((len(pi),len(ti)))
    both=(p>0)&(t>0)
    if both.any():
        pairs,counts=np.unique(np.stack([p[both],t[both]],axis=1),axis=0,return_counts=True)
        r=np.searchsorted(pi,pairs[:,0]); c=np.searchsorted(ti,pairs[:,1]); iou[r,c]=counts/(pc[r]+tc[c]-counts)
    r,c=linear_sum_assignment(-((iou>=threshold)*(min(iou.shape)+1)+iou))
    matched=iou[r,c]; matched=matched[matched>=threshold]; tp=len(matched); fp=len(pi)-tp; fn=len(ti)-tp
    return dict(tp=tp,fp=fp,fn=fn,count_error=int(len(pi)-len(ti)),f1=2*tp/(2*tp+fp+fn) if tp+fp+fn else None,mean_matched_iou=float(matched.mean()) if tp else None,threshold=threshold)

def border_ids(labels):
    a=np.asarray(labels); return [int(i) for i in np.unique(np.concatenate([a[0],a[-1],a[:,0],a[:,-1]])) if i>0]
