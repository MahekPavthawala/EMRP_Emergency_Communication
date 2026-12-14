# EMRP Emergency Communication System
## Project Development Changelog

Author: Mahekkumar Pavthawala
Course: ELEE 5680/5690 - Computer Networking

Project:
Design and Implementation of a Fault-Tolerant Multi-Path
Emergency Communication System for Elderly Assistance.

---
## [v0.1.0] - 2026-11-27

### Development Milestone
Initial network configuration and protocol foundation.

### Added
- Modular Python project directory structure.
- Centralized network configuration.
- UDP port assignments for six system components.
- EMRP protocol package.
- Emergency message creation.
- Emergency acknowledgment creation.
- Heartbeat and heartbeat acknowledgment creation.
- Status message creation.
- JSON message encoding and decoding.
- EMRP message validation.
- Communication path identifiers.
- Routing mode configuration.
- UDP socket diagnostic program.

### Verified
- Availability of all six assigned UDP ports.
- Successful UDP message transmission.
- Successful UDP message reception.
- Successful UDP acknowledgment reception.
- Successful diagnostic socket cleanup.

### Resolved
- Socket-binding permission error was not reproduced
  using the revised UDP port assignments.

### Pending
- Emergency monitoring server.
- Emergency communication hub.
- Emergency device simulator.
- Protocol integration testing.
- Duplicate emergency detection.
- Automatic retransmission.
- Multipath communication gateways.
- Periodic heartbeat monitoring.
- Static priority-based failover.
- Adaptive weighted path selection.
- Persistent emergency message queue.
- Power-loss simulation.
- GNS3 network integration.
- Wireshark packet captures.
- Experimental performance evaluation.

### Known Limitations
- Communication is currently restricted to localhost.
- Protocol functions have not yet been integration tested.
- Physical wireless communication is not implemented.

### Milestone Status
Network diagnostics completed.
Protocol foundation implemented.
System integration pending.

## [v0.2.0] - 2026-12-05

### Milestone
Emergency Monitoring Server Implementation and Verification

### Added
- Emergency monitoring server implementation.
- UDP-based EMRP message reception and processing.
- Emergency incident registration.
- In-memory emergency incident storage.
- Duplicate emergency detection and suppression.
- Emergency acknowledgment generation.
- Heartbeat reception and acknowledgment.
- Protocol version and message structure validation.
- Invalid and malformed message rejection.
- Timestamped server event logging.
- Server communication statistics.
- Automated server functional testing module.
- Application-level round-trip latency measurements.
- Wireshark packet-level communication verification.
- Functional and regression testing documentation.

### Changed
- Updated config.py from v1.2.0 to v1.3.0.
- Introduced configurable socket polling timeout.
- Updated server.py from v1.0.0 to v1.0.1.
- Improved Windows socket shutdown handling.

### Fixed
- BUG-001: Monitoring server failed to respond to Ctrl+C
  during blocking UDP reception.
- Introduced a 0.5-second socket polling timeout.
- Verified graceful shutdown during idle operation.
- Verified graceful shutdown after communication.
- Verified socket availability after server termination.

### Verified
- SRV-001: Valid emergency message - PASS.
- SRV-002: Duplicate emergency transmission - PASS.
- SRV-003: Heartbeat communication - PASS.
- SRV-004: Invalid protocol version rejection - PASS.
- SRV-005: Missing required field rejection - PASS.
- SRV-006: Malformed JSON rejection - PASS.
- SRV-007: Unknown message type rejection - PASS.
- SRV-008A: Idle server shutdown - PASS.
- SRV-008B: Shutdown after communication - PASS.
- SRV-008C: Socket availability after shutdown - PASS.
- SRV-009: Server unavailability detection - Preliminary PASS.
- WSH-001: Normal communication packet verification - PASS.
- All six assigned UDP ports verified.
- Two-way UDP communication verified.

