"""EMRP dashboard v1.1.0 | 2026-12-14 | Mahekkumar Pavthawala.
Local Streamlit interface for verified EMRP controller and experiment runner.
History: v1.1.0 formatted transaction evidence, route diagram and history.
Testing: syntax checked; Windows UI test pending.
Limitations: one local operator, sequential simulated UDP transactions.
"""
import sys
from pathlib import Path
import json
import html
from datetime import datetime
import subprocess
import pandas as pd
import streamlit as st
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from experiments.system_controller import SystemController
from protocols.config import ROUTING_SINGLE, ROUTING_STATIC

st.set_page_config(page_title='EMRP Control Center', layout='wide')
st.title('EMRP | Emergency Communication Control Center')
st.caption('University of Detroit Mercy · Graduate Networking Project · Local software prototype')
# Shared resource prevents a browser refresh from silently abandoning processes.
@st.cache_resource
def runtime():
    return {'controller': None, 'job': None, 'job_log': None, 'last': None, 'history': []}
r = runtime()
c = r['controller']
active = c is not None and not c.closed
busy = r['job'] is not None and r['job'].poll() is None
st.sidebar.warning('Single operator only. Stop infrastructure before closing the application. Do not run CLI experiments concurrently.')
page = st.sidebar.radio('Navigation', ['Control Center','Live Demonstration','Protocol Analyzer','Experiment Laboratory','Performance Analytics'])
st.sidebar.metric('Infrastructure', 'RUNNING' if active else 'STOPPED')
st.sidebar.metric('Experiment', 'RUNNING' if busy else 'IDLE')
if st.sidebar.button('Stop infrastructure', disabled=not active):
    try:
        c.stop_all()
        r['controller'] = None
        st.rerun()
    except Exception as e:
        st.error(str(e))

def table(path):
    if path.exists():
        st.dataframe(pd.read_csv(path), width="stretch", hide_index=True)
    else:
        st.info('No records yet.')

def start_hub(controller, scenario, mode):
    controller.stop_hub()
    controller.configure_scenario(scenario)
    controller.start_hub(routing_mode=mode, scenario=scenario)

SCENARIO_NAMES = {'A':'A — Normal operation', 'B':'B — Wi-Fi failure',
                  'D':'D — Dual-path failure', 'E':'E — Residential power failure',
                  'POWER_TOTAL_LOSS':'Complete hub power loss'}

def local_time(value):
    try:
        return datetime.fromisoformat(value).astimezone().strftime('%b %d, %Y · %H:%M:%S.%f')[:-3] + ' local'
    except (ValueError, TypeError):
        return str(value)

def path_label(value):
    return {'WIFI':'Wi-Fi','CELLULAR':'Cellular','RELAY':'Relay','NONE':'None'}.get(value,value)

def routing_label(value):
    return {'SINGLE_PATH':'Single-path','STATIC_PRIORITY':'Static-priority multipath'}.get(value,value)

def ms(value):
    try:
        return f'{float(value):,.2f} ms'
    except (TypeError, ValueError):
        return 'N/A'

def route_card(title, subtitle, color):
    return (f'<div style="border:1px solid {color};border-left:5px solid {color};'
            'border-radius:9px;padding:12px 16px;margin:5px 0;max-width:640px">'
            f'<strong>{html.escape(str(title))}</strong><br>'
            f'<span style="color:{color}">{html.escape(str(subtitle))}</span></div>')

