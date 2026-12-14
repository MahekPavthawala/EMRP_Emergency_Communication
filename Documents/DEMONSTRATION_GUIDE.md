# EMRP Emergency Communication System

## Live Demonstration Guide

| Property | Description |
|---|---|
| Project | Fault-Tolerant Multi-Path Emergency Communication System for Elderly Assistance |
| Author | Mahekkumar Pavthawala |
| Institution | University of Detroit Mercy |
| Course | ELEE 5680 — Computer Networking |
| Target Project Release | v1.0.0 |
| Dashboard Version | v1.1.0 |
| Document Version | v1.0.0 |
| Date | December 14, 2026 |
| Recommended Demonstration Duration | 7–8 minutes |

---

## 1. Demonstration Objectives

The live demonstration illustrates the following capabilities of the implemented EMRP communication system:

- Custom application-layer communication over UDP.
- Emergency request generation and delivery confirmation.
- Single-path and multipath communication.
- Automatic cellular and relay failover.
- Simulated residential power failure.
- Backup-powered hub operation.
- Complete hub power-loss behavior.
- Communication following power restoration.
- Network-level packet verification.
- Experimental performance analysis.

The demonstration uses the actual implemented networking components rather than predefined transaction animations or hardcoded experimental outcomes.

---

## 2. Pre-Demonstration Preparation

### 2.1 Open the Project Directory

Open the EMRP project in Visual Studio Code.

Ensure that the terminal is located in the project root directory.

### 2.2 Verify Dependencies

```powershell
python -m pip check
```

Expected result:

```text
No broken requirements found.
```

### 2.3 Verify UDP Port Availability

```powershell
Get-NetUDPEndpoint |
Where-Object {
    $_.LocalPort -in @(25001,25002,25011,25012,25013,25020)
}
```

Expected result: No matching endpoints.

### 2.4 Verify Default Configuration

```powershell
Get-Content .\communication_paths\path_config.json
```

Confirm the following:

| Parameter | Expected Value |
|---|---|
| Residential Mains | Available |
| Hub Backup | Available |
| Wi-Fi | Enabled |
| Cellular | Enabled |
| Relay | Enabled |
| Wi-Fi Delay | 10 ms |
| Cellular Delay | 30 ms |
| Relay Delay | 60 ms |
| Packet Loss | 0% |

### 2.5 Prepare Supporting Materials

Keep the following materials readily accessible:

- Interactive EMRP dashboard.
- Final research presentation.
- Research poster.
- Wireshark packet captures.
- Final experimental results.
- Performance analysis figures.
- Source code repository.

Do not execute the complete 240-transaction experiment during the live presentation.

The original experimental dataset and generated figures should be used to present the completed research evaluation.

---

## 3. Launch the Interactive Dashboard

Execute:

```powershell
python -m streamlit run dashboard/app.py --server.address 127.0.0.1
```

Alternatively:

```powershell
.\launch_demo.bat
```

Open the dashboard in the web browser:

```text
http://127.0.0.1:8501
```

The dashboard provides five principal modules:

| Module | Purpose |
|---|---|
| Control Center | Infrastructure and routing management |
| Live Demonstration | Emergency communication and fault injection |
| Protocol Analyzer | Transaction and protocol inspection |
| Experiment Laboratory | Automated experimental execution |
| Performance Analytics | Research results and statistical visualization |

---

## 4. Demonstration Sequence

The recommended complete demonstration consists of ten emergency transactions.

