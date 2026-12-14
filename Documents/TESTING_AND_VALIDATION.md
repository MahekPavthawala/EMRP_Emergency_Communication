# EMRP Emergency Communication System

## Testing, Verification, and Validation Report

| Property | Description |
|---|---|
| Project | Fault-Tolerant Multi-Path Emergency Communication System for Elderly Assistance |
| Author | Mahekkumar Pavthawala |
| Institution | University of Detroit Mercy |
| Course | ELEE 5680 — Computer Networking |
| Target Project Release | v1.0.0 |
| Document Version | v1.0.0 |
| Date | December 14, 2026 |
| Testing Platform | Microsoft Windows |
| Python Version | 3.15.0 |
| Protocol Version | EMRP v1 |

---

## 1. Introduction

This document presents the testing, verification, and validation activities conducted during the development of the Emergency Multi-Path Reliability Protocol (EMRP) communication system.

The testing methodology evaluates individual software components, communication interfaces, protocol behavior, routing mechanisms, power-management functionality, automated experimental execution, and overall system performance.

The verification process was conducted incrementally throughout project development. Individual components were tested before integration into the complete communication architecture.

The final experimental evaluation compared single-path and static-priority multipath communication under four controlled communication scenarios.

---

## 2. Testing Objectives

The principal testing objectives were:

1. Verify UDP socket communication.
2. Verify EMRP message generation, encoding, decoding, and validation.
3. Verify emergency server operation.
4. Verify duplicate emergency incident detection.
5. Verify end-to-end emergency communication.
6. Verify independent communication gateway operation.
7. Verify configurable communication path conditions.
8. Verify automatic communication failover.
9. Verify single-path baseline behavior.
10. Verify simulated power-management functionality.
11. Verify automated experimental execution.
12. Verify experimental dataset integrity.
13. Verify network transactions through packet inspection.
14. Verify interactive dashboard operation.
15. Verify infrastructure shutdown and configuration restoration.

---

## 3. Testing Methodology

The verification process was divided into several testing levels.

| Testing Level | Purpose |
|---|---|
| Component Testing | Verify individual software modules |
| Unit Testing | Verify isolated routing and power-management logic |
| Protocol Testing | Verify EMRP message processing |
| Integration Testing | Verify communication between system components |
| Fault-Injection Testing | Evaluate controlled communication and power failures |
| Regression Testing | Verify existing functionality following modifications |
| Experimental Validation | Verify repeated comparative experimental outcomes |
| Packet-Level Verification | Inspect actual UDP communication |
| Dataset Validation | Verify completeness and consistency of experimental records |
| Interface Testing | Verify interactive dashboard operation |
| Deployment Testing | Verify startup, shutdown, and configuration restoration |

Testing was performed using Python verification scripts, application diagnostic logs, CSV records, JSON execution summaries, Wireshark packet captures, and interactive demonstrations.

---

## 4. Testing Environment

### 4.1 Software Environment

| Component | Version or Description |
|---|---|
| Operating System | Microsoft Windows |
| Python | 3.15.0 |
| Streamlit | 1.68.0 |
| pandas | 3.1.2 |
| matplotlib | 3.11.2 |
| Transport Protocol | UDP |
| Application Protocol | EMRP v1 |
| Packet Analysis | Wireshark |
| Network Interface | Localhost loopback |

### 4.2 Communication Endpoints

| Component | IP Address | UDP Port |
|---|---|---:|
| Emergency Server | 127.0.0.1 | 25001 |
| Communication Hub | 127.0.0.1 | 25002 |
| Wi-Fi Gateway | 127.0.0.1 | 25011 |
| Cellular Gateway | 127.0.0.1 | 25012 |
| Relay Gateway | 127.0.0.1 | 25013 |
| Emergency Device | 127.0.0.1 | 25020 |

### 4.3 Default Experimental Parameters

| Parameter | Value |
|---|---|
| Wi-Fi One-Way Delay | 10 ms |
| Cellular One-Way Delay | 30 ms |
| Relay One-Way Delay | 60 ms |
| Default Random Packet Loss | 0% |
| ACK Timeout | 2 seconds |
| Maximum Attempts per Path | 1 |
| Device Status Timeout | 8 seconds |
| Maximum Multipath Attempts | 3 |

Communication failures were introduced through configurable gateway availability and simulated power conditions.

The experimental environment did not include physical wireless communication hardware.

---

## 5. Acceptance Criteria

A test is classified as passed when the observed system behavior satisfies its predefined expected outcome.

A test is classified as failed when the observed behavior differs from its expected outcome.

A test is classified as pending when sufficient verification evidence has not yet been collected.

An emergency transaction classified as UNCONFIRMED may represent a successful test when communication failure is the expected experimental outcome.

Consequently, the automated validation pass rate must not be confused with the emergency delivery confirmation rate.

---

## 6. Stage 1 — UDP Communication Foundation

### 6.1 Objective

Verify that all communication endpoints can be initialized and that UDP datagrams can be exchanged between local processes.

### 6.2 Verification Script

```text
tests/test_sockets.py
```

### 6.3 Verification Matrix

| Test ID | Verification | Expected Outcome | Result |
|---|---|---|---|
| NET-001 | Emergency server socket | Successful binding to port 25001 | PASS |
| NET-002 | Communication hub socket | Successful binding to port 25002 | PASS |
| NET-003 | Wi-Fi gateway socket | Successful binding to port 25011 | PASS |
| NET-004 | Cellular gateway socket | Successful binding to port 25012 | PASS |
| NET-005 | Relay gateway socket | Successful binding to port 25013 | PASS |
| NET-006 | Emergency device socket | Successful binding to port 25020 | PASS |
| NET-007 | UDP communication | Successful datagram exchange | PASS |
| NET-008 | Bidirectional communication | Successful request and response | PASS |

The test identifiers in this matrix provide documentation-level traceability and do not necessarily correspond to individual Python unit-test method names.

### 6.4 Conclusion

The UDP communication foundation was successfully established.

All required communication endpoints were verified before implementation of the higher-level EMRP communication mechanisms.

---

## 7. Stage 2 — EMRP Protocol and Emergency Server Verification

### 7.1 Objective

Verify that the emergency server correctly processes valid EMRP messages, rejects invalid messages, acknowledges emergency requests, and prevents duplicate incident registration.

