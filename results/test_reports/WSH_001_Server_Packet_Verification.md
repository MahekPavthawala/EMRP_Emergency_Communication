# WSH-001: EMRP Monitoring Server Packet Verification

## Test Information

- Local test date: 2026-12-05
- UTC test date: 2026-12-06
- Target project release: v0.2.0
- Capture file: 01_EMRP_Server_Validation.pcapng
- Capture interface: Npcap Loopback
- Transport protocol: UDP
- Application protocol: EMRP
- Server port: 25001
- Testing client port: 25002

## Capture Statistics

- Total captured frames: 1077
- Relevant EMRP packets: 10
- Expected EMRP packets: 10
- Client requests: 7
- Server responses: 3
- Valid requests: 3
- Invalid requests: 4

## Packet Verification

| Frame | Message | Result |
|---|---|---|
| 489 | EMERGENCY | PASS |
| 490 | ACK | PASS |
| 491 | Duplicate EMERGENCY | PASS |
| 492 | ACK | PASS |
| 493 | HEARTBEAT | PASS |
| 494 | HEARTBEAT_ACK | PASS |
| 495 | Invalid protocol version | PASS |
| 520 | Missing DEVICE_ID | PASS |
| 557 | Malformed JSON | PASS |
| 574 | Unknown message type | PASS |

## Packet-Level Performance

| Transaction | RTT (ms) |
|---|---:|
| Initial emergency | 1.0334 |
| Duplicate emergency | 0.3739 |
| Heartbeat | 0.3557 |
| Average | 0.5877 |

## Protocol Overhead

- Total EMRP application payload: 2082 bytes
- Total IPv4 and UDP overhead: 280 bytes
- Total IPv4 traffic: 2362 bytes
- Total captured frame size: 2402 bytes
- IPv4/UDP overhead percentage: 11.85%
- Application payload fraction: 88.15%

## Verified Observations

- All ten expected EMRP packets were captured.
- Emergency messages received valid acknowledgments.
- Original and duplicate emergency identifiers matched.
- The retransmission attempt number was incremented.
- Heartbeat identifiers and path identifiers matched.
- All four invalid messages received no observed response.
- Invalid-message transmission intervals were consistent
  with the configured two-second acknowledgment timeout.

## Limitations

- Testing was restricted to IPv4 loopback communication.
- Independent physical communication paths were not tested.
- Latency measurements represent preliminary local results.
- Packet captures alone cannot verify internal incident storage.
- Communication is currently unencrypted.

## Overall Result

WSH-001: PASS

The captured packet sequence and application payloads
matched the expected EMRP communication behavior.