def render_transaction(result, row, attempts):
    st.divider()
    st.subheader('Emergency transaction result')
    st.caption('Latest completed request · recorded conditions, not current control settings')
    delivered = result['DELIVERED']
    (st.success if delivered else st.warning)('Emergency delivery confirmed' if delivered else 'Emergency delivery unconfirmed')
    metrics = [('Device elapsed',ms(result['ELAPSED_MS'])),
               ('Successful path',path_label(row['SUCCESSFUL_PATH'])),
               ('Hub power',row['HUB_POWER_SOURCE']),('Attempts',row['ATTEMPTS']),
               ('Retransmissions',row['RETRANSMISSIONS']),('ACK timeouts',row['ACK_TIMEOUTS']),
               ('Failover events',row['FAILOVER_EVENTS']),('Recovery time',ms(row['FAILOVER_RECOVERY_MS']))]
    for offset in (0,4):
        for col,(label,value) in zip(st.columns(4),metrics[offset:offset+4]):
            col.metric(label,value)
    st.subheader('Communication flow')
    cards = [route_card('Emergency device',result['DEVICE_ID']+' · Request generated','#60a5fa'),
             route_card('Communication hub',routing_label(row['ROUTING_MODE'])+' · '+row['HUB_POWER_SOURCE'], '#f59e0b' if row['HUB_POWER_SOURCE']=='BACKUP' else '#60a5fa')]
    ordered = sorted(attempts,key=lambda a:int(a['ATTEMPT_NUMBER']))
    history = []
    for i,a in enumerate(ordered):
        ack = a['OUTCOME']=='ACK_RECEIVED'
        path = path_label(a['PATH_ID'])
        outcome = 'Acknowledged' if ack else 'Unconfirmed'
        action = ('Delivery confirmed' if ack else ('Failover to '+path_label(ordered[i+1]['PATH_ID']) if i+1<len(ordered) else 'No further attempt'))
        cards.append(route_card(f"Attempt {a['ATTEMPT_NUMBER']} · {path}",outcome+' · '+ms(a['ATTEMPT_LATENCY_MS'])+' · '+action,'#22c55e' if ack else '#f87171'))
        history.append({'Attempt':int(a['ATTEMPT_NUMBER']),'Path':path,'Outcome':outcome,'Duration':ms(a['ATTEMPT_LATENCY_MS']),'Reason':a['REASON'].replace('_',' ').title(),'Next action':action})
    cards.append(route_card('Monitoring server / confirmation' if delivered else 'Transaction ended', 'ACK received · Device notified' if delivered else row['FINAL_REASON'].replace('_',' ').title(), '#22c55e' if delivered else '#f87171'))
    st.markdown('<div style="max-width:640px">'+'<div style="padding-left:20px;color:#94a3b8">↓</div>'.join(cards)+'</div>',unsafe_allow_html=True)
    st.caption('Recorded sequence after completion; not a live packet animation. Unconfirmed does not prove non-delivery.')
    st.subheader('Transmission history')
    if history:
        st.dataframe(pd.DataFrame(history),width='stretch',hide_index=True)
    else:
        st.info('No gateway transmission attempts recorded.')
    st.subheader('Transaction information')
    st.write('**Scenario preset:** '+SCENARIO_NAMES.get(row['SCENARIO'],row['SCENARIO'])+'  |  **Routing:** '+routing_label(row['ROUTING_MODE']))
    st.write('**Recorded completion:** '+local_time(row['TIMESTAMP'])+'  |  **Protocol:** EMRP v1 / UDP')
    st.caption('Preset label may remain unchanged after manual live-condition edits.')
    st.write('**Message ID**')
    st.code(result['MESSAGE_ID'],language=None)
    with st.expander('Advanced protocol diagnostics'):
        st.write('Device result (not raw wire packet)')
        st.json(result)
        st.write('Hub transaction record')
        st.json(row)
        if ordered:
            st.dataframe(pd.DataFrame(ordered),width='stretch',hide_index=True)
        st.caption('Full process logs are available in Protocol Analyzer.')

if page == 'Control Center':
    st.header('Infrastructure and scenario configuration')
    scenario = st.selectbox('Scenario', ['A','B','D','E','POWER_TOTAL_LOSS'], format_func=lambda x: {'A':'A — Normal operation','B':'B — Wi-Fi failure','D':'D — Wi-Fi + cellular failure','E':'E — Residential power failure','POWER_TOTAL_LOSS':'Complete hub power loss'}[x])
    mode = st.radio('Routing mode', [ROUTING_SINGLE, ROUTING_STATIC], index=1, horizontal=True)
    if st.button('Start / apply scenario', disabled=busy, type='primary'):
        try:
            if not active:
                c = SystemController()
                c.start_infrastructure()
                r['controller'] = c
            start_hub(c, scenario, mode)
            st.rerun()
        except Exception as e:
            if c is not None:
                c.stop_all()
            r['controller'] = None
            st.error(str(e))
    if active:
        status = c.get_system_status()
        st.write('Active scenario:', status['scenario'], '| Routing:', status['routing_mode'])
        st.dataframe(pd.DataFrame.from_dict(status['processes'], orient='index'), width="stretch")
        st.json(status['configuration'])
    else:
        st.info('Start the infrastructure to launch the server, gateways and hub.')