### 7.2 Verification Script

```text
tests/test_server.py
```

### 7.3 Functional Verification Matrix

| Test ID | Test Description | Expected Outcome | Result |
|---|---|---|---|
| SRV-001 | Valid emergency message | Emergency accepted and ACK generated | PASS |
| SRV-002 | Duplicate emergency message | ACK generated without additional incident registration | PASS |
| SRV-003 | Valid heartbeat message | HEARTBEAT_ACK generated | PASS |
| SRV-004 | Unsupported protocol version | Message rejected | PASS |
| SRV-005 | Missing mandatory field | Message rejected | PASS |
| SRV-006 | Malformed JSON | Message rejected | PASS |
| SRV-007 | Unsupported message type | Message rejected | PASS |

### 7.4 Server Diagnostic Results

The server regression produced the following diagnostic statistics.

| Statistic | Observed Value |
|---|---:|
| Total Received Packets | 7 |
| Valid Messages | 3 |
| Invalid Messages | 4 |
| Unique Emergency Incidents | 1 |
| Duplicate Emergency Messages | 1 |
| Emergency ACK Messages | 2 |
| Heartbeat Requests | 1 |
| Heartbeat ACK Messages | 1 |
| Transmission Errors | 0 |

The valid emergency request and its duplicate generated two acknowledgment messages while producing only one unique emergency incident.

This verifies the implemented in-memory duplicate detection mechanism.

### 7.5 Server Response Timing

| Transaction | Measured Response Time |
|---|---:|
| Valid Emergency Request | 0.951 ms |
| Duplicate Emergency Request | 0.414 ms |
| Heartbeat Request | 0.352 ms |
| Mean Response Time | 0.572 ms |

These measurements were collected during direct localhost server verification before integration of the modeled communication gateway delays.

They are not representative of the final gateway-based emergency communication architecture.

### 7.6 Packet-Level Evidence

Associated packet capture:

```text
01_EMRP_Server_Validation.pcapng
```

The capture contains emergency messages, acknowledgment messages, heartbeat communication, and invalid message submissions.

Application diagnostic records additionally verify that duplicate emergency messages did not produce duplicate incident registrations.

### 7.7 Conclusion

All seven principal server message-processing tests passed.

The emergency server demonstrated correct message validation, acknowledgment generation, heartbeat processing, and duplicate incident detection.

---

## 8. Stage 3 — End-to-End Emergency Communication

### 8.1 Objective

Verify communication between the emergency device, communication hub, and emergency server.

### 8.2 Verification Conditions

Three principal operating conditions were evaluated:

- Emergency server available.
- Emergency server unavailable.
- Emergency server restored.

### 8.3 Observed Results

| Test Condition | Device Outcome | Device Elapsed Time | Result |
|---|---|---:|---|
| Server Available | DELIVERED | 1.463 ms | PASS |
| Server Unavailable | UNCONFIRMED | 0.636 ms | PASS |
| Server Restored | DELIVERED | 1.249 ms | PASS |

The mean device-side elapsed time for the two confirmed transactions was:

```text
Mean = (1.463 + 1.249) / 2

Mean = 1.356 ms
```

The unavailable-server transaction encountered a Windows UDP communication error. Its elapsed time represents an unsuccessful transaction completion rather than successful delivery latency.

These tests were conducted before integration of the three communication gateways.

### 8.4 Packet-Level Evidence

Associated packet capture:

```text
03_EMRP_End_to_End_Communication.pcapng
```

The capture verifies the following communication sequence:

```text
Emergency Device → Communication Hub
Communication Hub → Emergency Server
Emergency Server → Communication Hub
Communication Hub → Emergency Device
```

### 8.5 Conclusion

The emergency device, communication hub, and emergency server successfully exchanged emergency requests, acknowledgments, and delivery-status notifications.

The system also demonstrated expected behavior during server unavailability and subsequent restoration.

---

## 9. Stage 4 — Communication Gateway Verification

### 9.1 Objective

Verify the independent operation of the Wi-Fi, cellular, and relay communication gateways.

### 9.2 Verification Script

```text
tests/test_gateways.py
```

### 9.3 Verification Matrix

| Test ID | Verification | Expected Outcome | Result |
|---|---|---|---|
| GW-001 | Wi-Fi emergency forwarding | Valid acknowledgment | PASS |
| GW-002 | Cellular emergency forwarding | Valid acknowledgment | PASS |
| GW-003 | Relay emergency forwarding | Valid acknowledgment | PASS |
| GW-004 | Wi-Fi heartbeat forwarding | Valid heartbeat acknowledgment | PASS |
| GW-005 | Cellular heartbeat forwarding | Valid heartbeat acknowledgment | PASS |
| GW-006 | Relay heartbeat forwarding | Valid heartbeat acknowledgment | PASS |
| GW-007 | Disabled Wi-Fi emergency forwarding | Packet suppressed | PASS |
| GW-008 | Disabled Wi-Fi heartbeat forwarding | Packet suppressed | PASS |
| GW-009 | Configured gateway delays | Expected relative timing behavior | PASS |
| GW-010 | Bidirectional gateway forwarding | Emergency and response forwarded | PASS |

These identifiers summarize verified gateway behaviors for documentation purposes.

### 9.4 Gateway Timing Results

| Communication Path | Configured One-Way Delay | Mean Emergency Response Time | Mean Heartbeat Response Time |
|---|---:|---:|---:|
| Wi-Fi | 10 ms | 22.412 ms | 21.546 ms |
| Cellular | 30 ms | 62.460 ms | 61.542 ms |
| Relay | 60 ms | 121.895 ms | 121.493 ms |

The measured response times are consistent with the configured bidirectional forwarding delays and additional software processing overhead.

### 9.5 Gateway Test Execution Summary

| Measurement | Result |
|---|---:|
| Evaluated Transactions | 18 |
| Acknowledged Transactions | 16 |
| Intentionally Suppressed Transactions | 2 |
| Expected Outcomes Observed | 18 |
| Unexpected Outcomes | 0 |

### 9.6 Packet-Level Evidence

Associated packet capture:

```text
04_EMRP_Gateway_Verification.pcapng
```

The capture verifies emergency and heartbeat communication through each gateway.

### 9.7 Conclusion

