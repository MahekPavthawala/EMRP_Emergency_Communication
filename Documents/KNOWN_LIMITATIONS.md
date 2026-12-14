# EMRP Emergency Communication System

## Known Limitations and Future Development Roadmap

| Property | Description |
|---|---|
| Project | Fault-Tolerant Multi-Path Emergency Communication System for Elderly Assistance |
| Author | Mahekkumar Pavthawala |
| Institution | University of Detroit Mercy |
| Course | ELEE 5680 — Computer Networking |
| Target Project Release | v1.0.0 |
| Protocol Version | EMRP v1 |
| Document Version | v1.0.0 |
| Date | December 14, 2026 |
| Project Status | Academic Proof of Concept |

---

## 1. Introduction

The Emergency Multi-Path Reliability Protocol (EMRP) communication system was developed as an academic proof of concept to investigate fault-tolerant emergency communication through application-layer reliability mechanisms, alternative communication paths, and simulated power-aware operation.

The current implementation demonstrates the functional feasibility of the proposed architecture under controlled experimental conditions.

However, several technical, architectural, experimental, and operational limitations remain.

This document identifies these limitations, establishes the boundaries of the current implementation, and presents potential directions for future research and development.

---

## 2. Current Implementation Scope

The current implementation provides the following capabilities.

| Capability | Status |
|---|---|
| UDP-based emergency communication | Implemented |
| Custom EMRP application-layer protocol | Implemented |
| JSON message encoding and validation | Implemented |
| Emergency acknowledgment | Implemented |
| Unique emergency message identification | Implemented |
| In-memory duplicate incident detection | Implemented |
| Single-path baseline architecture | Implemented |
| Static-priority multipath architecture | Implemented |
| Automatic sequential failover | Implemented |
| Configurable communication gateway delays | Implemented |
| Configurable packet-loss probability | Implemented |
| Simulated residential power failure | Implemented |
| Simulated backup power operation | Implemented |
| Complete hub power-loss modeling | Implemented |
| Automated experimental execution | Implemented |
| Statistical performance analysis | Implemented |
| Wireshark packet-level verification | Demonstrated |
| Interactive demonstration dashboard | Implemented |
| Persistent emergency message recovery | Deferred |
| Adaptive routing optimization | Deferred |
| Continuous heartbeat monitoring | Deferred |
| Physical wireless integration | Future work |
| Production-grade security | Future work |

---

## 3. Communication Architecture Limitations

### LIM-001 — Localhost Communication Environment

**Category:** Network Architecture

All communication components operate through IPv4 localhost endpoints.

```text
127.0.0.1
```

The current implementation uses actual UDP datagram exchanges between independent software components, but these exchanges do not traverse physical wireless communication networks.

Consequently, the implementation does not directly evaluate:

- Wireless interference.
- Radio propagation.
- Physical network congestion.
- Cellular coverage variation.
- Wireless mobility.
- Physical network handover.
- Transmission range.

**Impact:** Experimental measurements cannot be directly generalized to physical communication networks.

**Proposed Improvement:** Deploy individual communication components across separate physical devices and network interfaces.

---

### LIM-002 — Simulated Communication Paths

**Category:** Communication Modeling

The Wi-Fi, cellular, and relay communication paths are represented by independent software gateway processes.

Each gateway models communication behavior using configurable availability, forwarding delay, packet loss, and power dependency.

The current implementation does not integrate physical Wi-Fi adapters, cellular modems, or low-power wireless transceivers as independent communication paths.

**Impact:** The demonstrated path diversity is logical rather than physically implemented.

**Proposed Improvement:** Integrate physical communication interfaces, including Wi-Fi, LTE/5G, and low-power wireless relay technologies.

---

### LIM-003 — Shared Infrastructure Dependencies

**Category:** Fault Tolerance

The communication architecture contains common components shared by all communication paths.

These include:

- Emergency device.
- Communication hub.
- Emergency server.
- Host computing environment.

Failure of a shared component may prevent communication through every available path.

**Impact:** Communication path diversity does not provide complete system redundancy.

**Proposed Improvement:** Introduce redundant communication hubs, distributed emergency servers, and independent infrastructure deployment.

---

## 4. Routing and Reliability Limitations

### LIM-004 — Static-Priority Routing

**Category:** Routing

The implemented multipath routing policy follows a fixed communication sequence.

```text
WIFI → CELLULAR → RELAY
```

