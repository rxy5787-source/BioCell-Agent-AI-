"""Local batch service; no network or model downloads."""
from pathlib import Path
import json, uuid, zipfile, io
from batch import batch

MAX_BYTES = 20 * 1024 * 1024

def submit(root, uploads, dark=False):
    uploads=list(uploads)
    if not 1 <= len(uploads) <= 20: raise ValueError('Upload 1–20 images')
    if sum(len(b) for _,b in uploads)>MAX_BYTES: raise ValueError('Total upload exceeds 20 MiB')
    job=Path(root)/uuid.uuid4().hex
    inputs=job/'inputs'; inputs.mkdir(parents=True)
    for i,(name,blob) in enumerate(uploads):
        suffix=Path(name).suffix.lower()
        if suffix not in {'.png','.tif','.tiff'}: raise ValueError('Unsupported extension')
        (inputs/f'{i:03d}{suffix}').write_bytes(blob)
    (job/'sources.json').write_text(json.dumps([str(n) for n,_ in uploads],ensure_ascii=False),encoding='utf-8')
    report=batch(inputs,job/'results',dark=dark)
    return job,report

def history(root):
    return sorted((p for p in Path(root).glob('*') if p.is_dir() and (p/'results/report.json').is_file()),key=lambda p:p.stat().st_mtime,reverse=True)

def export(job):
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
        z.write(job/'sources.json','sources.json')
        for p in sorted((job/'results').rglob('*')):
            if p.is_file(): z.write(p,p.relative_to(job))
    return buf.getvalue()
