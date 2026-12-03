import io,json
import numpy as np
from PIL import Image
import pytest
from agent import validate,rule_plan,execute

def test_plan(): assert len(rule_plan())==2
@pytest.mark.parametrize('plan',[[],[{'tool':'shell','args':{} }]*2,[{'tool':'analyze','args':{'dark':1}},{'tool':'report','args':{}}]])
def test_reject(plan):
    with pytest.raises(ValueError): validate(plan)
def test_run(tmp_path):
    b=io.BytesIO(); Image.fromarray(np.zeros((32,32),dtype=np.uint8)).save(b,format='PNG')
    s=execute(tmp_path,[('a.png',b.getvalue())],rule_plan()); assert s['status']=='completed'; assert s['report']['candidate_counts'][0]['count']==0; assert len(s['report']['evidence_sha256'])==64
    assert json.loads(next(tmp_path.glob('*.json')).read_text())==s
def test_failure(tmp_path):
    s=execute(tmp_path,[('bad.png',b'bad')],rule_plan()); assert s['status']=='failed'
def test_budget():
    with pytest.raises(ValueError): validate(rule_plan(),1)