### Experimental Results
- Functional tests: 7/7 PASS.
- Operational tests: 3/3 PASS.
- Completed formal tests: 11/11 PASS.
- Unique emergency incidents: 1.
- Duplicate emergency messages: 1.
- Emergency acknowledgments: 2.
- Heartbeat acknowledgments: 1.
- Invalid messages rejected: 4.
- Transmission errors during normal testing: 0.
- Average application-level regression RTT: 0.5723 ms.

### Known Limitations
- Communication currently restricted to IPv4 loopback.
- Emergency incident storage is volatile.
- Independent communication gateways are not implemented.
- Automatic retransmission and failover are not implemented.
- Persistent emergency queue is not implemented.
- Adaptive routing is not implemented.
- Authentication and encryption are not implemented.
- WSH-002 server unavailability packet capture remains pending.

### Next Milestone
v0.3.0 - Emergency Device and Communication Hub Implementation.

## [v0.3.0] - 2026-12-12

### Milestone
Emergency Device and Communication Hub Implementation

### Added
- Emergency device simulator.
- Emergency communication hub.
- Manual emergency request generation.
- Direct single-path communication baseline.
- Device-to-hub emergency transmission.
- Hub-to-server emergency forwarding.
- Server acknowledgment correlation.
- Hub-to-device delivery status reporting.
- End-to-end latency measurement.
- Hub acknowledgment latency measurement.
- Hub communication statistics.
- Server unavailability handling.
- Windows UDP connection reset handling.
- Graceful device and hub shutdown.
- Structured emergency transmission results for future experiments.

### Verified
- E2E-001 through E2E-010 passed.
- WSH-003 packet-level verification passed.
- Successful emergency delivery.
- Correct reporting of unconfirmed delivery.
- Communication restoration following server restart.
- Message identifier preservation across all communication stages.

### Preliminary Experimental Results
- Emergency requests generated: 3
- Confirmed emergency deliveries: 2
- Unconfirmed emergency deliveries: 1
- Correct delivery status responses: 3
- Average successful end-to-end latency: 1.356 ms
- Average successful hub ACK latency: 0.746 ms
- Delivery rate with server available: 100%
- Delivery status reporting rate: 100%

### Wireshark Verification
- Capture: 03_EMRP_End_to_End_Communication.pcapng
- Relevant frames: 37-40
- Verified EMERGENCY, EMERGENCY, ACK, STATUS sequence.
- Packet-level transaction latency: 1.1281 ms

### Known Limitations
- Direct hub-to-server communication remains a temporary baseline.
- All components operate over the local loopback interface.
- Independent communication gateways are not yet integrated.
- Automatic failover is not yet implemented.
- Persistent emergency message storage is not implemented.
- Emergency requests are processed sequentially.
- Authentication and encryption are not implemented.

### Next Milestone
v0.4.0 - Wi-Fi, Cellular and Relay Communication Gateways

## [v0.4.0] - 2026-12-12

### Milestone
Independent Multi-Path Communication Gateways

### Added
- Reusable communication gateway implementation.
- Independent Wi-Fi communication gateway.
- Independent cellular communication gateway.
- Independent relay communication gateway.
- JSON-based communication path configuration.
- Dynamic configuration reloading.
- Configurable communication delay.
- Configurable probabilistic packet loss.
- Configurable path availability.
- Residential mains power dependency modeling.
- Emergency and acknowledgment forwarding.
- Heartbeat and heartbeat acknowledgment forwarding.
- Independent gateway communication statistics.
- Automated gateway verification module.

### Verified
- GW-001 through GW-006 functional tests passed.
- GW-007 through GW-013 verification checks passed.
- WSH-004 packet-level verification passed.
- Independent operation of all three communication paths.
- Configurable path failure and ACK timeout behavior.
- Continued cellular and relay operation during Wi-Fi failure.
- Graceful shutdown of all gateway processes.