Path selection does not dynamically consider measured latency, packet loss, communication cost, energy consumption, or current network congestion.

**Impact:** The preferred communication path may not always be the most efficient available path.

**Proposed Improvement:** Implement adaptive cost-based communication path selection.

A potential routing objective is:

```text
Ci = αDi + βLi + γEi + δHi
```

Where:

- Ci is the normalized cost of communication path i.
- Di is normalized communication delay.
- Li is normalized packet-loss estimate.
- Ei is normalized energy cost.
- Hi is normalized hop count.
- α, β, γ, and δ are nonnegative weighting coefficients.

Subject to:

```text
α + β + γ + δ = 1
```

The selected path would minimize the communication cost among available candidate paths.

```text
Selected Path = argmin(Ci)
```

Unavailable paths would be excluded from the candidate set or assigned an infinite cost.

The proposed model is a future routing extension and is not implemented in the current release.

---

### LIM-005 — Fixed Acknowledgment Timeout

**Category:** Communication Latency

The communication hub uses a fixed acknowledgment timeout of two seconds.

```text
ACK_TIMEOUT = 2.0 seconds
```

This timeout accounts for most of the observed failover latency.

| Communication Condition | Approximate Mean Delivery Latency |
|---|---:|
| Normal Wi-Fi | 22 ms |
| Cellular Failover | 2070 ms |
| Relay Failover | 4139 ms |

**Impact:** The system may wait unnecessarily before attempting an alternative communication path.

**Proposed Improvement:** Develop an adaptive retransmission timeout based on measured round-trip time and timing variation.

A possible estimator is:

```text
SRTTnew = (1 - a)SRTTold + aRTTsample

RTTVARnew = (1 - b)RTTVARold
            + b|SRTTold - RTTsample|

RTO = SRTT + K × RTTVAR
```

Minimum and maximum timeout bounds should be introduced to avoid excessive retransmissions and unreasonable waiting intervals.

---

### LIM-006 — No Continuous Heartbeat Monitoring

**Category:** Path Availability

EMRP supports HEARTBEAT and HEARTBEAT_ACK messages.

However, the current routing architecture does not periodically generate heartbeat requests or maintain a continuously updated communication availability table.

**Impact:** Communication path failure is generally detected only after an emergency transmission fails to produce an acknowledgment.

**Proposed Improvement:** Introduce periodic communication health monitoring.

A future path-state table could contain:

| Field | Purpose |
|---|---|
| PATH_ID | Communication path identifier |
| AVAILABLE | Estimated path availability |
| LAST_HEARTBEAT | Most recent heartbeat transmission |
| LAST_ACK | Most recent successful response |
| RTT_ESTIMATE | Estimated round-trip time |
| LOSS_ESTIMATE | Estimated packet-loss rate |
| FAILURE_COUNT | Consecutive unsuccessful probes |

The communication hub could use this information to avoid attempting paths already identified as unavailable.

---

### LIM-007 — Sequential Communication Only

**Category:** Reliability

The current implementation attempts communication paths sequentially.

Only one emergency transmission attempt is actively evaluated at a time.

**Impact:** Successful delivery through an alternative path is delayed until previous unsuccessful attempts terminate.

**Proposed Improvement:** Investigate alternative transmission strategies, including:

- Parallel multipath transmission.
- Delayed redundant transmission.
- Priority-dependent path duplication.
- Adaptive sequential and parallel transmission.

Parallel communication could reduce emergency delivery latency but would increase communication overhead and potentially energy consumption.

---

### LIM-008 — Limited Retransmission Policy

**Category:** Reliability

The current implementation permits one transmission attempt per candidate path.

| Architecture | Maximum Attempts |
|---|---:|
| Single-Path | 1 |
| Static-Priority Multipath | 3 |

The system does not retry the complete communication path sequence after all candidates have been exhausted.

**Impact:** Temporary communication interruptions may produce unconfirmed outcomes even if communication becomes available shortly afterward.

**Proposed Improvement:** Introduce configurable retransmission limits, bounded retry intervals, emergency expiration policies, and persistent message recovery.

---

### LIM-009 — No Persistent Emergency Message Queue

**Category:** Message Persistence

Emergency requests are processed within their current transaction lifecycle.

If all communication paths fail, the emergency request is not automatically stored for future retransmission.

**Impact:** Previously unconfirmed emergency requests cannot automatically recover when communication is restored.

