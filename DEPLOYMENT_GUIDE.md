# EMRP Emergency Communication System

## Installation, Deployment, and Operation Guide

| Property | Description |
|---|---|
| Project | Fault-Tolerant Multi-Path Emergency Communication System for Elderly Assistance |
| Author | Mahekkumar Pavthawala |
| Institution | University of Detroit Mercy |
| Course | ELEE 5680 — Computer Networking |
| Project Release | v1.0.0 |
| Document Version | v1.0.0 |
| Date | December 14, 2026 |

---

## 1. Introduction

This document provides instructions for installing, configuring, deploying, operating, and testing the Emergency Multi-Path Reliability Protocol (EMRP) communication system.

The implementation supports three principal operating methods:

1. Interactive dashboard operation.
2. Manual command-line operation.
3. Automated experimental operation.

All three methods utilize the same underlying UDP-based communication architecture.

The system is intended for academic research, experimental evaluation, and educational demonstration.

---

## 2. System Requirements

### 2.1 Hardware Requirements

The system does not require specialized networking hardware.

A conventional personal computer capable of executing Python applications and a web browser is sufficient for the current software implementation.

No physical cellular modem, wireless relay, emergency medical device, or backup battery is required.

Communication paths and power availability are represented through configurable software models.

### 2.2 Software Requirements

| Software | Version or Requirement |
|---|---|
| Operating System | Microsoft Windows — verified development platform |
| Python | 3.15.0 — development environment |
| pip | Compatible with installed Python version |
| Git | Repository management |
| Streamlit | 1.68.0 |
| pandas | 3.1.2 |
| matplotlib | 3.11.2 |
| Wireshark | Optional packet inspection |
| Npcap | Optional Windows loopback packet capture |
| Visual Studio Code | Optional source code inspection |
| Web Browser | Dashboard access |

The core networking components utilize Python's standard library. External Python packages are required for the interactive dashboard and performance analysis.

### 2.3 Communication Port Requirements

The following UDP ports must be available before launching the system.

| Component | IP Address | UDP Port |
|---|---|---:|
| Emergency Server | 127.0.0.1 | 25001 |
| Communication Hub | 127.0.0.1 | 25002 |
| Wi-Fi Gateway | 127.0.0.1 | 25011 |
| Cellular Gateway | 127.0.0.1 | 25012 |
| Relay Gateway | 127.0.0.1 | 25013 |
| Emergency Device | 127.0.0.1 | 25020 |

The interactive dashboard additionally uses TCP port 8501 by default.

No external network connectivity is required during normal prototype operation.

Internet access may be required during initial dependency installation and repository cloning.

---

## 3. Project Installation

### 3.1 Obtain the Source Code

Clone the project repository using Git:

```powershell
git clone https://github.com/MahekPavthawala/EMRP_Emergency_Communication.git
```

Navigate to the project directory:

```powershell
cd EMRP_Emergency_Communication
```

Alternatively, extract the provided project submission archive into a local directory.

All subsequent commands should be executed from the project root unless otherwise specified.

### 3.2 Verify Python Installation

```powershell
python --version
```

Verify pip availability:

```powershell
python -m pip --version
```

### 3.3 Optional Virtual Environment

A dedicated virtual environment is recommended to isolate project dependencies from other Python applications.

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell execution restrictions prevent activation, the virtual environment interpreter may be invoked directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Use the same interpreter for subsequent project commands.

### 3.4 Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

The legacy dashboard dependency entry point is also supported:

```powershell
python -m pip install -r requirements-dashboard.txt
```

### 3.5 Verify Dependencies

```powershell
python -m pip check
```

Verify the required external libraries:

```powershell
python -c "import streamlit; import pandas; import matplotlib; print('Dependency verification: PASS')"
```

### 3.6 Verify Source Compilation

```powershell
python -m compileall -q protocols emergency_device emergency_server emergency_hub communication_paths experiments dashboard tests
```

