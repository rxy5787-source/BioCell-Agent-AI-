import numpy as np
import pytest
from PIL import Image
from validation import quality, evaluate, load_masks, border_ids
from cellpose_adapter import predict

def test_exact():
    a=np.array([[0,1],[2,2]]); assert evaluate(a,a)['f1']==1

def test_split():
    a=np.array([[1,1],[2,2]]); b=np.ones((2,2),int); assert evaluate(a,b)['f1']==pytest.approx(2/3)

def test_empty():
    a=np.zeros((2,2),int); assert evaluate(a,a)['f1'] is None

def test_invalid():
    with pytest.raises(ValueError): evaluate(np.ones((2,2)),np.ones((2,2)))

def test_quality():
    assert quality(np.zeros((4,4)))['constant']
    with pytest.raises(ValueError): quality(np.array([[np.nan]]))

def test_masks(tmp_path):
    Image.fromarray(np.array([[255,0],[0,0]],dtype='uint8')).save(tmp_path/'a.png'); assert load_masks(tmp_path,(2,2)).sum()==1
    Image.fromarray(np.array([[255,0],[0,0]],dtype='uint8')).save(tmp_path/'b.png')
    with pytest.raises(ValueError): load_masks(tmp_path,(2,2))

def test_border(): assert border_ids(np.array([[1,0],[0,2]]))==[1,2]

def test_missing_weights(tmp_path):
    with pytest.raises(FileNotFoundError): predict(np.zeros((4,4)),tmp_path/'missing')