**Proposed Improvement:** Implement a persistent store-and-forward mechanism.

A future emergency queue could maintain:

| Field | Purpose |
|---|---|
| MESSAGE_ID | Original emergency identifier |
| DEVICE_ID | Originating emergency device |
| PAYLOAD | Emergency request information |
| PRIORITY | Emergency priority |
| CREATED_AT | Original creation time |
| LAST_ATTEMPT | Most recent transmission attempt |
| RETRY_COUNT | Number of retransmissions |
| STATUS | Current delivery state |
| EXPIRATION_TIME | Emergency validity limit |

Potential queue states include:

```text
PENDING
TRANSMITTING
RETRY_SCHEDULED
DELIVERED
EXPIRED
```

Persistent recovery would require additional testing to ensure that stale emergency requests are handled appropriately.

---

### LIM-010 — In-Memory Duplicate Detection

**Category:** Message Integrity

The emergency server maintains accepted emergency identifiers in memory.

Duplicate detection operates during the current server execution.

**Impact:** Previously accepted emergency identifiers are lost when the server restarts.

**Proposed Improvement:** Introduce persistent incident storage with a unique constraint on MESSAGE_ID and a defined retention policy.

The existing mechanism does not establish a permanent exactly-once delivery guarantee.

---

## 5. Power Management Limitations

### LIM-011 — Simulated Power Availability

**Category:** Power Management

Residential mains availability and backup power availability are represented through Boolean configuration parameters.

```json
{
    "MAINS_AVAILABLE": true,
    "HUB_BACKUP_AVAILABLE": true
}
```

The current implementation does not physically measure voltage, current, battery capacity, or electrical power.

**Impact:** The experimental results establish communication behavior under modeled power conditions rather than physical electrical performance.

**Proposed Improvement:** Integrate physical power monitoring, battery management, and automatic backup power switching.

---

### LIM-012 — No Battery Discharge Model

**Category:** Energy Management

Backup power is represented as either available or unavailable.

The implementation does not model:

- Battery state of charge.
- Battery discharge rate.
- Remaining operational lifetime.
- Battery aging.
- Charging efficiency.
- Communication-dependent power consumption.

**Impact:** Backup-powered operational duration cannot be estimated from the current experiments.

**Proposed Improvement:** Introduce a battery energy model.

A simplified future energy model is:

```text
Eremaining(t) = Einitial - ∫ P(τ)dτ
```

For approximately constant power consumption:

```text
Toperation ≈ Eusable / Paverage
```

Physical measurements would be required to establish realistic energy consumption parameters.

---

### LIM-013 — No Energy-Aware Routing

**Category:** Optimization

The communication configuration includes modeled energy-cost parameters.

These parameters are reserved for future routing extensions and are not used by the implemented static-priority routing engine.

**Impact:** The current architecture does not optimize communication path selection for energy efficiency.

**Proposed Improvement:** Incorporate measured or calibrated energy consumption into the adaptive routing objective.

A future optimization framework could minimize expected communication energy subject to delivery confirmation and latency requirements.

---

### LIM-014 — Complete Hub Power Loss

**Category:** System Availability

When both residential mains and backup power become unavailable, the communication hub suppresses emergency forwarding and delivery-status transmission.

The emergency device eventually reports an unconfirmed outcome.

**Impact:** Alternative communication paths cannot compensate for an unavailable communication hub.

**Proposed Improvement:** Investigate redundant hub architectures, independently powered emergency devices, and direct device-to-server communication alternatives.

---

## 6. Protocol and Security Limitations

### LIM-015 — No Cryptographic Authentication

**Category:** Cybersecurity

The current EMRP implementation performs message validation and endpoint consistency checking.

It does not cryptographically authenticate emergency devices, communication gateways, or emergency servers.

**Impact:** The protocol cannot establish trusted sender identity in an untrusted network environment.

**Proposed Improvement:** Introduce authenticated device enrollment, secure key management, and cryptographic message authentication.

---

### LIM-016 — No Message Confidentiality

**Category:** Data Privacy

EMRP messages are encoded as readable JSON objects.

The current implementation does not encrypt emergency message contents.

**Impact:** Sensitive information could be exposed if the protocol were deployed over an untrusted communication network.

**Proposed Improvement:** Investigate authenticated encryption and secure datagram transport mechanisms, such as DTLS.

---

