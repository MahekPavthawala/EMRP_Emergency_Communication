# Changelog

All significant changes to the Emergency Multi-Path Reliability Protocol (EMRP) Emergency Communication System are documented in this file.

The project follows a milestone-based versioning approach inspired by Semantic Versioning.

- **Major version:** Significant architectural changes or major project releases.
- **Minor version:** New functionality and development milestones.
- **Patch version:** Bug fixes, refinements, and compatibility improvements.

The software release version is independent of the EMRP communication protocol version.

---

## [1.0.0] — 2026-12-14 — Final Academic Release (Planned)

### Added

- Complete project documentation.
- Installation and deployment instructions.
- EMRP protocol specification.
- Experimental methodology and research results.
- Testing and validation documentation.
- Interactive demonstration instructions.
- Technical limitations and future research directions.
- Final repository organization.
- Reproducible experimental datasets and performance figures.
- AI-assisted development disclosure.

### Validation

- 240 emergency transactions evaluated.
- 360 transmission attempts recorded.
- 240/240 automated transaction validations passed.
- Final dataset integrity audit passed.
- Routing and power-management regression testing completed during development.
- Default communication configuration restoration verified.
- All six UDP communication ports successfully released after shutdown.

### Release Summary

The final release consolidates the complete networking architecture, experimental framework, performance analysis, and interactive demonstration platform into a reproducible academic research prototype.

---

## [0.9.2] — 2026-12-14 — Dashboard Visualization Improvements

### Added

- Dynamic communication sequence visualization.
- Color-coded transmission outcomes.
- Expanded emergency transaction performance indicators.
- Formatted transmission attempt history.
- Dedicated transaction metadata section.
- Collapsible advanced protocol diagnostics.
- Session-based emergency transaction history.
- Improved visualization of complete hub power failure.

### Changed

- Replaced raw transmission tables with presentation-oriented tables.
- Improved emergency delivery status presentation.
- Improved message identifier and timestamp presentation.
- Updated deprecated Streamlit interface parameters.
- Improved dashboard readability and demonstration usability.

### Validation

- Dashboard startup verified.
- Successful emergency delivery verified.
- Emergency device timeout behavior verified.
- Infrastructure shutdown and configuration restoration verified.

Full visual acceptance testing of all dashboard scenarios remains outstanding.

### Component Version

- Interactive Dashboard: v1.1.0

---

## [0.9.1] — 2026-12-14 — Interactive Demonstration Dashboard

### Added

- Streamlit-based interactive demonstration interface.
- Infrastructure startup and shutdown controls.
- Routing architecture selection.
- Emergency request generation.
- Communication path availability controls.
- Configurable communication delays.
- Configurable packet-loss probabilities.
- Residential mains and backup power controls.
- Protocol diagnostics and process log inspection.
- Automated experiment execution interface.
- Research performance visualization.
- Windows demonstration launcher.
- Dashboard dependency specification.

### Dashboard Modules

- Control Center
- Live Demonstration
- Protocol Analyzer
- Experiment Laboratory
- Performance Analytics

### Validation

- Dashboard communication with actual UDP networking components verified.
- Emergency request generation and delivery confirmation verified.
- Multipath relay failover demonstrated.
- Dashboard shutdown procedures established.

### Component Version

- Interactive Dashboard: v1.0.0

---

## [0.9.0] — 2026-12-14 — Performance Analysis

### Added

- Automated experimental dataset processing.
- Dataset integrity verification.
- Scenario-level performance aggregation.
- Detailed latency statistics.
- Delivery confirmation rate calculations.
- Successful delivery latency calculations.
- Transaction completion time calculations.
- Failover recovery time calculations.
- Retransmission overhead calculations.
- CSV-based statistical summaries.
- PNG and PDF research figure generation.

### Statistical Measurements

- Sample count
- Mean
- Median
- Standard deviation
- Minimum
- Maximum
- 95th percentile

### Research Figures

1. Delivery confirmation rate comparison.
2. Mean successful delivery latency.
3. Mean transaction completion time.
4. Mean failover recovery time.
5. Retransmission overhead comparison.