elif page == 'Live Demonstration':
    st.header('Live emergency transaction')
    if not active:
        st.info('Start infrastructure in Control Center first.')
    else:
        cfg = c.get_system_status()['configuration']
        with st.form('conditions'):
            mains = st.checkbox('Residential mains available', cfg['SYSTEM_POWER']['MAINS_AVAILABLE'])
            backup = st.checkbox('Hub backup available', cfg['SYSTEM_POWER']['HUB_BACKUP_AVAILABLE'])
            settings = {}
            for col, (path, p) in zip(st.columns(3), cfg['PATHS'].items()):
                with col:
                    st.subheader(path)
                    settings[path] = (st.checkbox('Enabled', p['ENABLED'], key=path+'en'), st.number_input('One-way delay (ms)', min_value=0.0, max_value=500.0, value=float(p['DELAY_MS']), key=path+'delay'), st.slider('Packet loss (%)', 0.0, 100.0, float(p['PACKET_LOSS'])*100, key=path+'loss'))
            apply = st.form_submit_button('Apply live conditions')
        if apply:
            try:
                c.set_power_state(mains, backup)
                for path,(enabled,delay,loss) in settings.items():
                    c.set_path_enabled(path,enabled)
                    c.set_path_delay(path,delay)
                    c.set_path_packet_loss(path,loss/100)
                st.success('Conditions applied. Scenario label remains the original preset; these are custom demo records.')
            except Exception as e:
                st.error(str(e))
        if st.button('Generate emergency request', type='primary'):
            try:
                with st.spinner('Waiting for EMRP confirmation and CSV synchronization…'):
                    result = c.send_emergency()
                    row, attempts = c.wait_for_records(result)
                    r['last'] = (result,row,attempts)
                    r['history'].append((result,row,attempts))
            except Exception as e:
                st.error(str(e))
        if r['last']:
            result,row,attempts = r['last']
            render_transaction(result, row, attempts)
        if r['history']:
            with st.expander('Session transaction history'):
                st.dataframe(pd.DataFrame([{
                    'Time': local_time(h['TIMESTAMP']), 'Scenario preset': h['SCENARIO'],
                    'Routing': routing_label(h['ROUTING_MODE']), 'Status': d['STATUS'],
                    'Path': path_label(h['SUCCESSFUL_PATH']), 'Attempts': h['ATTEMPTS'],
                    'Device elapsed (ms)': round(d['ELAPSED_MS'], 2), 'Message ID': d['MESSAGE_ID']
                } for d,h,_ in reversed(r['history'])]), width='stretch', hide_index=True)

elif page == 'Protocol Analyzer':
    st.header('Transaction evidence')
    folders = sorted((ROOT/'results'/'experiments').glob('*/emergency_results.csv'), reverse=True)
    if folders:
        selected = st.selectbox('Session',folders,format_func=lambda p:p.parent.name)
        data=pd.read_csv(selected)
        mid=st.selectbox('Message ID',data['MESSAGE_ID'].tolist()[::-1])
        st.dataframe(data[data.MESSAGE_ID==mid],width="stretch")
        p=selected.parent/'transmission_attempts.csv'
        if p.exists():
            a=pd.read_csv(p)
            st.dataframe(a[a.MESSAGE_ID==mid],width="stretch")
        logs=list((selected.parent/'process_logs').glob('*.log'))
        if logs:
            log=st.selectbox('Process log',logs,format_func=lambda p:p.name)
            st.code(log.read_text(encoding='utf-8',errors='replace')[-18000:])
    else:
        st.info('No transaction sessions found.')
    st.caption('CSV and process-log evidence, not a packet capture. Use Wireshark for raw UDP frames.')

elif page == 'Experiment Laboratory':
    st.header('Automated controlled experiments')
    trials=st.number_input('Trials per configuration',1,30,1)
    st.write(f'{8*trials} requests across four scenarios and two routing modes.')
    if st.button('Run experiment',disabled=active or busy,type='primary'):
        log=ROOT/'results'/'dashboard_experiment.log'
        log.parent.mkdir(exist_ok=True)
        with log.open('wb') as f:
            r['job']=subprocess.Popen([sys.executable,'-u','-m','experiments.experiment_runner','--trials',str(trials)],cwd=ROOT,stdout=f,stderr=subprocess.STDOUT)
        r['job_log']=log
        st.rerun()
    if active:
        st.info('Stop live infrastructure before running an experiment.')
    if r['job'] is not None:
        st.write('Process exit code:',r['job'].poll())
        st.button('Refresh experiment status')
        st.code(r['job_log'].read_text(encoding='utf-8',errors='replace')[-12000:])
        st.caption('Allow the runner to finish and restore configuration. Do not forcibly terminate it.')

else:
    st.header('Final research dataset')
    folder=ROOT/'results'/'analysis'
    st.caption('Precomputed final analysis; live demonstration does not overwrite these results.')
    table(folder/'scenario_summary.csv')
    for name in ['confirmation_pct','delivery_mean_ms','completion_mean_ms','recovery_mean_ms','overhead_pct']:
        p=folder/(name+'.png')
        if p.exists():
            st.image(str(p))
    with st.expander('Detailed latency statistics'):
        table(folder/'latency_statistics.csv')
    if (folder/'audit.json').exists():
        with st.expander('Dataset audit'):
            st.json(json.loads((folder/'audit.json').read_text(encoding='utf-8')))
