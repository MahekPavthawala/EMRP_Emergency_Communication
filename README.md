# Emergency Multi-Path Reliability Protocol (EMRP)

## Design and Implementation of a Fault-Tolerant Multi-Path Emergency Communication System for Elderly Assistance

![Release](https://img.shields.io/badge/Release-v1.0.0-blue)
![Language](https://img.shields.io/badge/Language-Python-blue)
![Transport](https://img.shields.io/badge/Transport-UDP-orange)
![Protocol](https://img.shields.io/badge/Protocol-EMRP%20v1-green)
![Validation](https://img.shields.io/badge/Experimental%20Validation-240%2F240-green)
![Dashboard](https://img.shields.io/badge/Dashboard-Streamlit-red)

## 1. Project Information

| Property | Description |
|---|---|
| Author | Mahekkumar Pavthawala |
| Institution | University of Detroit Mercy |
| Department | Electrical and Computer Engineering |
| Course | ELEE 5680 — Computer Networking |
| Semester | Fall 2026 |
| Target Release | v1.0.0 |
| Protocol Version | EMRP v1 |
| Implementation Language | Python |
| Transport Protocol | UDP |
| Development Platform | Microsoft Windows |
| Interactive Interface | Streamlit |

---

## 2. Project Overview

The Emergency Multi-Path Reliability Protocol (EMRP) is an
application-layer communication protocol designed to improve the
reliability of emergency communication systems for elderly individuals.

Conventional residential emergency communication systems may depend
on a single communication path, making them vulnerable to router
failures, network outages, and residential power interruptions.

This project implements a fault-tolerant communication architecture
that provides three alternative communication paths:

- Residential Wi-Fi communication
- Cellular communication
- Low-power wireless relay communication

The communication hub automatically attempts alternative paths
when acknowledgment of an emergency request is not received
through the preferred communication path.

The implementation also incorporates simulated residential power
availability and backup power management.

The system is implemented as a software proof of concept using
independent UDP communication endpoints, configurable network
conditions, automated experiments, and an interactive dashboard.

---

## 3. Research Objectives

The primary objectives of this project are:

1. Design a custom application-layer emergency communication protocol.
2. Implement emergency communication over UDP.
3. Provide multiple alternative communication paths.
4. Implement automatic acknowledgment-based communication failover.
5. Prevent duplicate emergency incident registration.
6. Incorporate residential and backup power availability.
7. Compare single-path and multipath communication architectures.
8. Evaluate communication reliability, latency, and overhead.
9. Verify network transactions through packet captures.
10. Provide a reproducible experimental and demonstration environment.

---

## 4. System Architecture

```text
                     Emergency Device
                         UDP 25020
                             |
                             v
                     Communication Hub
                         UDP 25002
                             |
          +------------------+------------------+
          |                  |                  |
          v                  v                  v
     Wi-Fi Gateway     Cellular Gateway    Relay Gateway
       UDP 25011          UDP 25012          UDP 25013
          |                  |                  |
          +------------------+------------------+
                             |
                             v
                      Emergency Server
                         UDP 25001
                             |
                             v
                  Emergency Incident Handling
```

The emergency device generates an emergency request and forwards
it to the communication hub.

The hub selects a communication path according to the configured
routing policy and waits for an acknowledgment from the emergency
server.

If acknowledgment is not received within the configured timeout,
the multipath architecture attempts the next communication path.

The emergency server identifies emergency incidents using unique
message identifiers and prevents duplicate incident registration.

All communication endpoints operate on the local loopback
interface in the current implementation.

---

## 5. Communication Components

| Component | UDP Port | Responsibility |
|---|---:|---|
| Emergency Server | 25001 | Emergency reception, acknowledgment and duplicate detection |
| Communication Hub | 25002 | Routing, retransmission, failover and power management |
| Wi-Fi Gateway | 25011 | Residential communication path |
| Cellular Gateway | 25012 | Alternative cellular communication path |
| Relay Gateway | 25013 | Tertiary wireless relay communication path |
| Emergency Device | 25020 | Emergency request generation and delivery confirmation |

---

## 6. EMRP Protocol

EMRP operates at the application layer over UDP.

The protocol uses JSON-encoded messages and unique message
identifiers to provide application-level acknowledgment,
retransmission, and duplicate detection.

### Supported Message Types

| Message Type | Description |
|---|---|
| EMERGENCY | Emergency assistance request |
| ACK | Emergency server acknowledgment |
| HEARTBEAT | Communication availability request |
| HEARTBEAT_ACK | Heartbeat acknowledgment |
| STATUS | Emergency delivery status notification |

### Example Emergency Message

```json
{
    "PROTOCOL_VERSION": 1,
    "MESSAGE_TYPE": "EMERGENCY",
    "DEVICE_ID": "DEV001",
    "MESSAGE_ID": "550e8400-e29b-41d4-a716-446655440000",
    "TIMESTAMP": "2026-12-14T12:00:00+00:00",
    "PRIORITY": "HIGH",
    "PATH_ID": "WIFI",
    "ATTEMPT_NUMBER": 1,
    "PAYLOAD": "ASSISTANCE_REQUEST"
}
```

The original message identifier is preserved during
retransmission and communication path failover.

### Protocol Parameters

| Parameter | Default Value |
|---|---|
| Protocol Version | 1 |
| Transport Protocol | UDP |
| Encoding | UTF-8 JSON |
| Acknowledgment Timeout | 2 seconds |
| Maximum Attempts per Path | 1 |
| Maximum Message Buffer | 4096 bytes |
| Message Identification | UUID |

Heartbeat message support is implemented. Continuous heartbeat-based
routing and persistent message queuing are not implemented in
the current release.

---

## 7. Routing Architectures

### 7.1 System A — Single-Path Communication

The baseline architecture uses the residential Wi-Fi path
exclusively.

If acknowledgment is not received through Wi-Fi, the emergency
transaction is reported as unconfirmed.

```text
Emergency Device
       |
Communication Hub
       |
     Wi-Fi
       |
Emergency Server
```

### 7.2 System B — Static-Priority Multipath Communication

The proposed architecture attempts communication paths according
to the following priority:

```text
Wi-Fi -> Cellular -> Relay
```

If acknowledgment is not received through the current path,
the hub automatically attempts the next available candidate
in the configured routing sequence.

Transmission stops when acknowledgment is received or all
candidate paths have been exhausted.

The architecture does not transmit through all three paths
simultaneously during normal operation.

---

## 8. Power-Aware Communication

The communication hub incorporates simulated mains and backup
power availability.

| Mains Power | Backup Power | Hub Power Source |
|---|---|---|
| Available | Available | MAINS |
| Available | Unavailable | MAINS |
| Unavailable | Available | BACKUP |
| Unavailable | Unavailable | NONE |

The residential Wi-Fi path is dependent on mains power.

Cellular and relay gateways are modeled as independently
powered communication alternatives.

During residential power failure, the communication hub
can continue operating through its simulated backup supply.

Complete loss of hub power prevents emergency forwarding
and delivery-status transmission.

---

## 9. Default Communication Parameters

| Parameter | Wi-Fi | Cellular | Relay |
|---|---:|---:|---:|
| Routing Priority | 1 | 2 | 3 |
| Configured One-Way Delay | 10 ms | 30 ms | 60 ms |
| Default Packet Loss | 0% | 0% | 0% |
| Mains Dependency | Yes | No | No |
| Default Availability | Enabled | Enabled | Enabled |

These parameters represent configurable software models
rather than measurements from physical wireless networks.

---

## 10. Repository Structure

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
|
+-- results/
|   +-- analysis/
|   +-- experiments/
|   +-- test_reports/
|
+-- Documents/
+-- launch_demo.bat
+-- requirements-dashboard.txt
+-- README.md
+-- CHANGELOG.md
+-- .gitignore
```

---

## 11. Installation

### Prerequisites

- Python 3
- pip
- Git
- Streamlit
- pandas
- matplotlib
- Wireshark (optional, for packet inspection)

The project was developed and tested using Python 3.15.0
on Microsoft Windows.

### Clone the Repository

```powershell
git clone https://github.com/MahekPavthawala/EMRP_Emergency_Communication.git

cd EMRP_Emergency_Communication
```

### Install Dependencies

```powershell
python -m pip install -r requirements-dashboard.txt
```

### Verify Python Compilation

```powershell
python -m compileall -q protocols emergency_device emergency_server emergency_hub communication_paths experiments dashboard tests
```

---

## 12. Interactive Dashboard

The Streamlit dashboard provides an integrated interface
for operating the EMRP communication architecture.

### Launch the Dashboard

```powershell
python -m streamlit run dashboard/app.py --server.address 127.0.0.1
```

Alternatively:

```powershell
.\launch_demo.bat
```

Open the following address in a web browser:

```text
http://127.0.0.1:8501
```

### Dashboard Features

- Infrastructure startup and shutdown
- Routing policy selection
- Emergency request generation
- Communication path configuration
- Residential power failure simulation
- Backup power configuration
- Configurable path delays and packet loss
- Communication sequence visualization
- Transmission history
- Protocol diagnostics
- Automated experimentation
- Research performance visualization

The dashboard communicates with the actual UDP-based
networking components.

Stop the infrastructure before terminating the dashboard.

---

## 13. Manual Operation

The networking components may also be executed independently
using separate terminals.

### Terminal 1 — Emergency Server

```powershell
python -m emergency_server.server
```

### Terminal 2 — Wi-Fi Gateway

```powershell
python -m communication_paths.gateway --path WIFI
```

### Terminal 3 — Cellular Gateway

```powershell
python -m communication_paths.gateway --path CELLULAR
```

### Terminal 4 — Relay Gateway

```powershell
python -m communication_paths.gateway --path RELAY
```

### Terminal 5 — Communication Hub

For single-path communication:

```powershell
python -m emergency_hub.hub --mode SINGLE_PATH
```

For multipath communication:

```powershell
python -m emergency_hub.hub --mode STATIC_PRIORITY
```

### Terminal 6 — Emergency Device

```powershell
python -m emergency_device.device
```

Manual execution and dashboard-controlled execution should
not operate simultaneously because they use the same UDP ports.

---

## 14. Experimental Methodology

Four principal experimental scenarios were selected for
the final comparative evaluation.

| Scenario | Description |
|---|---|
| A | Normal communication operation |
| B | Residential Wi-Fi communication failure |
| D | Simultaneous Wi-Fi and cellular communication failure |
| E | Residential power failure with hub backup power |

Each scenario was evaluated using both communication
architectures.

### Experimental Configuration

| Parameter | Value |
|---|---:|
| Scenarios | 4 |
| Routing Architectures | 2 |
| Trials per Configuration | 30 |
| Total Emergency Requests | 240 |
| Transmission Attempts | 360 |
| Random Packet Loss | 0% |
| ACK Timeout | 2 seconds |

The experiments were executed sequentially using deterministic
communication failure conditions.

Additional functional tests evaluated complete hub power loss
and subsequent power restoration.

---

## 15. Automated Experimentation

### Smoke Test

```powershell
python -m experiments.experiment_runner --trials 1
```

### Repeated-Trial Regression

```powershell
python -m experiments.experiment_runner --trials 3
```

### Final Research Experiment

```powershell
python -m experiments.experiment_runner --trials 30
```

The experiment runner automatically configures communication
scenarios, launches networking components, generates emergency
requests, validates transaction outcomes, and records results.

Each experimental session produces:

- Emergency transaction records
- Transmission attempt records
- Emergency device results
- Experimental validation records
- Scenario configurations
- Experiment metadata
- Execution summary
- Process diagnostic logs

---

## 16. Experimental Results

### 16.1 Delivery Confirmation Rate

| Scenario | Single-Path | Multipath |
|---|---:|---:|
| A — Normal Operation | 100% | 100% |
| B — Wi-Fi Failure | 0% | 100% |
| D — Dual-Path Failure | 0% | 100% |
| E — Residential Power Failure | 0% | 100% |
| Overall | 25% | 100% |

The proposed multipath architecture achieved a 75-percentage-point
improvement in delivery confirmation across the four equally
weighted experimental scenarios.

![Delivery Confirmation](results/analysis/confirmation_pct.png)

### 16.2 Mean Successful Delivery Latency

| Scenario | Single-Path | Multipath |
|---|---:|---:|
| A | 22.076 ms | 21.882 ms |
| B | N/A | 2069.834 ms |
| D | N/A | 4138.608 ms |
| E | N/A | 2068.869 ms |

N/A indicates that no successful delivery was confirmed.

![Delivery Latency](results/analysis/delivery_mean_ms.png)

### 16.3 Mean Transaction Completion Time

| Scenario | Single-Path | Multipath |
|---|---:|---:|
| A | 22.076 ms | 21.882 ms |
| B | 2008.570 ms | 2069.834 ms |
| D | 2005.636 ms | 4138.608 ms |
| E | 2006.850 ms | 2068.869 ms |

![Completion Time](results/analysis/completion_mean_ms.png)

### 16.4 Mean Failover Recovery Time

| Scenario | Recovery Path | Mean Recovery Time |
|---|---|---:|
| B | Cellular | 62.146 ms |
| D | Relay | 2130.050 ms |
| E | Cellular | 62.152 ms |

Recovery time is measured from the first detected unsuccessful
transmission attempt to successful acknowledgment.

![Failover Recovery](results/analysis/recovery_mean_ms.png)

### 16.5 Communication Overhead

| Metric | Single-Path | Multipath |
|---|---:|---:|
| Emergency Requests | 120 | 120 |
| Confirmed Deliveries | 30 | 120 |
| Unconfirmed Deliveries | 90 | 0 |
| Transmission Attempts | 120 | 240 |
| Retransmissions | 0 | 120 |
| ACK Timeouts | 90 | 120 |
| Successful Failovers | 0 | 90 |

![Transmission Overhead](results/analysis/overhead_pct.png)

---

## 17. Performance Analysis

The performance analysis module processes experimental
datasets and generates statistical summaries and figures.

```powershell
python -m experiments.performance_analysis ".\results\experiments\EMRP_Final_Experimental_Dataset.zip" --output-dir ".\results\analysis"
```

Generated outputs include:

- Dataset integrity audit
- Scenario-level performance statistics
- Detailed latency statistics
- Delivery confirmation comparison
- Successful delivery latency comparison
- Transaction completion comparison
- Failover recovery comparison
- Retransmission overhead comparison

Research figures are exported in PNG and PDF formats.

---

## 18. Testing and Validation

The implementation was evaluated through component testing,
integration testing, automated experimentation, and network
packet inspection.

| Verification Component | Result |
|---|---|
| UDP Socket Communication | Passed |
| EMRP Message Validation | Passed |
| Emergency Server Operation | Passed |
| Duplicate Incident Detection | Passed |
| Communication Gateway Operation | Passed |
| Routing Unit Tests | 12/12 Passed |
| Power Management Unit Tests | 15/15 Passed |
| Power Integration Tests | 5/5 Passed |
| Automated Smoke Test | 8/8 Passed |
| Repeated-Trial Regression | 24/24 Passed |
| Final Experimental Validation | 240/240 Passed |
| Final Dataset Integrity Audit | Passed |
| Dashboard Emergency Generation | Verified |
| Final Configuration Restoration | Verified |
| UDP Port Cleanup | Verified |

### Routing and Power Regression

```powershell
python -m unittest tests.test_routing tests.test_power_manager -v
```

---

## 19. Wireshark Verification

Wireshark was used to inspect actual UDP communication
between the emergency device, communication hub, gateways,
and emergency server.

Example display filter:

```text
udp.port == 25001 ||
udp.port == 25002 ||
udp.port == 25011 ||
udp.port == 25012 ||
udp.port == 25013 ||
udp.port == 25020
```

Packet captures were used to verify emergency forwarding,
acknowledgment messages, retransmissions, communication
path failover, and power-related communication behavior.

Raw packet captures are maintained separately from the
source repository.

---

## 20. Research Contributions

The principal contributions of this project are:

- A custom application-layer emergency communication protocol.
- A modular UDP-based communication architecture.
- Acknowledgment-based multipath failover.
- Emergency incident duplicate detection.
- Simulated power-aware communication management.
- Reproducible single-path and multipath comparison.
- Automated experimental validation and statistical analysis.
- An interactive emergency communication demonstration platform.

---

## 21. Limitations

The current implementation is a controlled software
proof of concept.

Its principal limitations include:

- Localhost-based communication rather than physical wireless networks.
- Simulated network delay, packet loss, and power availability.
- Sequential emergency transaction processing.
- Static-priority routing rather than adaptive path optimization.
- No persistent emergency message queue.
- In-memory duplicate detection.
- No continuous heartbeat-based path selection.
- No production-grade authentication or encryption.
- No physical battery consumption measurements.
- No connection to actual emergency dispatch services.

The measured confirmation rates apply only to the tested
experimental configurations and should not be interpreted
as real-world emergency service reliability guarantees.

The system is not intended for production medical or
life-critical deployment.

---

## 22. Future Work

Potential extensions include:

- Adaptive cost-based communication path selection.
- Physical Wi-Fi, cellular, and low-power radio integration.
- Continuous communication path health monitoring.
- Persistent emergency message storage.
- Concurrent emergency device support.
- Secure message authentication and encryption.
- Hardware-based backup power management.
- Energy consumption measurement.
- Larger-scale network experimentation.
- Evaluation under stochastic packet loss and network congestion.

---

## 23. Development History

| Milestone | Development Component |
|---|---|
| v0.1.0 | Network Communication Foundation |
| v0.2.0 | EMRP Protocol and Emergency Server |
| v0.3.0 | End-to-End Emergency Communication |
| v0.4.0 | Communication Gateway Architecture |
| v0.5.0 | Multipath Routing and Failover |
| v0.6.0 | Power-Aware Communication |
| v0.7.0 | Automated Experimentation |
| v0.8.0 | Final Experimental Dataset |
| v0.9.0 | Performance Analysis |
| v0.9.1 | Interactive Dashboard |
| v0.9.2 | Dashboard Visualization Improvements |
| v1.0.0 | Final Academic Project Release |

The table describes development milestones. Intermediate
milestones do not necessarily correspond to separate Git tags.

---

## 24. AI-Assisted Development Disclosure

Generative AI tools were used to assist with software development,
debugging, documentation, experimental analysis, and visualization.

The author executed the networking components, conducted
experimental verification, reviewed the implementation,
and collected the reported experimental measurements.

---

## 25. Academic Disclaimer

This project was developed for academic research and educational
purposes as part of graduate coursework at the University of
Detroit Mercy.

The software is an experimental prototype and must not be used
as a substitute for certified emergency communication systems
or professional medical assistance services.

---

## Author

**Mahekkumar Pavthawala**

Graduate Student — Electrical and Computer Engineering

University of Detroit Mercy

Fall 2026