Successful execution without compilation errors indicates that the Python source files are syntactically valid.

---

## 4. Project Directory Structure

```text
EMRP_Emergency_Communication/
|
+-- protocols/
|   +-- config.py
|   +-- emrp.py
|
+-- emergency_device/
|   +-- device.py
|
+-- emergency_server/
|   +-- server.py
|
+-- emergency_hub/
|   +-- hub.py
|   +-- routing.py
|   +-- power_manager.py
|
+-- communication_paths/
|   +-- gateway.py
|   +-- path_config.json
|
+-- experiments/
|   +-- system_controller.py
|   +-- experiment_runner.py
|   +-- performance_analysis.py
|
+-- dashboard/
|   +-- app.py
|
+-- tests/
+-- Documents/
|
+-- results/
|   +-- analysis/
|   +-- experiments/
|   +-- captures/
|   +-- logs/
|   +-- test_reports/
|
+-- requirements.txt
+-- requirements-dashboard.txt
+-- launch_demo.bat
+-- README.md
+-- CHANGELOG.md
+-- .gitignore
```

Runtime directories may be generated during execution. Raw packet captures and temporary diagnostic logs may be supplied separately from the Git repository.

---

## 5. Pre-Deployment Verification

### 5.1 Verify UDP Port Availability

Execute the following PowerShell command:

```powershell
Get-NetUDPEndpoint |
Where-Object {
    $_.LocalPort -in @(25001,25002,25011,25012,25013,25020)
}
```

Expected result: No output.

If any endpoints are displayed, another application or previous EMRP instance may still be occupying the required ports.

Identify the corresponding process before attempting to terminate it.

### 5.2 Verify Default Communication Configuration

```powershell
Get-Content .\communication_paths\path_config.json
```

The default configuration should contain the following settings.

| Parameter | Wi-Fi | Cellular | Relay |
|---|---:|---:|---:|
| Enabled | True | True | True |
| One-Way Delay | 10 ms | 30 ms | 60 ms |
| Packet Loss | 0 | 0 | 0 |
| Priority | 1 | 2 | 3 |
| Mains Dependent | True | False | False |
| Modeled Energy Cost | 0.2 | 0.8 | 0.1 |
| Modeled Hop Count | 1 | 1 | 2 |

Both residential mains and hub backup power should initially be available.

Energy cost and hop-count parameters are reserved for potential future routing extensions. They are not used to optimize path selection in the implemented static-priority routing architecture.

### 5.3 Verify Routing and Power Management

```powershell
python -m unittest tests.test_routing tests.test_power_manager -v
```

Expected result:

```text
Ran 27 tests

OK
```

---

## 6. Deployment Method A — Interactive Dashboard

The interactive dashboard is the recommended deployment method for demonstrations and general system operation.

### 6.1 Launch the Dashboard

```powershell
python -m streamlit run dashboard/app.py --server.address 127.0.0.1
```

Alternatively, execute:

```powershell
.\launch_demo.bat
```

Open the following address in a web browser:

```text
http://127.0.0.1:8501
```

### 6.2 Dashboard Modules

| Module | Function |
|---|---|
| Control Center | Infrastructure management and routing configuration |
| Live Demonstration | Emergency request generation and failure simulation |
| Protocol Analyzer | Transaction records and diagnostic inspection |
| Experiment Laboratory | Automated experimental execution |
| Performance Analytics | Experimental statistics and research figures |

### 6.3 Start the Communication Infrastructure

Navigate to the Control Center.

Select the desired experimental scenario and routing architecture.

Start the communication infrastructure using the provided dashboard controls.

The system controller initializes the emergency server, communication gateways, communication hub, and emergency device socket as required.

Confirm that the infrastructure status indicates that the system is running.

### 6.4 Generate an Emergency Request

Navigate to the Live Demonstration module.

Verify the current communication and power configuration.