| Demo | Condition | Routing Mode | Expected Outcome | Attempts |
|---|---|---|---|---:|
| DEMO-01 | Normal Operation | SINGLE_PATH | DELIVERED — WIFI | 1 |
| DEMO-02 | Normal Operation | STATIC_PRIORITY | DELIVERED — WIFI | 1 |
| DEMO-03 | Wi-Fi Failure | SINGLE_PATH | UNCONFIRMED | 1 |
| DEMO-04 | Wi-Fi Failure | STATIC_PRIORITY | DELIVERED — CELLULAR | 2 |
| DEMO-05 | Dual-Path Failure | SINGLE_PATH | UNCONFIRMED | 1 |
| DEMO-06 | Dual-Path Failure | STATIC_PRIORITY | DELIVERED — RELAY | 3 |
| DEMO-07 | Residential Power Failure | SINGLE_PATH | UNCONFIRMED | 1 |
| DEMO-08 | Residential Power Failure | STATIC_PRIORITY | DELIVERED — CELLULAR | 2 |
| DEMO-09 | Complete Hub Power Loss | STATIC_PRIORITY | UNCONFIRMED | 0 |
| DEMO-10 | Power Restoration | STATIC_PRIORITY | DELIVERED — WIFI | 1 |

Routing mode changes should be performed through the Control Center. Restart the communication hub or infrastructure as required by the dashboard controls.

Live communication and power configuration changes should be applied before generating each emergency request.

---

## 5. Demonstration 1 — Normal Single-Path Communication

### Configuration

| Parameter | Value |
|---|---|
| Scenario | A |
| Routing Mode | SINGLE_PATH |
| Mains | Available |
| Backup | Available |
| Wi-Fi | Enabled |
| Cellular | Enabled |
| Relay | Enabled |

### Procedure

1. Navigate to the Control Center.
2. Select SINGLE_PATH routing.
3. Start the communication infrastructure.
4. Navigate to Live Demonstration.
5. Generate an emergency request.

### Expected Results

| Metric | Expected Value |
|---|---|
| Status | DELIVERED |
| Successful Path | WIFI |
| Attempts | 1 |
| Retransmissions | 0 |
| ACK Timeouts | 0 |
| Hub Power Source | MAINS |
| Approximate Device Elapsed Time | 20–30 ms |

### Presentation Explanation

Under normal communication conditions, the baseline architecture successfully delivers the emergency request through residential Wi-Fi. The emergency server acknowledges the request, and the communication hub returns the delivery status to the emergency device.

---

## 6. Demonstration 2 — Normal Multipath Communication

### Configuration

Maintain all communication paths and power sources in their available states.

Change the routing architecture to STATIC_PRIORITY.

### Procedure

Generate a new emergency request.

### Expected Results

| Metric | Expected Value |
|---|---|
| Status | DELIVERED |
| Successful Path | WIFI |
| Attempts | 1 |
| Retransmissions | 0 |
| ACK Timeouts | 0 |
| Approximate Device Elapsed Time | 20–30 ms |

### Presentation Explanation

Although the proposed architecture provides three communication paths, it does not transmit through all three simultaneously. It uses the preferred Wi-Fi path first and therefore introduces no additional transmission attempts during normal operation.

---

## 7. Demonstration 3 — Wi-Fi Failure

### Configuration

| Parameter | Value |
|---|---|
| Scenario | B |
| Mains | Available |
| Backup | Available |
| Wi-Fi | Disabled |
| Cellular | Enabled |
| Relay | Enabled |

Apply the communication conditions.

### Test A — Single-Path Architecture

Select SINGLE_PATH and generate an emergency request.

| Metric | Expected Value |
|---|---|
| Status | UNCONFIRMED |
| Successful Path | NONE |
| Attempts | 1 |
| ACK Timeouts | 1 |
| Approximate Completion Time | 2 seconds |

### Test B — Multipath Architecture

Select STATIC_PRIORITY and generate a new emergency request.

| Metric | Expected Value |
|---|---|
| Status | DELIVERED |
| Successful Path | CELLULAR |
| Attempts | 2 |
| Retransmissions | 1 |
| Failover Events | 1 |
| ACK Timeouts | 1 |
| Approximate Completion Time | 2.07 seconds |

### Expected Communication Sequence

```text
Attempt 1: WIFI
    No acknowledgment
    Timeout

Attempt 2: CELLULAR
    Acknowledgment received

Final Status: DELIVERED
```