### LIM-017 — No Cryptographic Replay Protection

**Category:** Protocol Security

EMRP uses unique message identifiers and timestamps.

However, these fields do not provide cryptographic replay protection.

**Impact:** The current implementation cannot reliably distinguish legitimate retransmissions from maliciously replayed messages.

**Proposed Improvement:** Introduce authenticated timestamps, sequence numbers, replay windows, and persistent message identity management.

Legitimate emergency retransmissions must remain distinguishable from unauthorized message replay.

---

### LIM-018 — No Congestion or Flow Control

**Category:** Transport Reliability

EMRP operates over UDP and implements specialized acknowledgment-based reliability.

The current implementation does not provide general-purpose congestion control, adaptive transmission rates, or receiver flow control.

**Impact:** Large-scale communication could produce excessive traffic or processing delays.

**Proposed Improvement:** Investigate bounded transmission rates, congestion-aware retransmission, admission control, and application-level traffic management.

---

### LIM-019 — Limited Message Schema

**Category:** Protocol Extensibility

The current emergency payload primarily represents a generic assistance request.

The implementation does not define standardized structures for:

- Geographic location.
- Medical sensor readings.
- Emergency classification.
- Device battery status.
- User accessibility preferences.
- Emergency responder information.

**Impact:** The current protocol provides communication functionality without a complete medical information model.

**Proposed Improvement:** Develop a versioned and privacy-aware emergency payload schema.

---

### LIM-020 — Limited Message Size and Fragmentation Support

**Category:** Protocol Encoding

The implementation limits encoded EMRP messages to 4096 bytes.

Application-layer fragmentation and reassembly are not implemented.

**Impact:** Larger emergency payloads may exceed the supported message size. Additionally, physical networks may impose smaller practical datagram-size limits.

**Proposed Improvement:** Define appropriate message-size limits based on network MTU constraints and evaluate compact message encoding or controlled fragmentation.

---

## 7. Scalability and Software Limitations

### LIM-021 — Sequential Emergency Transaction Processing

**Category:** Scalability

The current communication hub is designed primarily for sequential emergency transaction processing.

Concurrent emergency requests from multiple devices are not comprehensively supported or evaluated.

**Impact:** Simultaneous emergency requests may experience delayed processing or unsuccessful transaction handling.

**Proposed Improvement:** Introduce asynchronous communication processing and independent transaction state management.

Potential implementation technologies include Python asyncio, worker queues, and event-driven networking.

---

### LIM-022 — No Priority-Based Scheduling

**Category:** Resource Management

EMRP emergency messages contain a PRIORITY field.

The current implementation does not use this field to schedule competing emergency transactions.

**Impact:** Emergency priority does not influence processing order.

**Proposed Improvement:** Implement priority-aware transaction scheduling with appropriate fairness and starvation-prevention mechanisms.

---

### LIM-023 — Single Emergency Server

**Category:** Infrastructure Availability

The current architecture uses one emergency server endpoint.

**Impact:** Emergency server unavailability can prevent successful delivery confirmation across all communication paths.

**Proposed Improvement:** Investigate replicated emergency servers, server failover, distributed incident storage, and consistent duplicate detection.

---

### LIM-024 — Limited Dashboard Concurrency

**Category:** User Interface

The interactive dashboard is intended for single-operator local demonstration.

Concurrent dashboard sessions, manual networking processes, and automated experimental execution may conflict because they share communication ports and configuration resources.

**Impact:** Multiple independent infrastructure sessions cannot safely operate using the default configuration.

**Proposed Improvement:** Introduce session isolation, configuration locking, dynamic endpoint allocation, and independent experiment execution environments.

---

### LIM-025 — Configuration Recovery Following Unexpected Termination

**Category:** Software Robustness

The automated system controller restores the original communication configuration during normal cleanup.

Unexpected operating system termination, forced process shutdown, or host power failure may interrupt this cleanup process.

**Impact:** The communication configuration may require manual restoration.

**Proposed Improvement:** Introduce transactional configuration management, startup recovery checks, and persistent configuration snapshots.

---

## 8. Experimental Limitations

### LIM-026 — Deterministic Failure Conditions

The final comparative experiment uses predefined communication path availability and power conditions.

Random packet loss was configured to zero.

**Impact:** The results primarily establish deterministic functional behavior rather than stochastic communication reliability.

**Proposed Improvement:** Evaluate random packet loss, burst loss, correlated failures, and time-varying communication conditions.

