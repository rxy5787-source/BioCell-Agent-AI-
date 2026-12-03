from pathlib import Path
import numpy as np
import hashlib
from importlib.metadata import version

def predict(image,weights):
    x=np.asarray(image)
    if x.ndim!=2 or not x.size or not np.isfinite(x).all(): raise ValueError('Invalid grayscale image')
    path=Path(weights)
    if not path.is_file(): raise FileNotFoundError('Provide licensed local model weights')
    if version('cellpose').split('.')[0]!='3': raise RuntimeError('Adapter targets Cellpose 3.x only')
    from cellpose import models
    model=models.CellposeModel(gpu=False,pretrained_model=str(path.resolve()))
    masks,_,_=model.eval(x,channels=[0,0],diameter=None)
    masks=np.asarray(masks)
    if masks.shape!=x.shape or not np.issubdtype(masks.dtype,np.integer) or np.any(masks<0): raise RuntimeError('Invalid model output')
    return masks,{'version':version('cellpose'),'weights_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'device':'cpu','channels':[0,0],'diameter':None}
