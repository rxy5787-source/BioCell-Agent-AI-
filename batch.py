import argparse,csv,json,hashlib
from pathlib import Path
from importlib.metadata import version
import numpy as np
from image_io import read_image
from segment import run
from quantify import quantify
from validation import load_masks,evaluate

def batch(folder,out,annotation_root=None,dark=False):
    folder,out=Path(folder),Path(out)
    if not folder.is_dir(): raise ValueError("Input directory missing")
    paths=sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in {".png",".tif",".tiff"})
    if not paths: raise ValueError("No input images")
    out.mkdir(parents=True,exist_ok=False)
    records=[]; objects=[]
    for i,p in enumerate(paths):
        record={"sample":p.name,"status":"error"}
        try:
            record["file_sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
            x=read_image(p); dest=out/str(i)
            record.update(run(x,dest,p.name,dark))
            labels=np.load(dest/"labels.npy",allow_pickle=False)
            rows,summary=quantify(labels); record.update(summary)
            if annotation_root is not None:
                masks=Path(annotation_root)/p.stem/"masks"
                truth=load_masks(masks,x.shape)
                record["annotation_sha256"]={q.name:hashlib.sha256(q.read_bytes()).hexdigest() for q in sorted(masks.glob("*.png"))}
                record["metrics"]=evaluate(labels,truth)
            objects.extend(dict(sample=p.name,**row) for row in rows)
            record["status"]="ok"
        except Exception as exc: record["error"]=str(exc)
        records.append(record)
    valid=[r["metrics"] for r in records if r["status"]=="ok" and "metrics" in r]
    report=dict(records=records,versions={n:version(n) for n in ("numpy","scipy","scikit-image","Pillow")},count_mae=float(np.mean([abs(m["count_error"]) for m in valid])) if valid else None,evaluated=len(valid),scope="user supplied data; training overlap unknown")
    (out/"report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    with (out/"objects.csv").open("w",newline="",encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=["sample","label","area_px2","perimeter_px","circularity","border"]); w.writeheader(); w.writerows(objects)
    return report

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("folder"); p.add_argument("out"); p.add_argument("--annotations"); p.add_argument("--dark",action="store_true"); a=p.parse_args()
    print(json.dumps(batch(a.folder,a.out,a.annotations,a.dark),indent=2))
