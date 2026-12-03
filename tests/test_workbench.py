import io,zipfile
import numpy as np
from PIL import Image
import pytest
from workbench import submit,history,export

def png():
    b=io.BytesIO(); Image.fromarray(np.zeros((32,32),dtype=np.uint16)).save(b,format='PNG'); return b.getvalue()

def test_job(tmp_path):
    job,r=submit(tmp_path,[('../a.png',png()),('bad.png',b'bad')]); assert [x['status'] for x in r['records']]==['ok','error']; assert history(tmp_path)==[job]
    with zipfile.ZipFile(io.BytesIO(export(job))) as z: assert 'results/objects.csv' in z.namelist() and 'sources.json' in z.namelist()

def test_empty(tmp_path):
    with pytest.raises(ValueError): submit(tmp_path,[])

def test_extension(tmp_path):
    with pytest.raises(ValueError): submit(tmp_path,[('a.exe',b'bad')])