Select the emergency request generation control.

The emergency device generates an EMRP emergency message and forwards it to the communication hub.

The dashboard displays the resulting transaction information, including:

- Delivery confirmation status.
- Device-side elapsed time.
- Successful communication path.
- Hub power source.
- Transmission attempts.
- Retransmissions.
- Acknowledgment timeouts.
- Failover events.
- Communication sequence visualization.
- Transmission attempt history.
- Transaction metadata.

### 6.5 Inspect Protocol Diagnostics

Expand the advanced diagnostic section or navigate to the Protocol Analyzer.

The available diagnostic information includes transaction records, transmission attempt records, device results, and communication process logs.

The communication sequence visualization is generated from recorded transaction outcomes after the emergency transaction completes.

### 6.6 Stop the Dashboard

Stop the communication infrastructure using the dashboard controls.

Wait for infrastructure shutdown to complete.

Return to the terminal and press:

```text
Ctrl+C
```

Verify that all communication ports have been released.

---

## 7. Deployment Method B — Manual Command-Line Operation

Manual operation provides direct access to individual networking components.

Open six separate terminals in the project root.

### 7.1 Terminal 1 — Emergency Server

```powershell
python -m emergency_server.server
```

The server listens on UDP port 25001 and processes incoming EMRP messages.

### 7.2 Terminal 2 — Wi-Fi Gateway

```powershell
python -m communication_paths.gateway --path WIFI
```

The Wi-Fi gateway listens on UDP port 25011.

### 7.3 Terminal 3 — Cellular Gateway

```powershell
python -m communication_paths.gateway --path CELLULAR
```

The cellular gateway listens on UDP port 25012.

### 7.4 Terminal 4 — Relay Gateway

```powershell
python -m communication_paths.gateway --path RELAY
```

The relay gateway listens on UDP port 25013.

### 7.5 Terminal 5 — Communication Hub

For single-path communication:

```powershell
python -m emergency_hub.hub --mode SINGLE_PATH
```

For static-priority multipath communication:

```powershell
python -m emergency_hub.hub --mode STATIC_PRIORITY
```

The communication hub listens on UDP port 25002.

Only one communication hub instance should operate at a time.

### 7.6 Terminal 6 — Emergency Device

```powershell
python -m emergency_device.device
```

The emergency device uses UDP port 25020.

Select the emergency generation option from the displayed menu.

### 7.7 Observe Communication

Monitor the terminal outputs for the following events:

1. Emergency request generation.
2. Emergency reception by the communication hub.
3. Communication path selection.
4. Gateway forwarding.
5. Emergency server reception.
6. Server acknowledgment generation.
7. Acknowledgment reception by the communication hub.
8. Delivery-status notification to the emergency device.

If the preferred communication path fails, the multipath communication hub attempts the next candidate path after the acknowledgment timeout.

### 7.8 Manual Shutdown

Exit the emergency device menu.

Terminate the communication hub using Ctrl+C.

Terminate the three communication gateways.

Terminate the emergency server.

Verify that all six UDP ports have been released.

Restore any manually modified communication configuration parameters.

---

## 8. Communication Configuration

Communication path behavior is controlled through:

```text
communication_paths/path_config.json
```

### 8.1 Default Configuration

```json
{
    "CONFIG_VERSION": "1.0.0",
    "SYSTEM_POWER": {
        "MAINS_AVAILABLE": true,
        "HUB_BACKUP_AVAILABLE": true
    },
    "PATHS": {
        "WIFI": {
            "ENABLED": true,
            "DELAY_MS": 10,
            "PACKET_LOSS": 0,
            "PRIORITY": 1,
            "MAINS_DEPENDENT": true,
            "ENERGY_COST": 0.2,
            "HOP_COUNT": 1
        },
        "CELLULAR": {
            "ENABLED": true,
            "DELAY_MS": 30,
            "PACKET_LOSS": 0,
            "PRIORITY": 2,
            "MAINS_DEPENDENT": false,
            "ENERGY_COST": 0.8,
            "HOP_COUNT": 1
        },
        "RELAY": {
            "ENABLED": true,
            "DELAY_MS": 60,
            "PACKET_LOSS": 0,
            "PRIORITY": 3,
            "MAINS_DEPENDENT": false,
            "ENERGY_COST": 0.1,
            "HOP_COUNT": 2
        }
    }
}
```

