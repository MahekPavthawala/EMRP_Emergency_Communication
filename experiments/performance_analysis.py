"""EMRP performance analysis v1.0.0 | Author: Mahekkumar Pavthawala
Purpose: audit and summarize final deterministic experiments; export figures.
Dependencies: pandas, matplotlib. Sequential localhost trials, not field reliability.
"""
import argparse, json, zipfile
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def analyze(source, out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    def read(name):
        if Path(source).is_dir(): return pd.read_csv(Path(source)/name)
        with zipfile.ZipFile(source) as z: return pd.read_csv(z.open(name))
    e=read('emergency_results.csv'); a=read('transmission_attempts.csv'); d=read('device_results.csv'); v=read('experiment_validation.csv')
    def require(ok,msg):
        if not ok: raise ValueError(msg)
    ids=set(e.MESSAGE_ID)
    require(e.MESSAGE_ID.is_unique and d.MESSAGE_ID.is_unique and v.MESSAGE_ID.is_unique,'Duplicate transaction IDs')
    require(ids==set(d.MESSAGE_ID)==set(v.MESSAGE_ID)==set(a.MESSAGE_ID),'ID mismatch')
    require(v.RESULT.eq('PASS').all(),'Validation failures')
    j=e.merge(d,on='MESSAGE_ID',suffixes=('','_DEVICE'),validate='one_to_one').merge(v,on='MESSAGE_ID',suffixes=('','_VALIDATION'),validate='one_to_one')
    for c in ['SCENARIO','ROUTING_MODE','STATUS','DEVICE_ID']:
        require(j[c].eq(j[c+'_DEVICE']).all(),c+' device mismatch')
    for c in ['SCENARIO','ROUTING_MODE','TRIAL']:
        require(j[c].eq(j[c+'_VALIDATION']).all(),c+' validation mismatch')
    require(j.STATUS.eq(j.OBSERVED_STATUS).all() and j.SUCCESSFUL_PATH.eq(j.OBSERVED_PATH).all(),'Validation outcome mismatch')
    expected={'A':('WIFI',),'B':('WIFI','CELLULAR'),'D':('WIFI','CELLULAR','RELAY'),'E':('WIFI','CELLULAR')}
    groups=a.groupby('MESSAGE_ID')
    for r in e.itertuples():
        t=groups.get_group(r.MESSAGE_ID).sort_values('ATTEMPT_NUMBER'); paths=expected[r.SCENARIO] if r.ROUTING_MODE=='STATIC_PRIORITY' else ('WIFI',)
        success=r.SCENARIO=='A' or r.ROUTING_MODE=='STATIC_PRIORITY'
        require(tuple(t.PATH_ID)==paths and list(t.ATTEMPT_NUMBER)==list(range(1,len(paths)+1)) and len(t)==r.ATTEMPTS,'Attempt sequence mismatch')
        require(t.SCENARIO.eq(r.SCENARIO).all() and t.ROUTING_MODE.eq(r.ROUTING_MODE).all(),'Attempt metadata mismatch')
        require(r.STATUS==('DELIVERED' if success else 'UNCONFIRMED') and r.SUCCESSFUL_PATH==(paths[-1] if success else 'NONE') and r.DELIVERED==int(success),'Unexpected outcome')
        require(list(t.OUTCOME)==['UNCONFIRMED']*(len(paths)-int(success))+(['ACK_RECEIVED'] if success else []),'Attempt outcome mismatch')
        require(r.RETRANSMISSIONS==len(paths)-1 and r.ACK_TIMEOUTS==len(paths)-int(success),'Counter mismatch')
        require(r.HUB_POWER_SOURCE==('BACKUP' if r.SCENARIO=='E' else 'MAINS') and t.HUB_POWER_SOURCE.eq(r.HUB_POWER_SOURCE).all(),'Power mismatch')
        require(pd.notna(r.DELIVERY_LATENCY_MS)==success,'Delivery latency missingness mismatch')
    g=j.groupby(['SCENARIO','ROUTING_MODE']); counts=g.size(); require(len(counts)==8 and counts.nunique()==1,'Unbalanced design')
    require(not j.duplicated(['SCENARIO','ROUTING_MODE','TRIAL']).any(),'Duplicate trial')
    s=g.agg(requests=('MESSAGE_ID','size'),delivered=('DELIVERED','sum'),attempts=('ATTEMPTS','sum'),retransmissions=('RETRANSMISSIONS','sum'),timeouts=('ACK_TIMEOUTS','sum'),completion_mean_ms=('COMPLETION_TIME_MS','mean'),delivery_mean_ms=('DELIVERY_LATENCY_MS','mean'),recovery_mean_ms=('FAILOVER_RECOVERY_MS','mean'),device_mean_ms=('ELAPSED_MS','mean'))
    s['confirmation_pct']=100*s.delivered/s.requests; s['overhead_pct']=100*s.retransmissions/s.requests
    s.to_csv(out/'scenario_summary.csv')
    stats=[]
    for key,x in g:
        for metric in ['DELIVERY_LATENCY_MS','COMPLETION_TIME_MS','FAILOVER_RECOVERY_MS','ELAPSED_MS']:
            y=x[metric].dropna(); stats.append(dict(SCENARIO=key[0],ROUTING_MODE=key[1],metric=metric,n=len(y),mean=y.mean(),median=y.median(),std=y.std(),minimum=y.min(),maximum=y.max(),p95=y.quantile(.95)))
    pd.DataFrame(stats).to_csv(out/'latency_statistics.csv',index=False)
    for col,title,unit in [('confirmation_pct','Delivery confirmation rate','Percent'),('delivery_mean_ms','Successful delivery latency','Milliseconds'),('completion_mean_ms','Transaction completion time','Milliseconds'),('recovery_mean_ms','Failover recovery latency','Milliseconds'),('overhead_pct','Retransmission overhead','Percent')]:
        p=s[col].unstack(); ax=p.plot.bar(rot=0); ax.set(title=title,ylabel=unit,xlabel='Scenario'); ax.legend(title='Routing mode'); ax.figure.tight_layout(); ax.figure.savefig(out/(col+'.png'),dpi=300); ax.figure.savefig(out/(col+'.pdf')); plt.close(ax.figure)
    audit=dict(status='PASS',requests=len(e),attempts=len(a),delivered=int(e.DELIVERED.sum()),unconfirmed=int(len(e)-e.DELIVERED.sum()),retransmissions=int(e.RETRANSMISSIONS.sum()),timeouts=int(e.ACK_TIMEOUTS.sum()),trials_per_configuration=int(counts.iloc[0]))
    (out/'audit.json').write_text(json.dumps(audit,indent=2)); print(json.dumps(audit,indent=2)); print(s.round(3).to_string())
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('source'); p.add_argument('--output-dir',default='results/analysis'); args=p.parse_args(); analyze(args.source,args.output_dir)
