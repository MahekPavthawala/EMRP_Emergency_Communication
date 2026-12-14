"""EMRP — System Controller | v1.0.1 | 2026-12-13
Author: Mahekkumar Pavthawala
Project release target: v0.7.0 (builds on v0.6.0).
Purpose: manage existing UDP processes, scenario configuration and device trials.
Dependencies: Python standard library and existing EMRP modules.
History: v1.0.0 initial controller; v1.0.1 CSV synchronization (BUG-002).
Testing status: v1.0.0 diagnostic passed with delay; v1.0.1 integration pending.
Limitations: exclusive local session, sequential transactions, simulated links.
"""
import atexit
import copy
import csv
import json
import math
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from uuid import uuid4

from protocols.config import (SERVER_ADDRESS, HUB_ADDRESS, DEVICE_ADDRESS,
                              GATEWAY_ADDRESSES, ROUTING_SINGLE, ROUTING_STATIC)
from emergency_device.device import send_emergency as device_send

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / 'communication_paths' / 'path_config.json'
SCENARIOS = {'A': (True, True, True, True, True),
             'B': (True, True, False, True, True),
             'D': (True, True, False, False, True),
             'E': (False, True, True, True, True),
             'POWER_TOTAL_LOSS': (False, False, True, True, True)}

class SystemController:
    """Own one local EMRP session. Use as a context manager for cleanup."""
    def __init__(self, output_dir=None):
        self.output_dir = Path(output_dir or ROOT / 'results' / 'experiments' /
            (datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '_' + uuid4().hex[:8])).resolve()
        self.output_dir.mkdir(parents=True, exist_ok=False)
        self.log_dir = self.output_dir / 'process_logs'
        self.log_dir.mkdir()
        self.results_file = self.output_dir / 'emergency_results.csv'
        self.attempts_file = self.output_dir / 'transmission_attempts.csv'
        self.original = CONFIG.read_bytes()
        self.baseline = json.loads(self.original)
        (self.output_dir / 'original_path_config.json').write_bytes(self.original)
        self.processes = {}
        self.device_socket = None
        self.scenario = None
        self.routing_mode = None
        self.changed = False
        self.closed = False
        atexit.register(self.stop_all)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.stop_all()

    def _check_open(self):
        if self.closed:
            raise RuntimeError('Controller is closed; create a new session.')

    @staticmethod
    def _atomic_write(data):
        # Replace only after the complete JSON is written. Retry Windows sharing errors.
        fd, name = tempfile.mkstemp(dir=CONFIG.parent, prefix='.emrp-', suffix='.tmp')
        try:
            with os.fdopen(fd, 'wb') as f:
                f.write(data)
            for attempt in range(20):
                try:
                    os.replace(name, CONFIG)
                    return
                except PermissionError:
                    if attempt == 19:
                        raise
                    time.sleep(.05)
        finally:
            Path(name).unlink(missing_ok=True)

    def _write_config(self, config):
        self._check_open()
        self._atomic_write((json.dumps(config, indent=4, allow_nan=False)+'\n').encode())
        self.changed = True

    def configure_scenario(self, scenario):
        if scenario not in SCENARIOS:
            raise ValueError(f'Unknown scenario: {scenario}')
        if 'hub' in self.processes:
            raise RuntimeError('Stop hub before changing experiment scenario label.')
        mains, backup, wifi, cell, relay = SCENARIOS[scenario]
        config = copy.deepcopy(self.baseline)
        config['SYSTEM_POWER'].update(MAINS_AVAILABLE=mains, HUB_BACKUP_AVAILABLE=backup)
        for path, enabled, delay in zip(('WIFI','CELLULAR','RELAY'), (wifi,cell,relay), (10,30,60)):
            config['PATHS'][path].update(ENABLED=enabled, DELAY_MS=delay, PACKET_LOSS=0.0,
                                         MAINS_DEPENDENT=(path=='WIFI'))
        self._write_config(config)
        self.scenario = scenario
        return config

    def _edit(self, path, key, value):
        config = json.loads(CONFIG.read_bytes())
        config['PATHS'][path][key] = value
        self._write_config(config)

    def set_path_enabled(self, path, enabled):
        if type(enabled) is not bool:
            raise ValueError('Enabled must be Boolean.')
        self._edit(path, 'ENABLED', enabled)

    def set_path_delay(self, path, delay_ms):
        delay_ms = float(delay_ms)
        if not math.isfinite(delay_ms) or delay_ms < 0:
            raise ValueError('Delay must be finite and nonnegative.')
        self._edit(path, 'DELAY_MS', delay_ms)

    def set_path_packet_loss(self, path, probability):
        probability = float(probability)
        if not 0 <= probability <= 1:
            raise ValueError('Loss probability must be in [0,1].')
        self._edit(path, 'PACKET_LOSS', probability)

    def set_power_state(self, mains_available, backup_available):
        if any(type(x) is not bool for x in (mains_available, backup_available)):
            raise ValueError('Power flags must be Boolean.')
        config = json.loads(CONFIG.read_bytes())
        config['SYSTEM_POWER'].update(MAINS_AVAILABLE=mains_available,
                                      HUB_BACKUP_AVAILABLE=backup_available)
        self._write_config(config)

    @staticmethod
    def _check_port(address):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
                s.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            s.bind(address)

    def _start(self, name, module, args, marker):
        self._check_open()
        if name in self.processes:
            raise RuntimeError(f'{name} already managed')
        log = self.log_dir / f'{name}_{uuid4().hex[:8]}.log'
        with log.open('wb') as stream:
            proc = subprocess.Popen([sys.executable, '-u', '-m', module, *args], cwd=ROOT,
                                    stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT)
        self.processes[name] = (proc, log)
        try:
            deadline = time.monotonic()+10
            while time.monotonic() < deadline:
                if proc.poll() is not None:
                    raise RuntimeError(f'{name} exited; inspect {log}')
                if marker in log.read_text(encoding='utf-8', errors='replace'):
                    return
                time.sleep(.05)
            raise TimeoutError(f'{name} startup not confirmed; inspect {log}')
        except BaseException:
            self._stop(name)
            raise

    def start_infrastructure(self):
        self._check_open()
        if self.processes or self.device_socket is not None:
            raise RuntimeError('Infrastructure already started.')
        for address in (SERVER_ADDRESS, HUB_ADDRESS, DEVICE_ADDRESS, *GATEWAY_ADDRESSES.values()):
            self._check_port(address)
        try:
            self.device_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
                self.device_socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            self.device_socket.bind(DEVICE_ADDRESS)
            self._start('server', 'emergency_server.server', [], 'Waiting for incoming EMRP messages...')
            for path in GATEWAY_ADDRESSES:
                self._start(path, 'communication_paths.gateway', ['--path',path], 'Waiting for incoming EMRP messages...')
        except BaseException:
            self.stop_all()
            raise

    def start_hub(self, routing_mode=ROUTING_STATIC, scenario=None):
        if routing_mode not in (ROUTING_SINGLE, ROUTING_STATIC):
            raise ValueError('Unsupported routing mode.')
        if self.device_socket is None:
            raise RuntimeError('Start infrastructure first.')
        self._check_port(HUB_ADDRESS)
        scenario = scenario or self.scenario or 'MANUAL'
        self._start('hub','emergency_hub.hub', ['--mode',routing_mode,'--scenario',scenario,
                    '--results-file',str(self.results_file),'--attempts-file',str(self.attempts_file)],
                    'Waiting for emergency requests...')
        self.routing_mode = routing_mode
        self.scenario = scenario

    def send_emergency(self):
        if self.device_socket is None or any(n not in self.processes or self.processes[n][0].poll() is not None
                                             for n in ('server','hub',*GATEWAY_ADDRESSES)):
            raise RuntimeError('All EMRP processes must be running.')
        result = device_send(self.device_socket)
        self.wait_for_records(result)
        return result

    @staticmethod
    def _matching_rows(path, message_id):
        try:
            with path.open(encoding='utf-8-sig', newline='') as stream:
                return [row for row in csv.DictReader(stream)
                        if row.get('MESSAGE_ID') == message_id
                        and None not in row and all(v is not None for v in row.values())]
        except (FileNotFoundError, PermissionError):
            return []

    def wait_for_records(self, result, timeout=3.0):
        message_id = result['MESSAGE_ID']
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            rows = self._matching_rows(self.results_file, message_id)
            attempts = self._matching_rows(self.attempts_file, message_id)
            if len(rows) > 1:
                raise RuntimeError(f'Duplicate emergency CSV rows: {message_id}')
            if rows:
                row = rows[0]
                count = int(row['ATTEMPTS'])
                if len(attempts) > count:
                    raise RuntimeError(f'Excess attempt records: {message_id}')
                if len(attempts) == count:
                    if sorted(int(a['ATTEMPT_NUMBER']) for a in attempts) != list(range(1, count+1)):
                        raise RuntimeError(f'Invalid attempt sequence: {message_id}')
                    if row['STATUS'] != result['STATUS'] or row['SCENARIO'] != self.scenario or row['ROUTING_MODE'] != self.routing_mode:
                        raise RuntimeError(f'Inconsistent transaction records: {message_id}')
                    if any(a['SCENARIO'] != self.scenario or a['ROUTING_MODE'] != self.routing_mode for a in attempts):
                        raise RuntimeError(f'Inconsistent attempt records: {message_id}')
                    return row, attempts
            if self.processes['hub'][0].poll() is not None:
                raise RuntimeError(f'Hub exited before CSV completion: {message_id}')
            time.sleep(.02)
        raise TimeoutError(f'Incomplete CSV records for {message_id}; inspect {self.log_dir}')

    def get_system_status(self):
        return {'configuration': json.loads(CONFIG.read_bytes()),
                'processes': {n: {'running': p.poll() is None, 'pid':p.pid, 'log':str(log)}
                              for n,(p,log) in self.processes.items()},
                'scenario':self.scenario,'routing_mode':self.routing_mode}

    def _stop(self, name):
        if name not in self.processes:
            return
        proc, _ = self.processes[name]
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=3)
        del self.processes[name]

    def stop_hub(self):
        self._stop('hub')

    def restore_configuration(self):
        if self.changed:
            self._atomic_write(self.original)
            self.changed = False

    def stop_all(self):
        if self.closed:
            return
        try:
            for name in reversed(list(self.processes)):
                self._stop(name)
        finally:
            if self.device_socket is not None:
                self.device_socket.close()
                self.device_socket = None
            self.restore_configuration()
        self.closed = True
        atexit.unregister(self.stop_all)