### 8.2 Configuration Parameter Definitions

| Parameter | Description |
|---|---|
| ENABLED | Administrative availability of a communication path |
| DELAY_MS | Configured one-way gateway forwarding delay |
| PACKET_LOSS | Packet-drop probability between 0 and 1 |
| PRIORITY | Configured path priority metadata |
| MAINS_DEPENDENT | Whether the communication path requires residential mains power |
| ENERGY_COST | Modeled energy-cost parameter reserved for future extensions |
| HOP_COUNT | Modeled hop-count parameter reserved for future extensions |
| MAINS_AVAILABLE | Residential mains availability |
| HUB_BACKUP_AVAILABLE | Hub backup power availability |

The implemented routing engine uses the fixed Wi-Fi, cellular, and relay sequence defined in the shared protocol configuration.

Changing the PRIORITY metadata alone does not modify the implemented routing sequence.

---

## 9. Experimental Scenario Configuration

### 9.1 Scenario A — Normal Operation

| Parameter | Value |
|---|---|
| Mains Power | Available |
| Hub Backup | Available |
| Wi-Fi | Enabled |
| Cellular | Enabled |
| Relay | Enabled |

Expected result: Both architectures confirm emergency delivery through Wi-Fi.

### 9.2 Scenario B — Wi-Fi Failure

| Parameter | Value |
|---|---|
| Mains Power | Available |
| Hub Backup | Available |
| Wi-Fi | Disabled |
| Cellular | Enabled |
| Relay | Enabled |

Expected results:

- Single-path architecture: UNCONFIRMED.
- Multipath architecture: DELIVERED through cellular.

### 9.3 Scenario D — Dual-Path Failure

| Parameter | Value |
|---|---|
| Mains Power | Available |
| Hub Backup | Available |
| Wi-Fi | Disabled |
| Cellular | Disabled |
| Relay | Enabled |

Expected results:

- Single-path architecture: UNCONFIRMED.
- Multipath architecture: DELIVERED through relay.

### 9.4 Scenario E — Residential Power Failure

| Parameter | Value |
|---|---|
| Mains Power | Unavailable |
| Hub Backup | Available |
| Wi-Fi | Enabled |
| Cellular | Enabled |
| Relay | Enabled |

Although Wi-Fi remains administratively enabled, it becomes operationally unavailable because it depends on residential mains power.

Expected results:

- Hub power source: BACKUP.
- Single-path architecture: UNCONFIRMED.
- Multipath architecture: DELIVERED through cellular.

### 9.5 Additional Scenario — Complete Hub Power Loss

| Parameter | Value |
|---|---|
| Mains Power | Unavailable |
| Hub Backup | Unavailable |
| Wi-Fi | Enabled |
| Cellular | Enabled |
| Relay | Enabled |

Expected results:

- Hub power source: NONE.
- Gateway transmission attempts: 0.
- Delivery-status transmission: None.
- Emergency device outcome: UNCONFIRMED following its status timeout.

The hub software process remains active for simulation and diagnostic purposes but suppresses communication operations while modeled power is unavailable.

### 9.6 Additional Scenario — Power Restoration

Restore residential mains power and backup availability.

Ensure that all communication paths are enabled.

Generate a new emergency request.

Expected result: DELIVERED through Wi-Fi.

Previously unconfirmed emergency requests are not automatically retransmitted because persistent emergency message queuing is not implemented.

---