All three communication gateways demonstrated successful bidirectional communication and expected delay behavior.

The disabled-path tests additionally verified that gateway forwarding could be suppressed through the communication configuration.

---

## 10. Stage 5 — Routing Engine Unit Testing

### 10.1 Objective

Verify the communication path selection and retransmission preparation logic independently of the complete networking architecture.

### 10.2 Verification Script

```text
tests/test_routing.py
```

### 10.3 Unit-Test Execution

```powershell
python -m unittest tests.test_routing -v
```

### 10.4 Routing Verification Matrix

| Test ID | Verification | Result |
|---|---|---|
| RT-001 | Single-path candidate selection | PASS |
| RT-002 | Static-priority candidate selection | PASS |
| RT-003 | Gateway endpoint selection | PASS |
| RT-004 | Transmission attempt preparation | PASS |
| RT-005 | Emergency message field preservation | PASS |
| RT-006 | Original message remains unchanged | PASS |
| RT-007 | Invalid routing mode handling | PASS |
| RT-008 | Invalid communication path handling | PASS |
| RT-009 | Invalid attempt number handling | PASS |
| RT-010 | Unsupported adaptive routing handling | PASS |
| RT-011 | Routing mode switching | PASS |
| RT-012 | Routing information generation | PASS |

### 10.5 Test Summary

| Measurement | Result |
|---|---:|
| Unit Tests | 12 |
| Passed | 12 |
| Failed | 0 |
| Pass Rate | 100% |

### 10.6 Conclusion

The routing engine correctly implements single-path and static-priority multipath candidate selection.

Emergency message identifiers and original message information are preserved during transmission attempt preparation.

Adaptive routing remains explicitly unsupported in the current implementation.

---

## 11. Stage 6 — Multipath Communication Integration

### 11.1 Objective

Verify automatic acknowledgment-based communication failover through the integrated networking architecture.

### 11.2 Normal Communication — Scenario A

| Parameter | Configuration |
|---|---|
| Wi-Fi | Enabled |
| Cellular | Enabled |
| Relay | Enabled |
| Routing Mode | STATIC_PRIORITY |

Two preliminary normal-operation transactions produced the following results.

| Trial | Successful Path | Hub Delivery Latency | Attempts |
|---|---|---:|---:|
| 1 | Wi-Fi | 22.655 ms | 1 |
| 2 | Wi-Fi | 22.246 ms | 1 |

Mean successful delivery latency:

```text
Mean = 22.451 ms
```

No retransmissions or failover events were required.

Result: PASS.

### 11.3 Wi-Fi Failure — Scenario B

| Parameter | Configuration |
|---|---|
| Wi-Fi | Disabled |
| Cellular | Enabled |
| Relay | Enabled |
| Routing Mode | STATIC_PRIORITY |

Observed results:

| Measurement | Value |
|---|---|
| Final Status | DELIVERED |
| Successful Path | CELLULAR |
| Transmission Attempts | 2 |
| Retransmissions | 1 |
| Failover Events | 1 |
| ACK Timeouts | 1 |
| Wi-Fi Attempt Duration | 2002.186 ms |
| Cellular ACK Duration | 62.512 ms |
| Hub Delivery Latency | 2065.453 ms |
| Failover Recovery Time | 62.773 ms |

The communication hub automatically attempted cellular communication following the unsuccessful Wi-Fi transmission.

Result: PASS.

### 11.4 Dual-Path Failure — Scenario D

| Parameter | Configuration |
|---|---|
| Wi-Fi | Disabled |
| Cellular | Disabled |
| Relay | Enabled |
| Routing Mode | STATIC_PRIORITY |

Observed results:

| Measurement | Value |
|---|---|
| Final Status | DELIVERED |
| Successful Path | RELAY |
| Transmission Attempts | 3 |
| Retransmissions | 2 |
| Failover Events | 2 |
| ACK Timeouts | 2 |
| Wi-Fi Attempt Duration | 2013.208 ms |
| Cellular Attempt Duration | 2005.008 ms |
| Relay ACK Duration | 122.163 ms |
| Hub Delivery Latency | 4141.237 ms |
| Failover Recovery Time | 2127.653 ms |
| Device Elapsed Time | 4141.572 ms |

The communication hub automatically transitioned from Wi-Fi to cellular and subsequently to relay communication.

Result: PASS.

### 11.5 Single-Path Baseline Verification

| Scenario | Expected Status | Observed Status | Result |
|---|---|---|---|
| Normal Operation | DELIVERED | DELIVERED | PASS |
| Wi-Fi Failure | UNCONFIRMED | UNCONFIRMED | PASS |
| Dual-Path Failure | UNCONFIRMED | UNCONFIRMED | PASS |

The single-path architecture correctly avoided alternative communication paths when Wi-Fi failed.

### 11.6 Packet-Level Evidence

Associated captures:

```text
05_EMRP_Normal_Operation.pcapng
06_EMRP_WiFi_Failover.pcapng
07_EMRP_Dual_Path_Failover.pcapng
```

### 11.7 Conclusion

The integrated routing architecture demonstrated automatic communication failover while preserving emergency message identity.

The single-path architecture provided an appropriate baseline for subsequent comparative experiments.

---

## 12. Stage 7 — Power Management Unit Testing

### 12.1 Objective

Verify the simulated power-management logic independently of emergency communication.

### 12.2 Verification Script

```text
tests/test_power_manager.py
```

### 12.3 Unit-Test Execution

```powershell
python -m unittest tests.test_power_manager -v
```

### 12.4 Power-State Verification

| Mains Available | Backup Available | Expected Power Source | Expected Hub Operation |
|---|---|---|---|
| True | True | MAINS | Operational |
| True | False | MAINS | Operational |
| False | True | BACKUP | Operational |
| False | False | NONE | Unavailable |

The unit-test suite additionally evaluated power configuration loading, validation, state determination, and related power-management interfaces.

### 12.5 Test Summary

| Measurement | Result |
|---|---:|
| Power Management Unit Tests | 15 |
| Passed | 15 |
| Failed | 0 |
| Pass Rate | 100% |

### 12.6 Combined Routing and Power Regression

```powershell
python -m unittest tests.test_routing tests.test_power_manager -v
```