### Validation

- Final experimental dataset processed successfully.
- Dataset integrity audit completed.
- Statistical summaries generated.
- Five principal research figures generated.

### Component Version

- Performance Analysis: v1.0.0

---

## [0.8.0] — 2026-12-14 — Final Experimental Evaluation

### Added

- Final comparative experimental dataset.
- Four controlled communication scenarios.
- Two communication routing architectures.
- Thirty repeated trials per experimental configuration.
- Emergency transaction records.
- Transmission attempt records.
- Device-side transaction records.
- Automated validation records.
- Experimental configuration metadata.
- Execution summary.
- Archived experimental dataset.

### Experimental Scenarios

- Scenario A: Normal communication operation.
- Scenario B: Residential Wi-Fi communication failure.
- Scenario D: Simultaneous Wi-Fi and cellular failure.
- Scenario E: Residential power failure with backup-powered hub.

### Experimental Results

| Measurement | Result |
|---|---:|
| Experimental configurations | 8 |
| Trials per configuration | 30 |
| Emergency transactions | 240 |
| Transmission attempts | 360 |
| Confirmed deliveries | 150 |
| Unconfirmed deliveries | 90 |
| Retransmissions | 120 |
| ACK timeouts | 210 |
| Successful failover transactions | 90 |
| Automated validation passes | 240 |
| Automated validation failures | 0 |

### Comparative Results

| Measurement | Single-Path | Multipath |
|---|---:|---:|
| Emergency transactions | 120 | 120 |
| Confirmed deliveries | 30 | 120 |
| Unconfirmed deliveries | 90 | 0 |
| Delivery confirmation rate | 25% | 100% |
| Transmission attempts | 120 | 240 |
| Retransmissions | 0 | 120 |
| ACK timeouts | 90 | 120 |

The proposed architecture demonstrated a 75-percentage-point improvement in delivery confirmation across the selected, equally weighted experimental scenarios.

These measurements describe controlled software experiments and do not establish real-world emergency communication reliability.

---

## [0.7.0] — 2026-12-14 — Automated Experimental Framework

### Added

- Automated system controller.
- Networking process lifecycle management.
- Automated UDP port availability verification.
- Infrastructure readiness detection.
- Automated scenario configuration.
- Dynamic communication path configuration.
- Dynamic power configuration.
- Persistent device socket management during experimental sessions.
- Automated emergency transaction generation.
- Unique experimental session directories.
- Process-specific diagnostic logs.
- Automatic configuration restoration.
- Automated experiment runner.
- Configurable trial counts.
- Automated expected-outcome validation.
- Experimental metadata and execution summaries.

### Fixed

#### BUG-002 — Transaction Record Synchronization

The emergency device could receive a delivery status before the communication hub completed writing its corresponding experimental records.

The system controller was updated to wait for the matching emergency transaction record and associated transmission attempt records before completing the transaction.

This prevents premature experimental termination and incomplete dataset collection.

### Validation

- Controller regression: 8 emergency transactions and 12 transmission records verified.
- Automated smoke test: 8/8 transactions passed.
- Repeated-trial regression: 24/24 transactions passed.
- Configuration restoration verified.
- UDP port cleanup verified.

### Component Versions

- System Controller: v1.0.1
- Experiment Runner: v1.0.0

---

## [0.6.0] — 2026-12-13/14 — Power-Aware Communication

### Added

- Communication hub power-management module.
- Simulated residential mains availability.
- Simulated backup power availability.
- Dynamic hub power-source selection.
- Mains-dependent communication path modeling.
- Power-aware emergency forwarding.
- Power-aware acknowledgment processing.
- Power-aware delivery-status transmission.
- Complete hub power-loss detection.
- Power restoration handling.
- Power-related transaction logging.
- Power-management unit tests.

### Changed

- Extended communication path configuration with power dependencies.
- Extended communication hub with power-state monitoring.
- Extended experimental records with initial and final power sources.
- Extended transaction records with power-related termination reasons.