## 10. Expected Communication Behavior

| Scenario | Architecture | Status | Successful Path | Attempts |
|---|---|---|---|---:|
| A | Single-Path | DELIVERED | Wi-Fi | 1 |
| A | Multipath | DELIVERED | Wi-Fi | 1 |
| B | Single-Path | UNCONFIRMED | None | 1 |
| B | Multipath | DELIVERED | Cellular | 2 |
| D | Single-Path | UNCONFIRMED | None | 1 |
| D | Multipath | DELIVERED | Relay | 3 |
| E | Single-Path | UNCONFIRMED | None | 1 |
| E | Multipath | DELIVERED | Cellular | 2 |
| Complete Hub Power Loss | Multipath | UNCONFIRMED | None | 0 |
| Power Restoration | Multipath | DELIVERED | Wi-Fi | 1 |

### 10.1 Approximate Transaction Timing

| Communication Behavior | Expected Approximate Time |
|---|---:|
| Normal Wi-Fi delivery | 20–30 ms |
| Single-path acknowledgment timeout | 2 seconds |
| Cellular failover | 2.07 seconds |
| Relay failover | 4.14 seconds |
| Complete hub power loss — device timeout | 8 seconds |

These values are indicative of the default experimental configuration. Actual measurements may vary with operating system scheduling, process execution, and configured communication conditions.

An UNCONFIRMED status indicates that valid delivery confirmation was not obtained. It does not independently prove that an emergency message was never received by the server.

---

## 11. Deployment Method C — Automated Experimental Operation

The automated experiment runner provides reproducible execution of the comparative research methodology.

The dashboard and manually launched networking components must be stopped before starting automated experiments.

### 11.1 Smoke Test

```powershell
python -m experiments.experiment_runner --trials 1
```

Expected configuration:

- Four scenarios.
- Two routing architectures.
- One trial per configuration.
- Eight emergency transactions.

### 11.2 Repeated-Trial Regression

```powershell
python -m experiments.experiment_runner --trials 3
```

Expected configuration:

- Four scenarios.
- Two routing architectures.
- Three trials per configuration.
- Twenty-four emergency transactions.

### 11.3 Final Research Experiment

```powershell
python -m experiments.experiment_runner --trials 30
```

Expected configuration:

- Four scenarios.
- Two routing architectures.
- Thirty trials per configuration.
- Two hundred forty emergency transactions.
- Three hundred sixty transmission attempts under the default deterministic conditions.

The original final experimental execution required approximately 437 seconds.

Execution duration may vary across computers.

### 11.4 Experimental Output Files

Each automated experiment creates a unique session directory under:

```text
results/experiments/
```

The principal output files include:

| File | Description |
|---|---|
| emergency_results.csv | Hub-level emergency transaction records |
| transmission_attempts.csv | Individual transmission attempt records |
| device_results.csv | Device-side delivery results |
| experiment_validation.csv | Expected-outcome validation records |
| execution_summary.json | Overall experiment execution summary |
| experiment_metadata.json | Experiment configuration metadata |
| scenario_configurations.json | Scenario-specific configurations |
| original_path_config.json | Original communication configuration backup |
| process_logs/ | Networking component diagnostic logs |

### 11.5 Expected Final Experiment Results

| Metric | Expected Result |
|---|---:|
| Emergency Transactions | 240 |
| Transmission Attempts | 360 |
| Confirmed Deliveries | 150 |
| Unconfirmed Deliveries | 90 |
| Retransmissions | 120 |
| ACK Timeouts | 210 |
| Successful Failover Transactions | 90 |
| Validation Passes | 240 |
| Validation Failures | 0 |

These counts correspond to the default deterministic experimental conditions.

The measured transaction durations are expected to vary between repeated experimental executions.

---

## 12. Performance Analysis Deployment

### 12.1 Analyze the Original Research Dataset