---

### LIM-027 — Limited Experimental Scenario Coverage

The final comparative dataset contains four principal scenarios:

```text
A — Normal Operation
B — Wi-Fi Failure
D — Dual-Path Failure
E — Residential Power Failure
```

Complete hub power loss and power restoration were evaluated separately through integration testing.

The following originally considered scenarios were not included in the final repeated-trial evaluation:

- Residential Wi-Fi available but upstream Internet unavailable.
- Complete communication path unavailability.
- Selective acknowledgment loss.
- Persistent message recovery following communication restoration.

**Impact:** The final dataset does not characterize every possible communication failure condition.

**Proposed Improvement:** Expand the experimental framework to include the remaining failure scenarios.

---

### LIM-028 — Limited Statistical Generalization

The final experiment consists of thirty transactions per scenario-architecture combination.

| Parameter | Value |
|---|---:|
| Scenarios | 4 |
| Architectures | 2 |
| Trials per Configuration | 30 |
| Total Transactions | 240 |

The repeated trials were executed within the same controlled software environment.

**Impact:** The observed results cannot establish population-level emergency communication reliability.

**Proposed Improvement:** Conduct larger experiments across independent devices, network environments, randomized conditions, and multiple execution periods.

---

### LIM-029 — Equal Experimental Scenario Weighting

Each selected scenario contributes equally to the overall delivery confirmation rate.

The observed comparison was:

```text
Single-Path Confirmation Rate = 25%

Multipath Confirmation Rate = 100%
```

These values depend on the selected scenario distribution.

**Impact:** The overall confirmation rates do not represent measured real-world failure probabilities.

**Proposed Improvement:** Develop scenario weighting based on empirical communication availability data.

A weighted confirmation rate could be calculated as:

```text
Rweighted = Σ wiRi
```

Subject to:

```text
Σ wi = 1
wi ≥ 0
```

Where wi represents the probability or assigned importance of scenario i.

---

### LIM-030 — No Physical Energy or Throughput Measurements

The current performance analysis evaluates emergency delivery confirmation, transaction latency, recovery time, and transmission attempts.

It does not directly measure:

- Physical energy consumption.
- Battery operational lifetime.
- Wireless channel utilization.
- Maximum network throughput.
- Large-scale communication capacity.

**Impact:** Energy efficiency and physical network performance cannot be established from the current dataset.

**Proposed Improvement:** Introduce hardware instrumentation and controlled network load experiments.

---

### LIM-031 — Limited Comparative Routing Architectures

The final research comparison evaluates:

```text
System A — Single-Path Communication

System B — Static-Priority Multipath Communication
```

Adaptive cost-based routing was considered during project design but was not implemented.

**Impact:** The current research does not establish whether static-priority routing is optimal.

**Proposed Improvement:** Introduce System C as an adaptive routing architecture and evaluate all three systems using identical experimental conditions.

---

## 9. Deployment and Operational Limitations

### LIM-032 — Limited Cross-Platform Verification

The primary development and verification environment is Microsoft Windows.

The implementation uses portable Python functionality where practical, but independent deployment on Linux, macOS, and embedded platforms has not been comprehensively verified.

**Proposed Improvement:** Introduce automated cross-platform testing and standardized deployment environments.

---

### LIM-033 — Clean-Environment Installation

The installed development environment passed dependency compatibility, package import, and source compilation checks.

Installation and execution on a completely independent computer have not been verified.

**Proposed Improvement:** Perform clean-environment installation tests and introduce continuous integration workflows.

---

### LIM-034 — No Production Emergency Service Integration

The emergency server represents a simulated emergency monitoring endpoint.

The current implementation is not connected to actual medical monitoring organizations, emergency dispatch services, or emergency responders.

**Impact:** Successful EMRP delivery confirmation does not establish that emergency assistance has been dispatched.

**Proposed Improvement:** Investigate authorized integration with appropriate emergency monitoring infrastructure following security, safety, regulatory, and operational review.

---

### LIM-035 — No Medical Device Certification

The EMRP system is an academic communication prototype.

It has not undergone medical device certification, emergency communication compliance testing, clinical validation, or production safety assessment.

The implementation must not be relied upon as an operational emergency assistance system.

---

## 10. Outstanding Release Acceptance Items