### Power States

| State | Description |
|---|---|
| MAINS | Residential mains power available |
| BACKUP | Mains unavailable; backup supply available |
| NONE | Both mains and backup supplies unavailable |

### Validation

- Power-management unit tests: 15/15 passed.
- Combined routing and power-management unit tests: 27/27 passed.
- Normal power operation verified.
- Backup-powered multipath communication verified.
- Single-path residential power failure verified.
- Complete hub power failure verified.
- Communication following power restoration verified.
- Power-related Wireshark captures collected.

### Component Versions

- Communication Hub: v1.2.0
- Power Manager: v1.0.0
- Power Management Tests: v1.0.0

---

## [0.5.1] — 2026-12-13 — Multipath Verification Refinements

### Changed

- Consolidated multipath verification evidence.
- Organized preliminary experimental results.
- Refined communication failover documentation.

### Validation

- Normal communication operation verified.
- Wi-Fi failure and cellular failover verified.
- Simultaneous Wi-Fi and cellular failure verified.
- Single-path baseline behavior verified.
- Message identifier preservation during failover verified.

---

## [0.5.0] — 2026-12-13 — Multipath Routing and Failover

### Added

- Routing engine.
- Single-path routing architecture.
- Static-priority multipath routing architecture.
- Automatic acknowledgment-based path failover.
- Sequential communication path selection.
- Emergency retransmission handling.
- Transmission attempt numbering.
- Routing mode selection through command-line arguments.
- Emergency transaction CSV logging.
- Transmission attempt CSV logging.
- Delivery latency measurements.
- Transaction completion time measurements.
- Failover recovery time measurements.
- Retransmission and acknowledgment timeout counters.
- Routing unit tests.

### Routing Policies

- SINGLE_PATH
- STATIC_PRIORITY

### Default Multipath Sequence

Wi-Fi → Cellular → Relay

### Validation

- Routing unit tests: 12/12 passed.
- Normal communication verified.
- Single-path failure verified.
- Cellular failover verified.
- Relay failover verified.
- Emergency message identity preserved across retransmissions.
- Wireshark failover captures collected.

### Component Versions

- Routing Engine: v1.0.0
- Routing Tests: v1.0.0

---

## [0.4.0] — 2026-12-12 — Communication Gateway Architecture

### Added

- Independent communication gateway processes.
- Residential Wi-Fi gateway.
- Cellular communication gateway.
- Wireless relay gateway.
- JSON-based communication path configuration.
- Configurable communication availability.
- Configurable transmission delay.
- Configurable packet-loss probability.
- Bidirectional emergency and acknowledgment forwarding.
- Heartbeat message forwarding.
- Gateway message-source validation.
- Gateway diagnostic statistics.
- Gateway verification tests.

### Default Communication Delays

| Communication Path | One-Way Delay |
|---|---:|
| Wi-Fi | 10 ms |
| Cellular | 30 ms |
| Relay | 60 ms |

### Validation

- Independent gateway communication verified.
- Emergency message forwarding verified.
- Acknowledgment forwarding verified.
- Heartbeat forwarding verified.
- Disabled-path packet dropping verified.
- Configured communication delays verified.
- Gateway verification packet captures collected.

### Component Versions

- Communication Gateway: v1.0.0
- Communication Path Configuration: v1.0.0
- Gateway Tests: v1.0.0

---

## [0.3.0] — 2026-12-12 — End-to-End Emergency Communication

### Added

- Emergency device module.
- Communication hub module.
- Emergency request generation.
- Device-to-hub communication.
- Hub-to-server communication.
- Server acknowledgment processing.
- Device delivery-status notification.
- Emergency transaction timing.
- End-to-end communication diagnostics.
- Device-side delivery confirmation timeout.

### Validation

- Successful end-to-end emergency communication verified.
- Emergency server unavailability behavior verified.
- Communication following server restoration verified.
- Emergency message identifier consistency verified.
- End-to-end Wireshark captures collected.

### Component Version