```powershell
python -m experiments.performance_analysis ".\results\experiments\EMRP_Final_Experimental_Dataset.zip" --output-dir ".\results\analysis"
```

### 12.2 Analyze a Newly Generated Dataset

```powershell
python -m experiments.performance_analysis ".\results\experiments\SESSION_DIRECTORY" --output-dir ".\results\analysis_reproduction"
```

Replace SESSION_DIRECTORY with the actual experimental session directory.

Using a separate output directory preserves the original research figures and statistical results.

### 12.3 Generated Analysis Files

| File | Description |
|---|---|
| audit.json | Dataset integrity audit |
| scenario_summary.csv | Scenario-level performance summary |
| latency_statistics.csv | Detailed latency statistics |
| confirmation_pct.png/pdf | Delivery confirmation comparison |
| delivery_mean_ms.png/pdf | Successful delivery latency comparison |
| completion_mean_ms.png/pdf | Transaction completion comparison |
| recovery_mean_ms.png/pdf | Failover recovery comparison |
| overhead_pct.png/pdf | Retransmission overhead comparison |

The analysis distinguishes successful delivery latency from transaction completion time.

Unconfirmed emergency transactions do not contribute to successful delivery latency statistics.

---

## 13. Wireshark Packet Capture

### 13.1 Capture Interface Selection

Launch Wireshark.

Select the Npcap loopback capture interface.

The interface name may vary depending on the installed Wireshark and Npcap versions.

### 13.2 Display Filter

Apply the following display filter:

```text
udp.port == 25001 ||
udp.port == 25002 ||
udp.port == 25011 ||
udp.port == 25012 ||
udp.port == 25013 ||
udp.port == 25020
```

### 13.3 Capture Procedure

1. Start the required communication infrastructure.
2. Start packet capture on the loopback interface.
3. Configure the desired communication scenario.
4. Generate an emergency request.
5. Wait for transaction completion.
6. Stop packet capture.
7. Inspect the relevant UDP packets.
8. Save the capture in PCAPNG format.

### 13.4 Packet Inspection

Verify the following information where applicable:

- Source and destination UDP ports.
- EMRP message type.
- Emergency message identifier.
- Protocol version.
- Communication path identifier.
- Transmission attempt number.
- Server acknowledgment.
- Device delivery-status notification.
- Message identifier preservation across retransmissions.
- Time intervals between transmission attempts.

Packet captures provide network-level evidence of communication behavior. Internal duplicate detection, power state, and gateway packet-drop reasons should additionally be verified through application logs.

---

## 14. Troubleshooting

### 14.1 UDP Port Already in Use

Possible cause: A previous networking process remains active.

Diagnostic command:

```powershell
Get-NetUDPEndpoint |
Where-Object {
    $_.LocalPort -in @(25001,25002,25011,25012,25013,25020)
}
```

Identify the process using its OwningProcess value:

```powershell
Get-Process -Id PROCESS_ID
```

Terminate the process only after confirming that it belongs to an inactive or unintended EMRP instance.

### 14.2 Dashboard Does Not Start

Verify Streamlit installation:

```powershell
python -m pip show streamlit
```

Verify that the command is being executed from the project root.

Check whether TCP port 8501 is already occupied:

```powershell
Get-NetTCPConnection -LocalPort 8501 -ErrorAction SilentlyContinue
```

If necessary, launch the dashboard on another available TCP port:

```powershell
python -m streamlit run dashboard/app.py --server.address 127.0.0.1 --server.port 8502
```

### 14.3 Python Module Not Found

Verify the current working directory:

```powershell
Get-Location
```

Verify that the project directories are present.

Launch networking modules using the documented `python -m` commands.

### 14.4 Dependency Installation Failure

Inspect the dependency specification:

```powershell
Get-Content .\requirements.txt
```

The file should contain package requirements and comments only.

PowerShell commands must not be included inside the requirements file.

### 14.5 Emergency Delivery Unconfirmed

