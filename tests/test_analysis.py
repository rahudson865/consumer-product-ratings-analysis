import pandas as pd
import pytest
from analysis import load, benchmark, test_groups as group_test

def sample(tmp_path):
    p=tmp_path/'sample.csv'; pd.DataFrame({'Brand':['A','A','B','B','A'],'Variety':['x','y','x','y','x'],'Style':['Pack',None,'Cup','Cup','Pack'],'Country':['X','X','Y','Y','X'],'Stars':[1,2,4,5,1]}).to_csv(p,index=False); return p

def test_audit(tmp_path):
    d,a=load(sample(tmp_path)); assert a['duplicates']==1 and len(d)==5

def test_missing(tmp_path):
    d,a=load(sample(tmp_path)); assert a['missing']['Style']==1 and 'Unknown' in d.Style.values

def test_invalid(tmp_path):
    p=sample(tmp_path); d=pd.read_csv(p); d.loc[0,'Stars']=6; d.to_csv(p,index=False)
    with pytest.raises(ValueError): load(p)

def test_benchmark(tmp_path):
    d,_=load(sample(tmp_path)); b=benchmark(d,'Brand',2); assert b.index[0]=='B' and b.loc['B','mean']==4.5

def test_threshold(tmp_path):
    d,_=load(sample(tmp_path)); assert list(benchmark(d,'Brand',3).index)==['A']

def test_groups(tmp_path):
    d,_=load(sample(tmp_path)); r=group_test(d,'Brand',2); assert r['groups']==2 and 0<=r['p']<=1
