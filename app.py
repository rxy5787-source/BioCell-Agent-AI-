import json,csv
from pathlib import Path
import streamlit as st
from workbench import history,export
from agent import execute,rule_plan
from image_io import read_image
import numpy as np

st.set_page_config(page_title='BioCell 科研工作台',layout='wide')
st.title('BioCell 科研工作台')
st.warning('传统分割基线；候选目标未经真实标注验证。非临床诊断。')
agent_root=Path('outputs/agent')
root=agent_root/'jobs'
files=st.file_uploader('二维显微图像（最多20张，合计20 MiB）',type=['png','tif','tiff'],accept_multiple_files=True)
dark=st.checkbox('暗目标')
if st.button('开始批量分析',disabled=not files):
    try:
        with st.spinner('分析中'):
            state=execute(agent_root,[(f.name,f.getvalue()) for f in files],rule_plan(dark))
        st.session_state['agent_state']=state
        if not state.get('job'): raise ValueError(state.get('error','No job produced'))
        job=root/state['job']
        st.session_state['job']=job.name
    except Exception as exc: st.error(str(exc))
if 'agent_state' in st.session_state:
    st.caption('规则规划（非LLM）')
    st.json(st.session_state['agent_state'])
jobs=history(root)
if jobs:
    names=[p.name for p in jobs]; selected=st.selectbox('历史任务',names,index=names.index(st.session_state['job']) if st.session_state.get('job') in names else 0)
    job=root/selected; result=job/'results'; report=json.loads((result/'report.json').read_text(encoding='utf-8'))
    sources=json.loads((job/'sources.json').read_text(encoding='utf-8'))
    records=report['records']; st.metric('成功图像',sum(r['status']=='ok' for r in records)); st.dataframe(records)
    i=st.selectbox('查看图像',range(len(records)),format_func=lambda i:sources[i])
    r=records[i]
    if r['status']=='ok':
        x=read_image(job/'inputs'/r['sample']).astype(float); x=(x-x.min())/max(float(np.ptp(x)),1e-12)
        a,b=st.columns(2); a.image(x,caption='原图（显示归一化）'); b.image(str(result/str(i)/'overlay.png'),caption='分割轮廓')
        st.metric('候选目标',r['count']); st.metric('覆盖率',f"{r['coverage']:.2%}")
        with (result/'objects.csv').open(encoding='utf-8-sig') as f: rows=[v for v in csv.DictReader(f) if v['sample']==r['sample']]
        st.dataframe(rows)
        for key in ['area_px2','perimeter_px','circularity']:
            values=[float(v[key]) for v in rows if v[key]]
            if values:
                counts,edges=np.histogram(values,bins=10); st.caption(key+' 分布（横轴为区间下界）'); st.bar_chart({'bin':edges[:-1],'count':counts},x='bin',y='count')
    else: st.error(r.get('error','分析失败'))
    with st.expander('数据溯源'): st.json(report)
    st.download_button('CSV', (result/'objects.csv').read_bytes(),'objects.csv','text/csv')
    st.download_button('JSON', (result/'report.json').read_bytes(),'report.json','application/json')
    st.download_button('结果压缩包',export(job),'results.zip','application/zip')