| Test Suite | Passed | Failed |
|---|---:|---:|
| Routing Engine | 12 | 0 |
| Power Management | 15 | 0 |
| Total | 27 | 0 |

### 12.7 Conclusion

The power-management module correctly determines the modeled operational state of the communication hub.

All routing and power-management unit tests passed during development verification.

---

## 13. Stage 8 — Power-Aware Communication Integration

### 13.1 Objective

Verify that simulated residential power availability influences emergency communication behavior as intended.

Five principal power integration tests were conducted.

### 13.2 PWR-INT-001 — Normal Power Operation

| Measurement | Observed Value |
|---|---|
| Mains Available | True |
| Backup Available | True |
| Routing Mode | STATIC_PRIORITY |
| Hub Power Source | MAINS |
| Successful Path | WIFI |
| Final Status | DELIVERED |
| Attempts | 1 |
| ACK Duration | 23.628 ms |
| Hub Delivery Latency | 24.529 ms |
| Device Elapsed Time | 25.279 ms |

Result: PASS.

### 13.3 PWR-INT-002 — Residential Power Failure with Multipath Routing

| Measurement | Observed Value |
|---|---|
| Mains Available | False |
| Backup Available | True |
| Routing Mode | STATIC_PRIORITY |
| Hub Power Source | BACKUP |
| Successful Path | CELLULAR |
| Final Status | DELIVERED |
| Attempts | 2 |
| Retransmissions | 1 |
| ACK Timeouts | 1 |
| Wi-Fi Attempt Duration | 2009.016 ms |
| Cellular ACK Duration | 63.303 ms |
| Hub Delivery Latency | 2073.747 ms |
| Failover Recovery Time | 63.967 ms |
| Device Elapsed Time | 2074.404 ms |

The Wi-Fi gateway remained administratively enabled but suppressed forwarding because residential mains power was unavailable.

Result: PASS.

### 13.4 PWR-INT-003 — Residential Power Failure with Single-Path Routing

| Measurement | Observed Value |
|---|---|
| Mains Available | False |
| Backup Available | True |
| Routing Mode | SINGLE_PATH |
| Hub Power Source | BACKUP |
| Successful Path | NONE |
| Final Status | UNCONFIRMED |
| Attempts | 1 |
| Retransmissions | 0 |
| ACK Timeouts | 1 |
| Hub Completion Time | 2008.470 ms |
| Device Elapsed Time | 2009.310 ms |

The hub remained operational through backup power but could not use an alternative communication path under the single-path routing policy.

Result: PASS.

### 13.5 PWR-INT-004 — Complete Hub Power Loss

| Measurement | Observed Value |
|---|---|
| Mains Available | False |
| Backup Available | False |
| Routing Mode | STATIC_PRIORITY |
| Hub Power Source | NONE |
| Successful Path | NONE |
| Final Status | UNCONFIRMED |
| Attempts | 0 |
| Retransmissions | 0 |
| ACK Timeouts | 0 |
| Final Reason | HUB_POWER_LOSS |
| Status Message Sent | No |
| Hub Internal Completion Time | 0.636 ms |
| Device Elapsed Time | 8003.169 ms |

The hub suppressed emergency forwarding and delivery-status transmission.

The emergency device independently reported an unconfirmed outcome following its local waiting interval.

The hub internal completion time must not be interpreted as successful delivery latency or device-side failure detection time.

Result: PASS.

### 13.6 PWR-INT-005 — Power Restoration

| Measurement | Observed Value |
|---|---|
| Mains Available | True |
| Backup Available | True |
| Hub Power Source | MAINS |
| Successful Path | WIFI |
| Final Status | DELIVERED |
| Attempts | 1 |
| ACK Duration | 22.667 ms |
| Hub Delivery Latency | 23.394 ms |
| Device Elapsed Time | 24.046 ms |

A newly generated emergency request was successfully delivered after power restoration.

Previously unconfirmed requests were not automatically recovered.

Result: PASS.

### 13.7 Power Integration Summary

| Test | Description | Result |
|---|---|---|
| PWR-INT-001 | Normal power operation | PASS |
| PWR-INT-002 | Backup-powered multipath communication | PASS |
| PWR-INT-003 | Backup-powered single-path failure | PASS |
| PWR-INT-004 | Complete hub power loss | PASS |
| PWR-INT-005 | Communication following power restoration | PASS |

### 13.8 Packet-Level Evidence

Associated captures:

```text
10_EMRP_Power_Integration_Normal.pcapng
11_EMRP_Residential_Power_Failure.pcapng
12_EMRP_Single_Path_Power_Failure.pcapng
13_EMRP_Complete_Hub_Power_Failure.pcapng
14_EMRP_Power_Restoration.pcapng
```

### 13.9 Conclusion

All five principal power integration tests produced their expected outcomes.

The implemented architecture demonstrated communication continuity during modeled residential power failure when backup hub power and an alternative communication path remained available.

Complete loss of hub power correctly prevented emergency forwarding.

---

## 14. Stage 9 — Automated System Controller Verification

### 14.1 Objective

Verify automated infrastructure management and experimental transaction collection.

### 14.2 Implementation

```text
experiments/system_controller.py
```

### 14.3 Verification Matrix

| Verification | Expected Outcome | Result |
|---|---|---|
| UDP Port Availability Checking | Occupied endpoints detected before startup | Verified |
| Infrastructure Startup | Required processes initialized | PASS |
| Process Readiness Detection | Startup readiness identified | PASS |
| Scenario Configuration | Correct experimental conditions applied | PASS |
| Emergency Generation | Device transaction executed | PASS |
| Transaction Record Collection | Matching emergency record collected | PASS |
| Transmission Record Collection | Matching attempt records collected | PASS |
| Record Synchronization | Transaction completion waits for required records | PASS |
| Infrastructure Shutdown | Child processes terminated | PASS |
| Configuration Restoration | Original configuration restored | PASS |
| UDP Port Cleanup | Communication ports released | PASS |

### 14.4 Controller Regression

The controller regression evaluated eight emergency transactions and collected twelve transmission attempt records.

| Measurement | Result |
|---|---:|
| Emergency Transactions | 8 |
| Transmission Records | 12 |
| Expected Record Counts | Satisfied |
| Configuration Restoration | Successful |
| UDP Port Cleanup | Successful |

