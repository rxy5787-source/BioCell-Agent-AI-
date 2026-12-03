import argparse,json,time
from pathlib import Path
import numpy as np
from PIL import Image
from segment import segment
from validation import quality,load_masks,evaluate,border_ids
from cellpose_adapter import predict

def main():
    p=argparse.ArgumentParser(); p.add_argument('sample',type=Path); p.add_argument('--weights'); p.add_argument('--dark',action='store_true'); a=p.parse_args()
    with Image.open(a.sample/'images'/ (a.sample.name+'.png')) as im:
        x=np.asarray(im.convert('L'))
    truth=load_masks(a.sample/'masks',x.shape)
    result={'sample':a.sample.name,'quality':quality(x),'evaluation_scope':'benchmark replay; training overlap unknown','methods':{}}
    for name in ['watershed','cellpose']:
        try:
            start=time.perf_counter()
            if name=='watershed': labels=segment(x,dark=a.dark); meta={'dark':a.dark}
            else:
                if not a.weights: raise ValueError('Local weights not supplied')
                labels,meta=predict(x,a.weights)
            result['methods'][name]={'metrics':evaluate(labels,truth),'seconds':time.perf_counter()-start,'border_ids':border_ids(labels),'parameters':meta}
        except Exception as e: result['methods'][name]={'error':str(e)}
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
