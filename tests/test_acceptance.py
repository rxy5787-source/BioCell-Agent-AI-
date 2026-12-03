import io, hashlib
import numpy as np
from PIL import Image
from skimage import data
from agent import execute, rule_plan
from workbench import export
from image_io import read_image
import pytest

def test_real_unlabeled(tmp_path):
    b=io.BytesIO(); Image.fromarray(data.cell()).save(b,format='PNG')
    s=execute(tmp_path,[('cell.png',b.getvalue())],rule_plan())
    assert s['status']=='completed'
    p=tmp_path/s['report']['evidence_path']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==s['report']['evidence_sha256']
    assert export(tmp_path/'jobs'/s['job'])

def test_pixel_limit(tmp_path):
    p=tmp_path/'large.png'; Image.new('L',(2001,2000)).save(p)
    with pytest.raises(ValueError,match='pixel budget'): read_image(p)

def test_tiff(tmp_path):
    p=tmp_path/'a.tiff'; a=np.array([[0,65535]],dtype=np.uint16); Image.fromarray(a).save(p)
    assert np.array_equal(read_image(p),a)