### 14.5 Conclusion

The automated system controller successfully coordinated infrastructure operation, experimental conditions, emergency generation, and transaction record collection.

---

## 15. Stage 10 — Automated Experimental Framework

### 15.1 Objective

Verify the automated experiment runner before conducting the final comparative evaluation.

### 15.2 Implementation

```text
experiments/experiment_runner.py
```

### 15.3 Smoke Test

Execution command:

```powershell
python -m experiments.experiment_runner --trials 1
```

| Measurement | Result |
|---|---:|
| Experimental Scenarios | 4 |
| Routing Architectures | 2 |
| Trials per Configuration | 1 |
| Total Transactions | 8 |
| Passed | 8 |
| Failed | 0 |
| Execution Duration | 15.276 seconds |

### 15.4 Repeated-Trial Regression

Execution command:

```powershell
python -m experiments.experiment_runner --trials 3
```

| Measurement | Result |
|---|---:|
| Experimental Scenarios | 4 |
| Routing Architectures | 2 |
| Trials per Configuration | 3 |
| Total Transactions | 24 |
| Passed | 24 |
| Failed | 0 |
| Execution Duration | 44.324 seconds |

### 15.5 Conclusion

The automated experimental framework successfully reproduced the expected communication outcomes across repeated experimental configurations.

The smoke test and repeated-trial regression established readiness for the final research experiment.

---

## 16. Stage 11 — Final Experimental Validation

### 16.1 Objective

Evaluate and compare the single-path and static-priority multipath communication architectures under controlled communication and power failure conditions.

### 16.2 Experimental Execution

```powershell
python -m experiments.experiment_runner --trials 30
```

### 16.3 Experimental Design

```text
Total Transactions =
    Number of Scenarios
    × Number of Routing Architectures
    × Trials per Configuration

Total Transactions = 4 × 2 × 30

Total Transactions = 240
```

### 16.4 Experimental Session

```text
20261214T061659_ad6ee298
```

### 16.5 Experimental Validation Matrix

| Scenario | Routing Architecture | Trials | Expected Status | Expected Path | Validation Passes |
|---|---|---:|---|---|---:|
| A | Single-Path | 30 | DELIVERED | WIFI | 30 |
| A | Multipath | 30 | DELIVERED | WIFI | 30 |
| B | Single-Path | 30 | UNCONFIRMED | NONE | 30 |
| B | Multipath | 30 | DELIVERED | CELLULAR | 30 |
| D | Single-Path | 30 | UNCONFIRMED | NONE | 30 |
| D | Multipath | 30 | DELIVERED | RELAY | 30 |
| E | Single-Path | 30 | UNCONFIRMED | NONE | 30 |
| E | Multipath | 30 | DELIVERED | CELLULAR | 30 |
| Total | Both Architectures | 240 | — | — | 240 |

### 16.6 Execution Summary

| Measurement | Observed Result |
|---|---:|
| Total Emergency Transactions | 240 |
| Transmission Attempts | 360 |
| Device Result Records | 240 |
| Experimental Validation Records | 240 |
| Confirmed Deliveries | 150 |
| Unconfirmed Deliveries | 90 |
| Retransmissions | 120 |
| ACK Timeouts | 210 |
| Successful Failover Transactions | 90 |
| Validation Passes | 240 |
| Validation Failures | 0 |
| Validation Pass Rate | 100% |
| Execution Duration | 437.07 seconds |
| Execution Errors | 0 |

### 16.7 Architecture-Level Verification

| Measurement | Single-Path | Multipath |
|---|---:|---:|
| Emergency Transactions | 120 | 120 |
| Confirmed Deliveries | 30 | 120 |
| Unconfirmed Deliveries | 90 | 0 |
| Transmission Attempts | 120 | 240 |
| Retransmissions | 0 | 120 |
| ACK Timeouts | 90 | 120 |
| Successful Failover Transactions | 0 | 90 |
| Delivery Confirmation Rate | 25% | 100% |

### 16.8 Interpretation

All 240 emergency transactions satisfied their predefined experimental acceptance criteria.

The 90 unconfirmed single-path transactions were expected outcomes under the selected communication failure conditions and therefore did not constitute experimental validation failures.

The 100% multipath delivery confirmation rate applies exclusively to the four selected deterministic experimental scenarios.

The result does not establish guaranteed delivery under arbitrary network failures or real-world emergency conditions.

---

## 17. Stage 12 — Experimental Dataset Integrity

### 17.1 Objective

Verify that the final experimental dataset is complete, internally consistent, and suitable for performance analysis.

### 17.2 Dataset Files

```text
results/experiments/20261214T061659_ad6ee298/
```

Principal files:

```text
emergency_results.csv
transmission_attempts.csv
device_results.csv
experiment_validation.csv
experiment_metadata.json
scenario_configurations.json
execution_summary.json
original_path_config.json
```

### 17.3 Dataset Integrity Criteria

| Verification | Acceptance Criterion |
|---|---|
| Emergency Record Count | 240 records |
| Transmission Record Count | 360 records |
| Device Record Count | 240 records |
| Validation Record Count | 240 records |
| Emergency Identifier Consistency | Related records reference the same emergency identifier |
| Attempt Number Consistency | Attempts follow the expected sequence |
| Routing Mode Consistency | Records match the selected architecture |
| Scenario Consistency | Records match the configured scenario |
| Delivery Status Consistency | Device and hub outcomes agree for the final experiment |
| Successful Path Consistency | Successful path matches expected scenario behavior |
| Retransmission Count | Consistent with transmission attempt count |
| Failed Transaction Latency | Excluded from successful delivery latency statistics |
| Validation Outcome | All expected outcomes satisfied |

### 17.4 Analysis Audit

The performance analysis module generated a dataset integrity audit and statistical summaries.

Associated files:

```text
results/analysis/audit.json
results/analysis/scenario_summary.csv
results/analysis/latency_statistics.csv
```

The recorded final dataset audit completed successfully.

### 17.5 Dataset Preservation

The original research dataset was archived as:

```text
results/experiments/EMRP_Final_Experimental_Dataset.zip
```

The original experimental measurements should be preserved without modification.

Any reproduced experiment should be stored in a separate experimental session directory.

---

## 18. Stage 13 — Performance Analysis Verification

### 18.1 Objective