Inspect:

- Current routing architecture.
- Communication path availability.
- Residential mains availability.
- Hub backup power availability.
- Emergency server operation.
- Communication gateway operation.
- Hub and gateway diagnostic logs.
- Acknowledgment timeout records.

An unconfirmed emergency transaction may be the expected outcome of a configured failure scenario.

### 14.6 Experimental Validation Failure

Inspect:

```text
execution_summary.json
experiment_validation.csv
emergency_results.csv
transmission_attempts.csv
process_logs/
```

Confirm that no other EMRP instance was operating during the experiment.

Restore the default communication configuration before repeating the experiment.

Do not modify original experimental records to force validation success.

### 14.7 Configuration Not Restored

Stop all EMRP networking processes.

Restore the original configuration using the saved original_path_config.json file or the default configuration provided in Section 8.

Verify that both power sources and all three communication paths are enabled before restarting the system.

---

## 15. Final Shutdown and Configuration Restoration

After completing a demonstration or experiment:

1. Stop emergency request generation.
2. Stop the communication infrastructure.
3. Terminate the dashboard or manual networking terminals.
4. Verify that all UDP ports have been released.
5. Verify restoration of the default communication configuration.
6. Preserve required experimental records.
7. Preserve required packet captures.
8. Confirm that no unintended EMRP processes remain active.

Execute the final UDP verification:

```powershell
Get-NetUDPEndpoint |
Where-Object {
    $_.LocalPort -in @(25001,25002,25011,25012,25013,25020)
}
```

Expected result: No output.

Execute the final configuration verification:

```powershell
Get-Content .\communication_paths\path_config.json
```

Expected configuration:

- Residential mains available.
- Hub backup power available.
- Wi-Fi enabled.
- Cellular enabled.
- Relay enabled.
- Default delays restored.
- Packet loss restored to zero.

---

## 16. Operational Restrictions

The following restrictions apply to the current implementation:

- Only one complete EMRP infrastructure instance should operate at a time.
- Manual, dashboard, and automated experimental execution should not operate concurrently.
- Emergency transactions are intended to be generated sequentially.
- Communication configuration changes should be applied between emergency transactions for reproducible experiments.
- The system does not implement persistent emergency message queuing.
- The system does not provide production-grade communication authentication or encryption.
- The system does not measure physical wireless performance or battery consumption.
- The system must not be connected to actual emergency dispatch services for operational use.

---

## 17. Deployment Acceptance Checklist

| Verification | Acceptance Criterion |
|---|---|
| Python Installation | Interpreter executes successfully |
| Dependencies | Required packages import successfully |
| Source Compilation | No compilation errors |
| UDP Port Availability | All six required ports available |
| Routing Tests | 12/12 passed |
| Power Management Tests | 15/15 passed |
| Dashboard Startup | Local interface accessible |
| Normal Communication | Emergency delivery confirmed |
| Cellular Failover | Emergency delivery confirmed through cellular |
| Relay Failover | Emergency delivery confirmed through relay |
| Backup Power Operation | Hub continues operating through backup power |
| Complete Hub Power Loss | No gateway forwarding |
| Power Restoration | New emergency request successfully delivered |
| Automated Smoke Test | 8/8 transactions validated |
| Infrastructure Shutdown | All UDP ports released |
| Configuration Restoration | Default configuration restored |

---

## 18. Academic and Safety Disclaimer

The EMRP Emergency Communication System is an experimental academic prototype developed to investigate fault-tolerant communication architectures and application-layer reliability mechanisms.

All wireless communication paths, power conditions, and communication impairments are represented through controlled software models.

The system is not a certified medical device, emergency communication product, or replacement for professional emergency assistance services.

---

## Author

Mahekkumar Pavthawala

Graduate Student — Electrical and Computer Engineering

University of Detroit Mercy

Fall 2026

**End of Deployment Guide**