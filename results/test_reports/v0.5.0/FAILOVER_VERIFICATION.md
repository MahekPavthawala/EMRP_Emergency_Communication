# EMRP Routing and Failover Verification

**Project Release:** v0.5.0  
**Hub Software Version:** v1.1.0  
**Protocol Version:** 1  
**Author:** Mahekkumar Pavthawala  
**Verification Date:** December 13, 2026  
**Verification Status:** PASS

## 1. Objective

Verify the integration of single-path and static-priority multi-path routing within the Emergency Multi-Path Reliability Protocol (EMRP) communication system.

## 2. Experimental Configuration

The system consists of an emergency device, communication hub, three simulated communication gateways, and an emergency monitoring server. Communication is implemented using UDP sockets and EMRP application-layer messages.

The routing priority is Wi-Fi, cellular, and relay. The acknowledgment timeout is two seconds, with one transmission attempt permitted per communication path.

## 3. Routing Unit Tests

The routing engine successfully passed all 12 automated unit tests, including candidate path selection, gateway address resolution, transmission preparation, message preservation, invalid input rejection, and routing mode switching.

## 4. Integration Results

| Scenario | Routing Mode | Trials | Delivered | Unconfirmed | Mean Delivery Latency |
|---|---|---:|---:|---:|---:|
| A | SINGLE_PATH | 1 | 1 | 0 | 22.500 ms |
| A | STATIC_PRIORITY | 2 | 2 | 0 | 22.451 ms |
| B | SINGLE_PATH | 1 | 0 | 1 | N/A |
| B | STATIC_PRIORITY | 1 | 1 | 0 | 2065.453 ms |
| D | SINGLE_PATH | 1 | 0 | 1 | N/A |
| D | STATIC_PRIORITY | 1 | 1 | 0 | 4141.237 ms |

Scenario A represents normal communication availability. Scenario B represents primary Wi-Fi path failure. Scenario D represents simultaneous Wi-Fi and cellular path failure.

All seven emergency transactions produced their expected outcomes.

## 5. Protocol Verification

The system preserved the original emergency message identifier, timestamp, device identifier, priority, and payload during retransmission. The communication path identifier and transmission attempt number were updated appropriately.

The monitoring server returned matching acknowledgments through the successful communication gateway. The hub communicated the final delivery status to the emergency device.

## 6. Packet-Level Verification

Wireshark captures verified the normal Wi-Fi communication sequence, automatic Wi-Fi-to-cellular failover, and automatic Wi-Fi-to-cellular-to-relay failover.

The packet-level observations were consistent with application logs and CSV performance measurements.

## 7. Conclusion

The static-priority multi-path EMRP system successfully maintained confirmed emergency delivery under the tested single-path and dual-path failure conditions. The conventional single-path system could not confirm delivery under the same failure conditions.

The preliminary experiments demonstrate functional correctness of the implemented routing and failover mechanisms.

## 8. Limitations

The communication paths are simulated using separate UDP gateway processes on a local computer. Physical network independence has not been experimentally established.

The preliminary sample size is insufficient for statistically representative reliability estimates.

Residential power-state integration, periodic heartbeat monitoring, persistent message queuing, and larger automated experimental batches remain pending.