Verify the generation of statistical summaries and research figures from the final experimental dataset.

### 18.2 Implementation

```text
experiments/performance_analysis.py
```

### 18.3 Execution

```powershell
python -m experiments.performance_analysis ".\results\experiments\EMRP_Final_Experimental_Dataset.zip" --output-dir ".\results\analysis"
```

### 18.4 Analysis Output Verification

| Output | Status |
|---|---|
| Dataset Integrity Audit | Generated |
| Scenario Performance Summary | Generated |
| Detailed Latency Statistics | Generated |
| Delivery Confirmation Figure | Generated |
| Successful Delivery Latency Figure | Generated |
| Transaction Completion Figure | Generated |
| Failover Recovery Figure | Generated |
| Retransmission Overhead Figure | Generated |
| PNG Figure Export | Generated |
| PDF Figure Export | Generated |

### 18.5 Mean Successful Delivery Latency

| Scenario | Single-Path | Multipath |
|---|---:|---:|
| A | 22.076 ms | 21.882 ms |
| B | N/A | 2069.834 ms |
| D | N/A | 4138.608 ms |
| E | N/A | 2068.869 ms |

N/A indicates that no successful delivery was confirmed.

### 18.6 Conclusion

The performance analysis framework successfully processed the experimental dataset and generated statistical summaries and five principal research figures.

The analysis maintains a distinction between successful delivery latency, transaction completion time, failover recovery time, and retransmission overhead.

---

## 19. Stage 14 — Wireshark Packet-Level Verification

### 19.1 Objective

Verify that the observed application-level communication outcomes correspond to actual UDP datagram exchanges.

### 19.2 Display Filter

```text
udp.port == 25001 ||
udp.port == 25002 ||
udp.port == 25011 ||
udp.port == 25012 ||
udp.port == 25013 ||
udp.port == 25020
```

### 19.3 Packet Capture Evidence

| Capture File | Verification Purpose |
|---|---|
| 01_EMRP_Server_Validation.pcapng | Protocol validation and acknowledgment |
| 03_EMRP_End_to_End_Communication.pcapng | Initial end-to-end communication |
| 04_EMRP_Gateway_Verification.pcapng | Independent gateway operation |
| 05_EMRP_Normal_Operation.pcapng | Normal multipath operation |
| 06_EMRP_WiFi_Failover.pcapng | Cellular failover |
| 07_EMRP_Dual_Path_Failover.pcapng | Relay failover |
| 10_EMRP_Power_Integration_Normal.pcapng | Normal power-aware communication |
| 11_EMRP_Residential_Power_Failure.pcapng | Backup-powered cellular failover |
| 12_EMRP_Single_Path_Power_Failure.pcapng | Single-path power failure |
| 13_EMRP_Complete_Hub_Power_Failure.pcapng | Suppressed forwarding |
| 14_EMRP_Power_Restoration.pcapng | Communication following restoration |

The table identifies principal evidence files and is not an exhaustive inventory of every development capture.

### 19.4 Detailed Packet Verification — Wi-Fi Failure

Associated capture:

```text
06_EMRP_WiFi_Failover.pcapng
```

| Frame | Source Port | Destination Port | Message Type | Relative Time |
|---:|---:|---:|---|---:|
| 93 | 25020 | 25002 | EMERGENCY | 0.0000 ms |
| 94 | 25002 | 25011 | EMERGENCY | 0.5912 ms |
| 107 | 25002 | 25012 | EMERGENCY | 2003.0500 ms |
| 108 | 25012 | 25001 | EMERGENCY | 2033.9874 ms |
| 109 | 25001 | 25012 | ACK | 2034.8254 ms |
| 110 | 25012 | 25002 | ACK | 2065.3945 ms |
| 111 | 25002 | 25020 | STATUS | 2065.6580 ms |

The interval between the Wi-Fi attempt and cellular retransmission was approximately:

```text
2003.0500 - 0.5912 = 2002.4588 ms
```

The packet sequence demonstrates timeout-based failover from Wi-Fi to cellular communication.

The original emergency message identifier was preserved during retransmission.

### 19.5 Detailed Packet Verification — Residential Power Failure

Associated capture:

```text
11_EMRP_Residential_Power_Failure.pcapng
```

| Frame | Source Port | Destination Port | Message Type | Relative Time |
|---:|---:|---:|---|---:|
| 63 | 25020 | 25002 | EMERGENCY | 0.0000 ms |
| 64 | 25002 | 25011 | EMERGENCY | 0.9655 ms |
| 73 | 25002 | 25012 | EMERGENCY | 2010.7590 ms |
| 74 | 25012 | 25001 | EMERGENCY | 2042.0224 ms |
| 75 | 25001 | 25012 | ACK | 2042.9186 ms |
| 76 | 25012 | 25002 | ACK | 2073.6582 ms |
| 77 | 25002 | 25020 | STATUS | 2074.2524 ms |

The packet-level emergency transaction duration was approximately 2074.2524 ms.

The corresponding device-side measurement was 2074.404 ms.

The difference was approximately:

```text
2074.404 - 2074.2524 = 0.1516 ms
```

This demonstrates close agreement between packet-level timing and application-level elapsed time.

The simulated power failure condition is additionally established through the configuration and application diagnostic records.

### 19.6 Detailed Packet Verification — Complete Hub Power Loss

Associated capture:

```text
13_EMRP_Complete_Hub_Power_Failure.pcapng
```

Only one matching emergency transaction datagram was observed:

| Frame | Source Port | Destination Port | Message Type |
|---:|---:|---:|---|
| 47 | 25020 | 25002 | EMERGENCY |

No corresponding gateway forwarding, server acknowledgment, or delivery-status datagram was observed.

The application records additionally reported:

```text
ATTEMPTS = 0
FINAL_REASON = HUB_POWER_LOSS
STATUS_SENT = 0
```

This verifies the expected communication suppression behavior during simulated complete hub power loss.

### 19.7 Evidence Interpretation

Packet captures verify network-level communication behavior.

Application logs and experimental records are required to establish internal processing conditions, including:

- Duplicate incident registration.
- Gateway packet-drop reasons.
- Hub power state.
- Internal transaction completion.
- Experimental validation outcomes.

Packet absence alone does not independently establish the internal reason for communication failure.

---

