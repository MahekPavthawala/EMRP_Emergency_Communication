# EMRP Emergency Communication System
## Project Development Changelog

Author: Mahekkumar Pavthawala
Course: ELEE 5680/5690 - Computer Networking

Project:
Design and Implementation of a Fault-Tolerant Multi-Path
Emergency Communication System for Elderly Assistance.

---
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