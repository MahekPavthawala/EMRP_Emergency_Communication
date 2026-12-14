"""EMRP Experiment Runner | v1.0.0 | 2026-12-14
Author: Mahekkumar Pavthawala
Purpose: repeated controlled single-path and multipath UDP experiments.
Dependencies: SystemController v1.0.1, EMRP configuration, standard library.
History: v1.0.0 initial implementation.
Testing: syntax checked; Windows integration pending.
Limitations: sequential localhost trials, deterministic simulated failures.
"""
import argparse
import csv
import json
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from collections import Counter
from pathlib import Path
from experiments.system_controller import SystemController, ROOT
from protocols.config import ROUTING_SINGLE, ROUTING_STATIC, ACK_TIMEOUT

SCENARIOS = ('A', 'B', 'D', 'E')
MODES = (ROUTING_SINGLE, ROUTING_STATIC)
EXPECTED = {
    'A': ('WIFI',), 'B': ('WIFI', 'CELLULAR'),
    'D': ('WIFI', 'CELLULAR', 'RELAY'), 'E': ('WIFI', 'CELLULAR'),
}

def utc():
    return datetime.now(timezone.utc).isoformat()

def save_json(path, data):
    path.write_text(json.dumps(data, indent=2), encoding='utf-8')

def append_row(path, row):
    exists = path.exists()
    with path.open('a', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(row))
        if not exists:
            writer.writeheader()
        writer.writerow(row)

def read_rows(path):
    with path.open(newline='', encoding='utf-8-sig') as stream:
        return list(csv.DictReader(stream))

def git_commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT,
                                       text=True, stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.SubprocessError):
        return None

def validate(scenario, mode, device, hub, attempts):
    paths = EXPECTED[scenario] if mode == ROUTING_STATIC else ('WIFI',)
    delivered = scenario == 'A' or mode == ROUTING_STATIC
    status = 'DELIVERED' if delivered else 'UNCONFIRMED'
    path = paths[-1] if delivered else 'NONE'
    outcomes = ['UNCONFIRMED'] * len(paths)
    if delivered:
        outcomes[-1] = 'ACK_RECEIVED'
    attempts = sorted(attempts, key=lambda a: int(a['ATTEMPT_NUMBER']))
    checks = {
        'status': device['STATUS'] == hub['STATUS'] == status,
        'delivered': device['DELIVERED'] == delivered and int(hub['DELIVERED']) == int(delivered),
        'path': hub['SUCCESSFUL_PATH'] == path,
        'attempts': int(hub['ATTEMPTS']) == len(paths) == len(attempts),
        'sequence': [a['PATH_ID'] for a in attempts] == list(paths),
        'outcomes': [a['OUTCOME'] for a in attempts] == outcomes,
        'retransmissions': int(hub['RETRANSMISSIONS']) == len(paths)-1,
        'timeouts': int(hub['ACK_TIMEOUTS']) == outcomes.count('UNCONFIRMED'),
        'power': hub['HUB_POWER_SOURCE'] == ('BACKUP' if scenario == 'E' else 'MAINS'),
    }
    return status, path, [name for name, ok in checks.items() if not ok]

