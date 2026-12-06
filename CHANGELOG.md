# EMRP Emergency Communication System
## Project Development Changelog

Author: Mahekkumar Pavthawala
Course: ELEE 5680/5690 - Computer Networking

Project:
Design and Implementation of a Fault-Tolerant Multi-Path
Emergency Communication System for Elderly Assistance.

---

## [v0.1.0] - 2026-12-05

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