### Presentation Explanation

The single-path architecture cannot recover when Wi-Fi becomes unavailable. The proposed architecture detects the unsuccessful transmission through its acknowledgment timeout and automatically retransmits the same emergency request through cellular communication.

The original emergency identifier is preserved during retransmission.

---

## 8. Demonstration 4 — Dual-Path Communication Failure

### Configuration

| Parameter | Value |
|---|---|
| Scenario | D |
| Mains | Available |
| Backup | Available |
| Wi-Fi | Disabled |
| Cellular | Disabled |
| Relay | Enabled |

Apply the communication conditions.

### Test A — Single-Path Architecture

| Metric | Expected Value |
|---|---|
| Status | UNCONFIRMED |
| Attempts | 1 |
| Approximate Completion Time | 2 seconds |

### Test B — Multipath Architecture

| Metric | Expected Value |
|---|---|
| Status | DELIVERED |
| Successful Path | RELAY |
| Attempts | 3 |
| Retransmissions | 2 |
| Failover Events | 2 |
| ACK Timeouts | 2 |
| Approximate Completion Time | 4.14 seconds |

### Expected Communication Sequence

```text
Attempt 1: WIFI
    Timeout

Attempt 2: CELLULAR
    Timeout

Attempt 3: RELAY
    Acknowledgment received

Final Status: DELIVERED
```

### Presentation Explanation

This scenario demonstrates the importance of the tertiary communication path. Even when both residential Wi-Fi and cellular communication become unavailable, the system can deliver the emergency request through the remaining relay path.

The increased latency is primarily caused by two acknowledgment timeout intervals.

---

## 9. Demonstration 5 — Residential Power Failure

### Configuration

| Parameter | Value |
|---|---|
| Scenario | E |
| Mains | Unavailable |
| Backup | Available |
| Wi-Fi | Enabled |
| Cellular | Enabled |
| Relay | Enabled |

Apply the power and communication conditions.

Wi-Fi must remain administratively enabled for this demonstration.

### Test A — Single-Path Architecture

| Metric | Expected Value |
|---|---|
| Status | UNCONFIRMED |
| Hub Power Source | BACKUP |
| Attempts | 1 |
| ACK Timeouts | 1 |

### Test B — Multipath Architecture

| Metric | Expected Value |
|---|---|
| Status | DELIVERED |
| Hub Power Source | BACKUP |
| Successful Path | CELLULAR |
| Attempts | 2 |
| Retransmissions | 1 |
| Approximate Completion Time | 2.07 seconds |

### Presentation Explanation

Unlike the previous communication failure scenarios, Wi-Fi has not been administratively disabled.

Instead, residential mains power has become unavailable. Because the Wi-Fi gateway is modeled as mains-dependent, it suppresses packet forwarding.

The communication hub continues operating using simulated backup power and successfully retransmits the emergency request through the independently powered cellular path.

This demonstrates that backup power and communication path diversity must work together to maintain communication continuity.

---

## 10. Demonstration 6 — Complete Hub Power Loss

### Configuration

| Parameter | Value |
|---|---|
| Routing Mode | STATIC_PRIORITY |
| Mains | Unavailable |
| Backup | Unavailable |
| Wi-Fi | Enabled |
| Cellular | Enabled |
| Relay | Enabled |

Apply the power conditions and generate an emergency request.

### Expected Results

| Metric | Expected Value |
|---|---|
| Status | UNCONFIRMED |
| Hub Power Source | NONE |
| Successful Path | NONE |
| Attempts | 0 |
| Retransmissions | 0 |
| ACK Timeouts at Hub | 0 |
| Final Reason | HUB_POWER_LOSS |
| Device Waiting Time | Approximately 8 seconds |

### Presentation Explanation

This scenario demonstrates an important limitation of the proposed architecture.

Communication path diversity cannot compensate for complete loss of communication hub power. The hub suppresses emergency forwarding and cannot transmit a delivery-status notification.