def run(trials, output_dir=None):
    controller = SystemController(output_dir)
    folder = controller.output_dir
    total = trials * len(SCENARIOS) * len(MODES)
    started = time.monotonic()
    counts = Counter()
    configs = {}
    ids = set()
    state = 'FAILED'
    error = None
    print(f'Results directory: {folder}', flush=True)
    try:
        with controller:
            save_json(folder / 'experiment_metadata.json', {
                'started_utc': utc(), 'runner_version': '1.0.0',
                'controller_version': '1.0.1', 'git_commit': git_commit(),
                'python': sys.version, 'platform': platform.platform(),
                'trials_per_configuration': trials, 'planned_transactions': total,
                'scenarios': SCENARIOS, 'routing_modes': MODES,
                'ack_timeout_seconds': ACK_TIMEOUT,
                'design': 'Sequential deterministic localhost UDP experiments',
            })
            controller.start_infrastructure()
            for scenario in SCENARIOS:
                configs[scenario] = controller.configure_scenario(scenario)
                save_json(folder / 'scenario_configurations.json', configs)
                for mode in MODES:
                    controller.start_hub(routing_mode=mode, scenario=scenario)
                    try:
                        for trial in range(1, trials+1):
                            device = controller.send_emergency()
                            hub, attempts = controller.wait_for_records(device)
                            mid = device['MESSAGE_ID']
                            if mid in ids:
                                raise RuntimeError(f'Duplicate trial UUID: {mid}')
                            ids.add(mid)
                            append_row(folder / 'device_results.csv', {
                                'SCENARIO': scenario, 'ROUTING_MODE': mode,
                                'TRIAL': trial, **device})
                            status, path, failures = validate(scenario, mode, device, hub, attempts)
                            append_row(folder / 'experiment_validation.csv', {
                                'SCENARIO': scenario, 'ROUTING_MODE': mode, 'TRIAL': trial,
                                'MESSAGE_ID': mid, 'EXPECTED_STATUS': status,
                                'OBSERVED_STATUS': hub['STATUS'], 'EXPECTED_PATH': path,
                                'OBSERVED_PATH': hub['SUCCESSFUL_PATH'],
                                'RESULT': 'FAIL' if failures else 'PASS',
                                'FAILED_CHECKS': ';'.join(failures)})
                            counts['completed'] += 1
                            counts['failed_validation' if failures else 'passed_validation'] += 1
                            counts['delivered' if device['DELIVERED'] else 'unconfirmed'] += 1
                            counts['attempts'] += len(attempts)
                            counts['retransmissions'] += int(hub['RETRANSMISSIONS'])
                            counts['ack_timeouts'] += int(hub['ACK_TIMEOUTS'])
                            counts['successful_failovers'] += int(device['DELIVERED'] and len(attempts)>1)
                            done = counts['completed']
                            eta = (time.monotonic()-started)/done*(total-done)
                            print(f'[{done}/{total}] {scenario} {mode} trial {trial}: '
                                  f'{hub["STATUS"]} {hub["SUCCESSFUL_PATH"]} '
                                  f'{"FAIL" if failures else "PASS"}; ETA ~{eta:.0f}s', flush=True)
                    finally:
                        controller.stop_hub()
            emergency_rows = read_rows(controller.results_file)
            attempt_rows = read_rows(controller.attempts_file)
            if Counter(r['MESSAGE_ID'] for r in emergency_rows) != Counter(ids):
                raise RuntimeError('Final emergency UUID integrity check failed')
            if Counter(r['MESSAGE_ID'] for r in attempt_rows) != Counter({r['MESSAGE_ID']: int(r['ATTEMPTS']) for r in emergency_rows}):
                raise RuntimeError('Final attempt UUID integrity check failed')
            if len(attempt_rows) != counts['attempts'] or counts['completed'] != total:
                raise RuntimeError('Final record count mismatch')
        state = 'COMPLETE_WITH_MISMATCHES' if counts['failed_validation'] else 'PASS'
    except KeyboardInterrupt:
        state, error = 'INTERRUPTED', 'KeyboardInterrupt'
    except Exception as exc:
        error = repr(exc)
        print(error, file=sys.stderr)
    finally:
        summary = {'status': state, 'finished_utc': utc(), 'planned': total,
                   'elapsed_seconds': round(time.monotonic()-started, 3),
                   **{key: counts[key] for key in ('completed','passed_validation','failed_validation','delivered','unconfirmed','attempts','retransmissions','ack_timeouts','successful_failovers')},
                   'error': error}
        save_json(folder / 'execution_summary.json', summary)
        print(json.dumps(summary, indent=2))
        print(f'Results directory: {folder}')
    return 0 if state == 'PASS' else 1

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trials', type=int, default=1)
    parser.add_argument('--output-dir', type=Path)
    args = parser.parse_args()
    if args.trials < 1:
        parser.error('--trials must be positive')
    return run(args.trials, args.output_dir)

if __name__ == '__main__':
    sys.exit(main())
