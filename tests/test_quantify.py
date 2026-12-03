import numpy as np
import pytest
from PIL import Image
from quantify import quantify
from image_io import read_image
from batch import batch

def test_square():
    a=np.zeros((10,10),int); a[2:6,2:6]=42
    rows,s=quantify(a); assert rows[0]["label"]==42
    assert rows[0]["area_px2"]==16 and rows[0]["perimeter_px"]==12
    assert s["coverage"]==pytest.approx(.16)

def test_empty():
    assert quantify(np.zeros((2,2),int))[1]["count"]==0

def test_16bit(tmp_path):
    a=np.array([[256,65535],[1024,0]],dtype=np.uint16)
    p=tmp_path/"a.png"; Image.fromarray(a).save(p)
    assert np.array_equal(read_image(p),a)

def test_batch(tmp_path):
    folder=tmp_path/"in"; folder.mkdir()
    Image.fromarray(np.zeros((32,32),dtype=np.uint16)).save(folder/"a.png")
    (folder/"bad.png").write_text("bad")
    r=batch(folder,tmp_path/"out")
    assert [x["status"] for x in r["records"]]==["ok","error"]
    assert r["count_mae"] is None
    assert (tmp_path/"out"/"objects.csv").exists()
