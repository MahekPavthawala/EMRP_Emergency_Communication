# EMRP Emergency Communication System

## Project Title

Design and Implementation of a Fault-Tolerant Multi-Path
Emergency Communication System for Elderly Assistance

## Project Information

- Author: Mahekkumar Pavthawala
- Institution: University of Detroit Mercy
- Course: ELEE 5680/5690 - Computer Networking
- Semester: Fall 2026
- Current Project Version: v0.4.0
- Development Status: Active Development

## Project Overview

This project investigates the design and implementation of a
fault-tolerant emergency communication system for elderly users.

The proposed system utilizes a custom application-layer protocol,
the Emergency Multi-Path Reliability Protocol (EMRP), operating
over UDP to improve emergency message delivery under communication
failures and simulated power-loss conditions.

## Project Objectives

- Develop a custom emergency communication protocol.
- Implement reliable emergency message delivery over UDP.
- Establish three alternative communication paths.
- Implement acknowledgment and retransmission mechanisms.
- Implement automatic communication-path failover.
- Monitor communication-path availability using heartbeat messages.
- Prevent duplicate emergency incident processing.
- Implement persistent emergency message storage.
- Develop adaptive routing based on network performance metrics.
- Evaluate system performance under simulated network failures.
- Analyze network communication using Wireshark.
- Investigate network emulation using GNS3.

## Proposed Communication Paths

1. Wi-Fi / Internet communication.
2. Cellular communication.
3. Low-power wireless relay communication.

## Technologies

- Python
- UDP/IP
- JSON
- Wireshark
- GNS3
- Git
- GitHub
- Visual Studio Code

## Current Development Status

## Development Status

| Milestone | Description | Status |
|---|---|---|
| v0.1.0 | Network and protocol foundation | Completed |
| v0.2.0 | Emergency monitoring server | Completed |
| v0.3.0 | Emergency device and communication hub | Next |
| v0.4.0 | Independent communication gateways | Planned |
| v0.5.0 | Static routing and automatic failover | Planned |
| v0.6.0 | Heartbeat monitoring and persistent queue | Planned |
| v0.7.0 | Adaptive weighted-cost routing | Planned |
| v0.8.0 | GNS3 integration and network routing | Planned |
| v0.9.0 | Experimental performance evaluation | Planned |
| v1.0.0 | Final validated system | Planned |

## Current Verification Results

- UDP port availability: 6/6 PASS.
- Server functional tests: 7/7 PASS.
- Server operational tests: 3/3 PASS.
- Normal communication packet verification: PASS.
- Preliminary server unavailability detection: PASS.
- Graceful Windows server shutdown: Verified.
- Duplicate emergency suppression: Verified.
- Server unavailability packet capture: Pending.

## Running the Monitoring Server

From the project root:

    python -m emergency_server.server

## Running Functional Tests

With the monitoring server running in a separate terminal:

    python -m tests.test_server

## Running Network Diagnostics

With all EMRP applications stopped:

    python -m tests.test_sockets

### Completed

- Initial project architecture.
- EMRP protocol design.
- Project directory structure.
- Centralized network configuration.
- EMRP message creation and validation functions.
- UDP socket diagnostic implementation.
- Successful verification of all six assigned UDP ports.
- Successful two-way UDP communication testing.
- Emergency device simulator
- Emergency communication hub
- End-to-end emergency communication
- Delivery status reporting
- Server unavailability handling
- Communication restoration
- End-to-end latency measurement
- Wireshark transaction verification
- Independent Wi-Fi, cellular and relay gateways
- Dynamic communication path configuration
- Configurable communication delays
- Configurable packet loss simulation
- Independent path failure simulation
- Emergency and heartbeat forwarding
- Gateway acknowledgment validation
- Gateway communication statistics
- Automated gateway verification
- Gateway packet-level verification

### Under Development

- Emergency monitoring server.
- Emergency communication hub.
- Emergency device simulator.
- Multipath communication gateways.
- Automatic failover mechanisms.
- Adaptive routing algorithms.
- Experimental performance evaluation.

## Version History

Detailed development history is available in CHANGELOG.md.

## Disclaimer

This project is an academic proof-of-concept developed for
educational and research purposes.

It is not a certified medical device, production emergency
communication system, or replacement for official emergency
services.