The emergency device independently reports an unconfirmed outcome after its local timeout.

The hub process remains active only to model and record the simulated power-loss condition.

---

## 11. Demonstration 7 — Power Restoration

### Configuration

| Parameter | Value |
|---|---|
| Routing Mode | STATIC_PRIORITY |
| Mains | Available |
| Backup | Available |
| Wi-Fi | Enabled |
| Cellular | Enabled |
| Relay | Enabled |

Apply the restored power conditions.

Generate a new emergency request.

### Expected Results

| Metric | Expected Value |
|---|---|
| Status | DELIVERED |
| Hub Power Source | MAINS |
| Successful Path | WIFI |
| Attempts | 1 |
| Retransmissions | 0 |
| Approximate Completion Time | 20–30 ms |

### Presentation Explanation

After simulated power restoration, the communication architecture resumes processing new emergency requests.

Persistent recovery of previously unconfirmed emergency requests is outside the current implementation.

---

## 12. Protocol Analyzer Demonstration

Navigate to the Protocol Analyzer or expand the advanced transaction diagnostics.

Inspect a successful multipath failover transaction.

Highlight the following fields:

```text
PROTOCOL_VERSION
MESSAGE_TYPE
DEVICE_ID
MESSAGE_ID
TIMESTAMP
PRIORITY
PATH_ID
ATTEMPT_NUMBER
PAYLOAD
```

Compare the original transmission and retransmitted emergency messages.

The following fields remain unchanged:

```text
PROTOCOL_VERSION
MESSAGE_TYPE
DEVICE_ID
MESSAGE_ID
TIMESTAMP
PRIORITY
PAYLOAD
```

The following fields change during failover:

```text
PATH_ID
ATTEMPT_NUMBER
```

### Presentation Explanation

EMRP preserves the identity of the original emergency request across alternative communication paths. This enables the emergency server to recognize retransmissions and prevent duplicate incident registration during the same server execution.

---

## 13. Wireshark Demonstration

### 13.1 Recommended Packet Capture

Open:

```text
06_EMRP_WiFi_Failover.pcapng
```

Alternatively, demonstrate residential power failure using:

```text
11_EMRP_Residential_Power_Failure.pcapng
```

### 13.2 Display Filter

```text
udp.port == 25001 ||
udp.port == 25002 ||
udp.port == 25011 ||
udp.port == 25012 ||
udp.port == 25013 ||
udp.port == 25020
```

### 13.3 Wi-Fi Failover Evidence

| Frame | Communication |
|---:|---|
| 93 | Device → Hub |
| 94 | Hub → Wi-Fi Gateway |
| 107 | Hub → Cellular Gateway |
| 108 | Cellular Gateway → Server |
| 109 | Server → Cellular Gateway |
| 110 | Cellular Gateway → Hub |
| 111 | Hub → Device |

The interval between the Wi-Fi attempt and cellular retransmission was approximately 2002.459 ms.

### Presentation Explanation

The packet capture confirms that the communication system performs actual UDP datagram exchanges. The initial Wi-Fi attempt is followed by an acknowledgment timeout and retransmission through cellular communication.

The server acknowledgment is subsequently forwarded to the hub, which returns the final delivery status to the emergency device.

---

## 14. Experimental Results Demonstration

Navigate to Performance Analytics.

Present the results obtained from the original 240-transaction experimental dataset.

### 14.1 Delivery Confirmation

| Scenario | Single-Path | Multipath |
|---|---:|---:|
| Normal Operation | 100% | 100% |
| Wi-Fi Failure | 0% | 100% |
| Dual-Path Failure | 0% | 100% |
| Residential Power Failure | 0% | 100% |
| Overall | 25% | 100% |

### 14.2 Successful Delivery Latency

| Scenario | Multipath Mean |
|---|---:|
| Normal Operation | 21.882 ms |
| Wi-Fi Failure | 2069.834 ms |
| Dual-Path Failure | 4138.608 ms |
| Residential Power Failure | 2068.869 ms |