## 20. Stage 15 — Interactive Dashboard Verification

### 20.1 Objective

Verify that the interactive dashboard operates the actual EMRP networking architecture and presents emergency transaction outcomes.

### 20.2 Dashboard Versions

| Version | Purpose |
|---|---|
| v1.0.0 | Initial integrated demonstration interface |
| v1.1.0 | Improved communication visualization and transaction presentation |

### 20.3 Functional Verification Matrix

| Verification | Status |
|---|---|
| Dashboard Startup | PASS |
| Infrastructure Startup | PASS |
| Emergency Request Generation | PASS |
| Successful Delivery Notification | PASS |
| Device Elapsed Time Presentation | PASS |
| Multipath Relay Failover | Verified in v1.0.0 |
| Dynamic Communication Conditions | Demonstrated |
| Emergency Device Timeout | PASS |
| Infrastructure Shutdown | PASS |
| Configuration Restoration | PASS |
| UDP Port Cleanup | PASS |
| Updated Communication Diagram | Visual acceptance pending |
| Updated Transmission History | Visual acceptance pending |
| Collapsible Diagnostics | Full acceptance pending |
| Session Transaction History | Full acceptance pending |

### 20.4 Dashboard v1.1.0 Runtime Results

| Transaction | Device Status | Device Elapsed Time |
|---|---|---:|
| 1 | DELIVERED | 22.920 ms |
| 2 | DELIVERED | 2067.047 ms |
| 3 | UNCONFIRMED | 8007.740 ms |

The observed timings are consistent with normal communication, timeout-based failover, and device-side status timeout behavior.

Exact routing paths and power states for these three transactions require confirmation from the associated hub transaction records.

### 20.5 Conclusion

The interactive dashboard successfully generated emergency transactions using the underlying UDP communication infrastructure.

The updated dashboard remains subject to final visual acceptance of its presentation-specific features.

---

## 21. Defect Identification and Resolution

### 21.1 BUG-001 — Windows UDP Socket Shutdown

| Property | Description |
|---|---|
| Defect ID | BUG-001 |
| Affected Component | UDP communication process shutdown |
| Problem | Blocking socket reception interfered with keyboard-interrupt handling |
| Impact | Networking processes could remain active during shutdown |
| Resolution | Introduced socket polling timeouts |
| Verification | Idle and active shutdown checks |
| Status | Resolved during development |

The correction improved process termination responsiveness and UDP resource cleanup.

### 21.2 BUG-002 — Experimental Record Synchronization

| Property | Description |
|---|---|
| Defect ID | BUG-002 |
| Affected Component | Automated system controller |
| Problem | Device delivery status could arrive before corresponding hub CSV records were written |
| Impact | Experimental sessions could terminate before collecting complete records |
| Resolution | Added matching transaction and transmission record synchronization |
| Verification | Eight-transaction controller regression |
| Status | Resolved during development |

The updated controller waits for the corresponding emergency transaction record and transmission attempt records before returning control to the experiment runner.

### 21.3 Dashboard Compatibility Refinement

Deprecated Streamlit interface parameters were updated in Dashboard v1.1.0.

The subsequent supplied runtime logs did not display the previous interface deprecation warnings.

### 21.4 Dependency Specification Correction

An invalid requirements file initially contained PowerShell commands rather than package specifications.

The correction replaced the invalid content with the verified package versions:

```text
streamlit==1.68.0
pandas==3.1.2
matplotlib==3.11.2
```

The installed environment passed dependency compatibility and package import checks.

Successful installation using the corrected consolidated requirements file remains a final acceptance item.

---

## 22. Final Configuration and Resource Cleanup

Following dashboard operation, the system configuration and UDP endpoint availability were verified.

### 22.1 UDP Port Verification

```powershell
Get-NetUDPEndpoint |
Where-Object {
    $_.LocalPort -in @(25001,25002,25011,25012,25013,25020)
}
```

Observed result: No matching UDP endpoints.

Result: PASS.

### 22.2 Configuration Restoration

| Parameter | Expected Value | Observed Value | Result |
|---|---|---|---|
| Mains Available | True | True | PASS |
| Backup Available | True | True | PASS |
| Wi-Fi Enabled | True | True | PASS |
| Cellular Enabled | True | True | PASS |
| Relay Enabled | True | True | PASS |
| Wi-Fi Delay | 10 ms | 10 ms | PASS |
| Cellular Delay | 30 ms | 30 ms | PASS |
| Relay Delay | 60 ms | 60 ms | PASS |
| Wi-Fi Packet Loss | 0 | 0 | PASS |
| Cellular Packet Loss | 0 | 0 | PASS |
| Relay Packet Loss | 0 | 0 | PASS |
| Routing Priority Metadata | Default | Default | PASS |
| Mains Dependency | Wi-Fi Only | Wi-Fi Only | PASS |
| Energy and Hop Parameters | Default | Default | PASS |

### 22.3 Python Environment Verification

| Verification | Result |
|---|---|
| Installed Dependency Versions | Verified |
| Python Dependency Compatibility | PASS |
| External Package Imports | PASS |
| Python Source Compilation | PASS |
| Environment Snapshot Generation | Completed without reported errors |
| Clean-Environment Installation | Not independently tested |

---

## 23. Requirements Traceability Matrix