| Item | Status |
|---|---|
| Consolidated requirements installation | Final confirmation pending |
| Dashboard v1.1.0 functional execution | Demonstrated |
| Dashboard v1.1.0 full visual acceptance | Pending |
| Independent clean-environment deployment | Not tested |
| Final repository organization | Final verification pending |
| Final source and documentation consistency review | Pending |
| GitHub v1.0.0 release | Pending |

These items concern release preparation and should be distinguished from the completed core communication experiments.

---

## 11. Future Development Priorities

The following development priorities are proposed based on the identified technical limitations.

| Priority | Development Activity | Expected Benefit |
|---|---|---|
| Critical for deployment | Cryptographic authentication and secure communication | Trusted emergency transactions |
| Critical for deployment | Persistent emergency message queue | Recovery following temporary communication failure |
| High | Continuous heartbeat monitoring | Earlier communication failure detection |
| High | Adaptive acknowledgment timeout | Reduced failover latency |
| High | Adaptive cost-based routing | Improved communication path selection |
| High | Persistent duplicate detection | Incident consistency across server restarts |
| High | Physical communication integration | Improved experimental realism |
| Medium | Concurrent emergency processing | Improved scalability |
| Medium | Battery monitoring and discharge modeling | Improved backup power evaluation |
| Medium | Redundant communication hubs and servers | Reduced common-component failure risk |
| Medium | Random and correlated packet-loss experiments | Broader reliability characterization |
| Medium | Parallel multipath transmission | Potential latency reduction |
| Medium | Priority-based emergency scheduling | Improved resource management |
| Medium | Automated cross-platform testing | Improved deployment reproducibility |
| Long-Term | Authorized emergency monitoring integration | Operational feasibility evaluation |

---

## 12. Proposed Software Development Roadmap

The following roadmap represents potential future releases rather than committed implementation milestones.

### 12.1 Version 1.1.0 — Reliability Enhancements

Proposed features:

- Persistent emergency message queue.
- Configurable retry policies.
- Persistent duplicate incident detection.
- Continuous heartbeat monitoring.
- Communication availability tracking.
- Improved configuration recovery.

### 12.2 Version 1.2.0 — Adaptive Communication

Proposed features:

- Adaptive acknowledgment timeout estimation.
- Dynamic communication cost calculation.
- Adaptive communication path selection.
- Delay and packet-loss estimation.
- Comparative evaluation of three routing architectures.

### 12.3 Version 1.3.0 — Security Enhancements

Proposed features:

- Authenticated device identity.
- Cryptographic message authentication.
- Message confidentiality.
- Replay protection.
- Secure device enrollment.
- Security-focused protocol verification.

### 12.4 Version 1.4.0 — Scalability Enhancements

Proposed features:

- Concurrent emergency transaction processing.
- Priority-based scheduling.
- Multiple emergency devices.
- Session isolation.
- Distributed emergency server evaluation.
- Automated cross-platform deployment tests.

### 12.5 Version 2.0.0 — Hardware-Integrated Prototype

Proposed features:

- Physical emergency device.
- Embedded communication hub.
- Independent Wi-Fi communication interface.
- Cellular communication interface.
- Low-power wireless relay interface.
- Physical backup power system.
- Battery monitoring.
- Hardware-based performance evaluation.

Software release numbers are illustrative and do not imply that future releases have been developed.

---

## 13. Proposed Hardware Architecture

A future hardware-integrated implementation could contain the following components.

```text
                    Emergency Device
                           |
                           v
                 Embedded Communication Hub
                           |
        +------------------+------------------+
        |                  |                  |
        v                  v                  v
   Wi-Fi Module      Cellular Modem      Radio Transceiver
        |                  |                  |
        v                  v                  v
 Residential ISP      Cellular Network    Independent Relay
        |                  |                  |
        +------------------+------------------+
                           |
                           v
                    Emergency Server

                 Backup Power Subsystem
                           |
                           v
                 Embedded Communication Hub
```

Potential hardware platforms include:

| Component | Candidate Technology |
|---|---|
| Emergency Device | Microcontroller-based assistance device |
| Communication Hub | Embedded Linux or microcontroller platform |
| Wi-Fi Interface | IEEE 802.11-compatible module |
| Cellular Interface | LTE, LTE-M, NB-IoT, or 5G modem |
| Relay Interface | LoRa, IEEE 802.15.4, or another low-power wireless technology |
| Backup Power | Rechargeable battery with power-management circuitry |
| Battery Monitoring | Voltage, current, and state-of-charge measurement |
| Emergency Server | Distributed network-connected monitoring service |

