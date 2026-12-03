import numpy as np
import pytest
from segment import segment, run

def test_blank(): assert not segment(np.zeros((64,64))).any()
def test_invalid():
    with pytest.raises(ValueError): segment(np.zeros((4,4,3)))
def test_two_objects():
    y,x=np.ogrid[:100,:100]; im=((x-25)**2+(y-25)**2<100)|((x-75)**2+(y-75)**2<100)
    assert segment(im).max()==2
    assert segment(~im,dark=True).max()==2
def test_outputs(tmp_path):
    r=run(np.zeros((32,32)),tmp_path,'synthetic'); assert r['count']==0
    assert (tmp_path/'overlay.png').exists()
    assert np.load(tmp_path/'labels.npy').shape==(32,32)