- Emergency Device: v1.0.0

---

## [0.2.0] — December 2026 — EMRP Protocol and Emergency Server

### Added

- EMRP application-layer protocol implementation.
- UTF-8 JSON message encoding.
- Message decoding and validation.
- Protocol version verification.
- UUID-based emergency message identification.
- UTC timestamp generation.
- Emergency server module.
- Emergency incident registration.
- Application-layer acknowledgment generation.
- Duplicate emergency incident detection.
- Heartbeat request and acknowledgment support.
- Server diagnostic statistics.
- Protocol and server verification tests.

### Supported Message Types

- EMERGENCY
- ACK
- HEARTBEAT
- HEARTBEAT_ACK
- STATUS

### Fixed

#### BUG-001 — Windows UDP Socket Shutdown

Blocking UDP socket reception prevented reliable keyboard-interrupt handling during application termination.

Socket polling timeouts were introduced to improve shutdown responsiveness and resource cleanup.

### Validation

- Valid emergency request processing verified.
- Duplicate emergency request handling verified.
- Heartbeat acknowledgment verified.
- Invalid protocol version rejection verified.
- Missing mandatory field rejection verified.
- Malformed JSON rejection verified.
- Unsupported message type rejection verified.
- Windows UDP socket shutdown verified.
- Server validation packet captures collected.

### Component Versions

- EMRP Protocol Implementation: v1.2.0
- Emergency Server: v1.0.1

---

## [0.1.0] — 2026-12-05 — Network Communication Foundation

### Added

- Initial project repository.
- Modular Python project structure.
- Shared communication configuration.
- UDP socket communication foundation.
- Communication endpoint definitions.
- Localhost networking environment.
- Socket verification tests.
- Initial project documentation.
- Git ignore configuration.
- Development and stable branch organization.

### Communication Endpoints

| Component | UDP Port |
|---|---:|
| Emergency Server | 25001 |
| Communication Hub | 25002 |
| Wi-Fi Gateway | 25011 |
| Cellular Gateway | 25012 |
| Relay Gateway | 25013 |
| Emergency Device | 25020 |

### Validation

- UDP socket binding verified.
- Communication endpoint availability verified.
- Bidirectional UDP communication verified.
- Initial networking foundation established.

---

## Final Component Version Summary

| Component | Version |
|---|---|
| Project Release | v1.0.0 — Planned |
| EMRP Wire Protocol | v1 |
| Protocol Package | v1.0.0 |
| Shared Configuration | v1.3.0 |
| EMRP Implementation | v1.2.0 |
| Emergency Device | v1.0.0 |
| Emergency Server | v1.0.1 |
| Communication Hub | v1.2.0 |
| Routing Engine | v1.0.0 |
| Power Manager | v1.0.0 |
| Communication Gateway | v1.0.0 |
| Communication Path Configuration | v1.0.0 |
| System Controller | v1.0.1 |
| Experiment Runner | v1.0.0 |
| Performance Analysis | v1.0.0 |
| Interactive Dashboard | v1.1.0 |

---

## Known Limitations

- Communication is implemented through localhost UDP endpoints.
- Physical wireless communication hardware is not integrated.
- Communication delay, packet loss, and power availability are simulated.
- Adaptive cost-based routing is not implemented.
- Persistent emergency message queuing is not implemented.
- Continuous heartbeat-based path selection is not implemented.
- Emergency incident duplicate detection is maintained in memory.
- Emergency transactions are processed sequentially.
- Production-grade security mechanisms are not implemented.
- Physical energy consumption is not measured.
- The prototype is not connected to actual emergency dispatch services.

---

## Version History Notes

Development milestones and Git release tags are maintained separately.

The milestones documented between v0.7.0 and v0.9.2 represent completed development activities and do not necessarily correspond to individually published Git tags.

The final v1.0.0 Git tag will be created after repository verification, documentation completion, and final release acceptance.

---

## Author

Mahekkumar Pavthawala

Electrical and Computer Engineering

University of Detroit Mercy

Fall 2026