### Preliminary Experimental Results
- Total transaction attempts: 18
- Successful transactions: 16
- Intentionally unsuccessful transactions: 2
- Unexpected failures: 0
- Expected outcome verification rate: 100%
- Average Wi-Fi emergency RTT: 22.412 ms
- Average cellular emergency RTT: 62.460 ms
- Average relay emergency RTT: 121.895 ms
- Unique emergency incidents accepted: 8
- Heartbeats acknowledged: 8

### Wireshark Verification
- Capture: 04_EMRP_Gateway_Verification.pcapng
- Total captured frames: 454
- Relevant EMRP datagrams: 24
- Completed transactions: 6
- Verified all three gateway communication sequences.
- Average application-to-packet RTT difference: 0.1027 ms.

### Known Limitations
- Communication paths are simulated using IPv4 loopback.
- Physical wireless communication is not implemented.
- Communication delay and packet loss are modeled.
- Random packet loss testing remains pending.
- Residential power failure testing remains pending.
- Gateway processes handle datagrams sequentially.
- Automatic hub-based path selection is not implemented.
- Authentication and encryption are not implemented.

### Next Milestone
v0.5.0 - Automatic Path Selection and Failover

## [0.5.0] - 2026-12-13

### Added

- Dedicated routing engine for EMRP communication path selection.
- Single-path routing mode for baseline comparison.
- Static-priority multi-path routing mode.
- Automatic Wi-Fi, cellular, and relay path selection.
- Automatic failover following acknowledgment timeout.
- Sequential transmission attempt numbering.
- Emergency-level experimental CSV logging.
- Transmission-level experimental CSV logging.
- Failover recovery latency measurements.
- Scenario identification through command-line arguments.
- Twelve automated routing engine unit tests.
- Preliminary comparative experimental results.

### Changed

- Upgraded emergency hub to software version 1.1.0.
- Replaced direct hub-to-server communication with gateway-based
  communication.
- Extended hub acknowledgment processing to validate the selected
  gateway and emergency message identifier.
- Extended hub statistics to record routing and failover performance.

### Verified

- Routing unit tests: 12/12 passed.
- Preliminary emergency transactions: 7/7 expected outcomes.
- Total transmission attempts: 10.
- Scenario A: Normal operation.
- Scenario B: Primary Wi-Fi path failure.
- Scenario D: Wi-Fi and cellular path failure.
- Single-path and multi-path comparative operation.
- Emergency message identity preservation during retransmission.
- Wireshark verification of normal operation and multi-path failover.
- Emergency and transmission-level CSV result generation.

### Known Limitations

- Communication paths are software-simulated.
- Residential backup-power enforcement remains pending.
- Periodic heartbeat monitoring remains pending.
- Adaptive-cost routing is not implemented.
- Persistent emergency message queuing is not implemented.
- Preliminary results require additional experimental trials.

## [v0.6.0] - 2026-12-13

### Added
- Power management module for residential mains and hub backup power.
- Dynamic detection of MAINS, BACKUP, and NONE power states.
- Power-aware emergency transmission control.
- Automatic communication restoration following simulated power recovery.
- Power-aware emergency and transmission-level CSV logging.
- Fifteen automated power management unit tests.

### Changed
- Updated emergency hub to software version v1.2.0.
- Integrated power-state validation into emergency processing.
- Suppressed emergency forwarding and status transmission
  during complete simulated hub power loss.
- Distinguished hub power loss from communication ACK timeouts.

### Verified
- Normal emergency communication under residential mains power.
- Automatic cellular failover during residential power failure.
- Single-path communication failure under identical power conditions.
- Complete hub power-loss handling.
- Successful communication following power restoration.
- All 27 routing and power management unit tests.
- All five power integration experiments.

### Known Limitations
- Power conditions are simulated through configuration parameters.
- Physical battery capacity and energy consumption are not modeled.
- Persistent emergency message queuing is not implemented.
- Communication gateways operate as localhost UDP processes.