| Requirement ID | Project Requirement | Verification Evidence | Status |
|---|---|---|---|
| REQ-001 | Emergency request generation | Device and end-to-end tests | Verified |
| REQ-002 | UDP communication | Socket and packet verification | Verified |
| REQ-003 | Custom EMRP protocol | Server message-processing tests | Verified |
| REQ-004 | Emergency acknowledgment | Server and integration tests | Verified |
| REQ-005 | Duplicate incident detection | SRV-002 and server statistics | Verified |
| REQ-006 | Wi-Fi communication path | Gateway verification | Verified |
| REQ-007 | Cellular communication path | Gateway verification | Verified |
| REQ-008 | Relay communication path | Gateway verification | Verified |
| REQ-009 | Automatic communication failover | Scenarios B and D | Verified |
| REQ-010 | Single-path baseline | Comparative experiments | Verified |
| REQ-011 | Residential power failure handling | PWR-INT-002 and PWR-INT-003 | Verified |
| REQ-012 | Backup power management | Power unit and integration tests | Verified |
| REQ-013 | Complete hub power-loss behavior | PWR-INT-004 | Verified |
| REQ-014 | Power restoration | PWR-INT-005 | Verified |
| REQ-015 | Configurable communication delays | Gateway timing measurements | Verified |
| REQ-016 | Configurable path availability | Fault-injection experiments | Verified |
| REQ-017 | Automated experimentation | Smoke, regression, and final experiments | Verified |
| REQ-018 | Performance measurements | CSV records and analysis outputs | Verified |
| REQ-019 | Network packet inspection | Wireshark captures | Verified |
| REQ-020 | Interactive demonstration | Streamlit runtime verification | Functional |
| REQ-021 | Infrastructure cleanup | UDP endpoint verification | Verified |
| REQ-022 | Configuration restoration | Final JSON configuration verification | Verified |
| REQ-023 | Continuous heartbeat monitoring | Not implemented | Deferred |
| REQ-024 | Persistent emergency queue | Not implemented | Deferred |
| REQ-025 | Adaptive routing | Not implemented | Deferred |
| REQ-026 | Physical wireless integration | Outside current prototype | Future work |

The requirement identifiers are assigned for documentation-level traceability.

---

## 24. Consolidated Verification Summary

| Verification Activity | Observed Result |
|---|---|
| UDP Communication Foundation | Passed |
| Server Message-Processing Tests | 7/7 passed |
| End-to-End Communication Conditions | 3/3 passed |
| Gateway Transaction Outcomes | 18/18 expected outcomes |
| Routing Unit Tests | 12/12 passed |
| Power Management Unit Tests | 15/15 passed |
| Combined Routing and Power Regression | 27/27 passed |
| Principal Power Integration Tests | 5/5 passed |
| Controller Regression | 8 transactions, 12 attempt records |
| Automated Smoke Test | 8/8 passed |
| Repeated-Trial Regression | 24/24 passed |
| Final Experimental Validation | 240/240 passed |
| Final Dataset Integrity Audit | Passed |
| Performance Analysis | Completed |
| Wireshark Communication Verification | Completed for documented cases |
| Dashboard Functional Verification | Demonstrated |
| Dashboard Full Visual Acceptance | Pending |
| Python Source Compilation | Passed |
| Final UDP Port Cleanup | Passed |
| Default Configuration Restoration | Passed |

The verification activities are not aggregated into a single cumulative test count because some regression suites repeat previously executed tests.

---

## 25. Testing Limitations

The verification methodology has the following limitations:

1. All communication endpoints operate through the local loopback interface.
2. Wireless communication paths are represented by software gateways.
3. Communication path delays are configured rather than physically measured.
4. Residential and backup power conditions are simulated.
5. The final comparative experiment uses deterministic failure conditions.
6. Random packet loss is configurable but was not varied in the final comparative experiment.
7. Large-scale concurrent emergency device operation was not evaluated.
8. Persistent message recovery following complete communication failure is not implemented.
9. Duplicate detection persistence across server restarts was not evaluated because persistent storage is not implemented.
10. Continuous heartbeat-based routing was not implemented.
11. Adaptive communication path optimization was not implemented.
12. Production-grade communication security was not evaluated.
13. Physical battery consumption was not measured.
14. Full dashboard v1.1.0 visual acceptance remains outstanding.
15. Installation on a completely independent computer has not been verified.

The observed experimental confirmation rates must therefore be interpreted within the scope of the selected software simulation conditions.

---

## 26. Reproduction Instructions

The principal verification activities can be reproduced using the following commands.

### 26.1 Source Compilation

```powershell
python -m compileall -q protocols emergency_device emergency_server emergency_hub communication_paths experiments dashboard tests
```

### 26.2 Routing and Power Management Unit Tests

```powershell
python -m unittest tests.test_routing tests.test_power_manager -v
```

### 26.3 Automated Smoke Test

```powershell
python -m experiments.experiment_runner --trials 1
```

### 26.4 Repeated-Trial Regression

```powershell
python -m experiments.experiment_runner --trials 3
```

### 26.5 Final Comparative Experiment

```powershell
python -m experiments.experiment_runner --trials 30
```

### 26.6 Performance Analysis

```powershell
python -m experiments.performance_analysis ".\results\experiments\EMRP_Final_Experimental_Dataset.zip" --output-dir ".\results\analysis_reproduction"
```

### 26.7 Interactive Dashboard

```powershell
python -m streamlit run dashboard/app.py --server.address 127.0.0.1
```

Only one complete networking infrastructure instance should operate at a time.

Component-specific verification scripts should be executed using the startup conditions described in their corresponding development documentation.

---

## 27. Evidence and Supporting Documents

The following directories and documents support the verification activities:

```text
tests/
results/test_reports/
results/experiments/
results/analysis/
results/captures/
Documents/PROTOCOL_SPECIFICATION.md
Documents/DEPLOYMENT_GUIDE.md
README.md
CHANGELOG.md
```

Raw packet captures and diagnostic logs may be distributed separately from the Git repository because they are excluded by the repository's ignore configuration.

---

## 28. Conclusion

The EMRP Emergency Communication System was evaluated through incremental component testing, protocol verification, unit testing, communication integration, simulated fault injection, automated experimentation, and packet-level inspection.

The implemented architecture demonstrated correct emergency message processing, acknowledgment-based retransmission, duplicate incident detection, static-priority multipath failover, and simulated power-aware communication.

The final comparative evaluation consisted of 240 emergency transactions and 360 transmission attempts.

All 240 transactions satisfied their predefined experimental acceptance criteria.

Across the four equally weighted experimental scenarios, the single-path architecture achieved a 25% delivery confirmation rate, while the multipath architecture achieved a 100% delivery confirmation rate.

The proposed architecture therefore demonstrated improved delivery confirmation under the selected controlled failure conditions, with additional latency and retransmission overhead during failover.

The results establish the functional feasibility of the implemented software architecture within its experimental scope.

Further physical hardware integration, security development, persistent message handling, concurrent operation, and broader experimental validation would be required before considering real-world emergency communication deployment.

---

## Author

Mahekkumar Pavthawala

Graduate Student — Electrical and Computer Engineering

University of Detroit Mercy

Fall 2026

**End of Testing, Verification, and Validation Report**