Technology selection would depend on communication coverage, latency, power requirements, cost, network availability, and regulatory constraints.

---

## 14. Proposed Future Experimental Matrix

| Scenario | Current Evaluation | Future Evaluation |
|---|---|---|
| Normal Communication | Completed | Physical network comparison |
| Wi-Fi Failure | Completed | Dynamic failure detection |
| Upstream Internet Failure | Deferred | Independent upstream failure modeling |
| Dual-Path Failure | Completed | Physical communication failover |
| Residential Power Failure | Completed in simulation | Hardware power interruption |
| Complete Path Failure | Deferred from final experiment | Persistent queue and recovery |
| Selective ACK Loss | Deferred | Duplicate detection under failover |
| Complete Hub Power Loss | Integration tested | Physical backup exhaustion |
| Power Restoration | Integration tested | Automatic pending-message recovery |
| Random Packet Loss | Configurable | Statistical evaluation |
| Burst Packet Loss | Not evaluated | Correlated loss modeling |
| Network Congestion | Not evaluated | Variable traffic load |
| Multiple Emergency Devices | Not evaluated | Concurrent communication |
| Battery Discharge | Not evaluated | Physical energy measurement |
| Security Threats | Not evaluated | Controlled security verification |

---

## 15. Future Research Directions

### 15.1 Adaptive Routing Optimization

Investigate communication path selection as a constrained multi-objective optimization problem.

Potential objectives include minimizing:

- Expected emergency delivery latency.
- Communication energy consumption.
- Retransmission overhead.
- Communication cost.

Subject to minimum delivery confirmation requirements and available communication resources.

### 15.2 Machine Learning-Based Path Selection

Investigate whether historical communication observations can support predictive path selection.

Potential input features include:

- Recent round-trip time.
- Packet-loss history.
- Communication availability.
- Battery state of charge.
- Historical communication failures.
- Network congestion indicators.

Potential approaches include supervised learning, contextual bandits, and reinforcement learning.

Machine learning-based routing would require comparison against conventional adaptive routing methods to establish whether its additional complexity provides measurable benefits.

### 15.3 Energy-Aware Emergency Communication

Investigate communication path selection under limited backup battery resources.

The research objective would be to maintain emergency communication availability while minimizing energy consumption.

### 15.4 Fault-Tolerant Distributed Architecture

Investigate redundant communication hubs, replicated emergency servers, and distributed emergency incident management.

This extension would address common-component failure conditions not resolved through communication path diversity alone.

### 15.5 Physical Network Validation

Conduct experimental evaluations using actual Wi-Fi, cellular, and low-power wireless communication interfaces.

Compare physical network measurements against the current software-model predictions.

---

## 16. Potential Research Publication Extensions

The current implementation provides a foundation for further research in:

- Fault-tolerant emergency communication.
- Application-layer reliability over UDP.
- Adaptive multipath routing.
- Energy-aware communication systems.
- Resilient Internet of Things architectures.
- Accessible emergency assistance systems.
- Machine learning-assisted communication optimization.

A publication-oriented extension should include a comprehensive literature review, comparison with established communication reliability mechanisms, broader experimental validation, and clearly defined research novelty.

The current deterministic software experiments alone do not establish superiority over existing production communication protocols.

---

## 17. Conclusion

The EMRP Emergency Communication System demonstrates the functional feasibility of combining application-layer acknowledgment, sequential retransmission, communication path diversity, and simulated power-aware communication.

The final comparative experiments demonstrated improved delivery confirmation under the selected deterministic communication and residential power failure conditions.

Nevertheless, the implementation remains limited by simulated communication paths, static routing, fixed acknowledgment timeouts, nonpersistent emergency processing, limited concurrency, and the absence of production-grade security.

These limitations provide clear directions for future development.

The proposed roadmap extends the current academic software prototype toward adaptive communication optimization, persistent emergency recovery, secure protocol operation, scalable infrastructure, and physical hardware integration.

Further engineering development, experimental validation, and applicable safety assessments are necessary before the architecture can be considered for operational emergency assistance applications.

---

## Author

Mahekkumar Pavthawala

Graduate Student — Electrical and Computer Engineering

University of Detroit Mercy

Fall 2026

**End of Known Limitations and Future Development Roadmap**