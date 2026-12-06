# EMRP Emergency Communication System

## Project Title

Design and Implementation of a Fault-Tolerant Multi-Path
Emergency Communication System for Elderly Assistance

## Project Information

- Author: Mahekkumar Pavthawala
- Institution: University of Detroit Mercy
- Course: ELEE 5680/5690 - Computer Networking
- Semester: Fall 2026
- Current Project Version: v0.1.0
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

### Completed

- Initial project architecture.
- EMRP protocol design.
- Project directory structure.
- Centralized network configuration.
- EMRP message creation and validation functions.
- UDP socket diagnostic implementation.
- Successful verification of all six assigned UDP ports.
- Successful two-way UDP communication testing.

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