### 14.3 Experimental Summary

| Metric | Result |
|---|---:|
| Emergency Transactions | 240 |
| Transmission Attempts | 360 |
| Confirmed Deliveries | 150 |
| Successful Failover Transactions | 90 |
| Validation Passes | 240/240 |

### Presentation Explanation

The proposed architecture achieved a delivery confirmation rate of 100%, compared with 25% for the single-path baseline across the four equally weighted experimental scenarios.

This represents an improvement of 75 percentage points.

The improvement introduces additional retransmission overhead and acknowledgment timeout latency during communication failures.

These results apply to the controlled software experimental environment rather than arbitrary real-world emergency conditions.

---

## 15. Recommended Presentation Timing

| Activity | Allocated Time |
|---|---:|
| Dashboard and Architecture Introduction | 30 seconds |
| Normal Communication | 30 seconds |
| Wi-Fi Failure Comparison | 60 seconds |
| Dual-Path Failure Comparison | 60 seconds |
| Residential Power Failure | 60 seconds |
| Complete Power Loss and Restoration | 60 seconds |
| Protocol and Wireshark Inspection | 60 seconds |
| Experimental Results | 60 seconds |
| Conclusion | 30 seconds |
| Total | 7 minutes 30 seconds |

The allocated times include navigation, configuration changes, transaction execution, and verbal explanation.

---

## 16. Abbreviated Demonstration

If the available demonstration time is restricted, prioritize the following five transactions.

| Priority | Demonstration |
|---:|---|
| 1 | Normal multipath communication |
| 2 | Wi-Fi failure using single-path routing |
| 3 | Wi-Fi failure using multipath routing |
| 4 | Dual-path failure using multipath routing |
| 5 | Residential power failure using multipath routing |

These transactions demonstrate the central research contribution without repeating every integration test.

Complete hub power loss, power restoration, and additional baseline comparisons can be presented through recorded evidence or demonstrated during the question-and-answer session.

---

## 17. Demonstration Contingency Plan

### Dashboard Failure

If the dashboard cannot be launched, use the manual deployment procedure documented in DEPLOYMENT_GUIDE.md.

### Networking Startup Failure

Verify UDP port availability and confirm that no previous EMRP infrastructure instance remains active.

### Unexpected Transaction Outcome

Inspect the active routing mode, communication configuration, power availability, and diagnostic logs.

Do not alter experimental records or present an unexpected result as a successful transaction.

### Time Restriction

Use the abbreviated demonstration sequence.

### Live Demonstration Unavailable

Present the preserved Wireshark captures, experimental records, performance figures, and previously collected verification evidence.

Clearly identify these materials as recorded experimental evidence rather than live transactions.

---

## 18. Post-Demonstration Shutdown

Stop the communication infrastructure through the dashboard.

Terminate the Streamlit application using Ctrl+C.

Verify UDP port cleanup:

```powershell
Get-NetUDPEndpoint |
Where-Object {
    $_.LocalPort -in @(25001,25002,25011,25012,25013,25020)
}
```

Verify configuration restoration:

```powershell
Get-Content .\communication_paths\path_config.json
```

Ensure that all communication paths and both power sources have been restored to their default available states.

---

## 19. Demonstration Conclusion

The live demonstration illustrates the functional behavior of the Emergency Multi-Path Reliability Protocol under normal communication conditions, communication path failures, simulated residential power interruptions, and complete hub power loss.

The implemented architecture demonstrates that application-layer acknowledgment, sequential retransmission, communication path diversity, and simulated backup-powered operation can improve emergency delivery confirmation under controlled failure conditions.

The prototype remains an academic software implementation requiring further physical hardware integration, security development, and broader validation before operational deployment.

---

## Author

Mahekkumar Pavthawala

Graduate Student — Electrical and Computer Engineering

University of Detroit Mercy

Fall 2026

**End of Demonstration Guide**