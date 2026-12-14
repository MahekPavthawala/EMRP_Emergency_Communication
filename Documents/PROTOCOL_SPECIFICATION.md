# Emergency Multi-Path Reliability Protocol (EMRP)

## Technical Protocol Specification

| Property | Description |
|---|---|
| Protocol Name | Emergency Multi-Path Reliability Protocol |
| Abbreviation | EMRP |
| Protocol Version | 1 |
| Project Release | v1.0.0 |
| Specification Version | v1.0.0 |
| Protocol Layer | Application Layer |
| Underlying Transport | UDP |
| Message Encoding | UTF-8 JSON |
| Author | Mahekkumar Pavthawala |
| Institution | University of Detroit Mercy |
| Course | ELEE 5680 — Computer Networking |
| Date | December 14, 2026 |
| Status | Experimental Academic Protocol |

---

## 1. Introduction

The Emergency Multi-Path Reliability Protocol (EMRP) is an experimental application-layer communication protocol designed to support fault-tolerant emergency communication through multiple alternative communication paths.

The protocol addresses communication failures that may affect conventional residential emergency assistance systems, including residential router failures, communication path unavailability, and residential power interruptions.

EMRP operates over the User Datagram Protocol (UDP) and introduces application-layer mechanisms for:

- Emergency message identification.
- Message validation.
- Delivery acknowledgment.
- Timeout-based retransmission.
- Communication path failover.
- Duplicate incident detection.
- Delivery-status notification.
- Communication availability verification.
- Power-aware communication management.

The protocol is implemented as part of a modular software proof of concept.

---

## 2. Protocol Design Objectives

The principal design objectives of EMRP are:

1. Provide a lightweight emergency communication mechanism.
2. Operate independently of a single communication path.
3. Provide application-level delivery confirmation over UDP.
4. Preserve emergency message identity during retransmissions.
5. Prevent duplicate emergency incident registration.
6. Support automatic communication path failover.
7. Support simulated residential and backup power conditions.
8. Provide measurable communication performance.
9. Maintain a modular and extensible protocol architecture.

EMRP does not attempt to reproduce every reliability, congestion-control, or flow-control mechanism provided by TCP.

Instead, it implements a specialized reliability mechanism appropriate for the controlled emergency communication scenarios investigated in this project.

---

## 3. Protocol Architecture

### 3.1 Network Protocol Stack

```text
+----------------------------------------+
| Emergency Assistance Application       |
+----------------------------------------+
| EMRP Application-Layer Protocol        |
+----------------------------------------+
| User Datagram Protocol (UDP)           |
+----------------------------------------+
| Internet Protocol (IPv4)               |
+----------------------------------------+
| Underlying Network Interface           |
+----------------------------------------+
```

EMRP is implemented above UDP.

UDP provides connectionless datagram transmission, while EMRP provides emergency-specific acknowledgment, retransmission, duplicate detection, and path selection.

### 3.2 Communication Architecture

```text
                     Emergency Device
                             |
                             v
                     Communication Hub
                             |
          +------------------+------------------+
          |                  |                  |
          v                  v                  v
     Wi-Fi Gateway     Cellular Gateway    Relay Gateway
          |                  |                  |
          +------------------+------------------+
                             |
                             v
                      Emergency Server
```

The communication hub is responsible for selecting communication paths and coordinating emergency message delivery.

The emergency server is responsible for validating emergency requests, registering unique emergency incidents, and generating acknowledgments.

### 3.3 Communication Endpoints

| Component | Address | UDP Port |
|---|---|---:|
| Emergency Server | 127.0.0.1 | 25001 |
| Communication Hub | 127.0.0.1 | 25002 |
| Wi-Fi Gateway | 127.0.0.1 | 25011 |
| Cellular Gateway | 127.0.0.1 | 25012 |
| Relay Gateway | 127.0.0.1 | 25013 |
| Emergency Device | 127.0.0.1 | 25020 |

These endpoint assignments are specific to the current software implementation and are not globally registered EMRP port assignments.

---

## 4. Terminology

| Term | Definition |
|---|---|
| Emergency Request | An application-generated request for emergency assistance |
| Emergency Incident | A unique emergency request accepted by the server |
| Message ID | Unique identifier associated with an EMRP message |
| Transmission Attempt | An emergency message transmission initiated by the hub |
| Acknowledgment | Server-generated confirmation of emergency message acceptance |
| Retransmission | An additional transmission attempt associated with the original emergency request |
| Failover | Transition from one communication path to another |
| Delivery Confirmation | Successful reception of a valid server acknowledgment |
| Delivery Status | Transaction outcome communicated to the emergency device |
| Heartbeat | Message used to request communication availability information |
| Communication Path | Logical route between the communication hub and emergency server |
| Duplicate Incident | A previously accepted emergency request received again with the same message identifier |

---

## 5. Protocol Configuration

### 5.1 Default Parameters

| Parameter | Symbol | Default Value |
|---|---|---|
| Protocol Version | V | 1 |
| Maximum Encoded Message Size | Bmax | 4096 bytes |
| Acknowledgment Timeout | Tack | 2 seconds |
| Maximum Attempts per Path | Npath | 1 |
| Maximum Multipath Attempts | Nmax | 3 |
| Device Status Timeout | Tdevice | 8 seconds |
| Socket Polling Timeout | Tpoll | 0.5 seconds |
| Configured Heartbeat Interval | Thb | 5 seconds |
| Configured Queue Retry Interval | Tqueue | 5 seconds |

The heartbeat interval and queue retry interval are reserved configuration parameters.

Continuous periodic heartbeat monitoring and persistent message queue processing are not implemented in the current release.

### 5.2 Communication Path Identifiers

| Identifier | Communication Path |
|---|---|
| WIFI | Residential Wi-Fi communication |
| CELLULAR | Cellular communication |
| RELAY | Low-power wireless relay communication |

### 5.3 Emergency Priority Identifiers

| Identifier | Meaning |
|---|---|
| HIGH | High-priority emergency request |
| MEDIUM | Medium-priority request |
| LOW | Low-priority request |

The current emergency device generates HIGH-priority emergency requests by default.

Priority values are represented in the protocol message structure but are not used to implement a priority-based scheduling queue in the current release.

---

## 6. Message Encoding

EMRP messages are represented as JSON objects encoded using UTF-8.

Each encoded EMRP message is transmitted as a UDP datagram.

The general encoding operation is:

```text
EMRP Message Object
        |
        v
JSON Serialization
        |
        v
UTF-8 Encoding
        |
        v
UDP Datagram
```

The receiving component performs the reverse operation:

```text
UDP Datagram
        |
        v
UTF-8 Decoding
        |
        v
JSON Deserialization
        |
        v
EMRP Message Validation
        |
        v
Message Processing
```

The implementation limits encoded EMRP messages to 4096 bytes.

EMRP does not define a fixed-length binary header. Message size varies according to the encoded JSON fields and their values.

No application-layer message fragmentation or reassembly mechanism is implemented.

---

## 7. Message Types

EMRP Version 1 defines five message types.

| Message Type | Direction | Purpose |
|---|---|---|
| EMERGENCY | Device → Hub → Gateway → Server | Emergency assistance request |
| ACK | Server → Gateway → Hub | Emergency acceptance confirmation |
| HEARTBEAT | Hub or test endpoint → Gateway → Server | Communication availability request |
| HEARTBEAT_ACK | Server → Gateway → Requesting endpoint | Heartbeat acknowledgment |
| STATUS | Hub → Device | Emergency transaction outcome |

All message types are identified using the MESSAGE_TYPE field.

---

## 8. Common Message Fields

The following fields are common to all supported EMRP message types.

| Field | Data Type | Description |
|---|---|---|
| PROTOCOL_VERSION | Integer | EMRP protocol version |
| MESSAGE_TYPE | String | Message classification |
| MESSAGE_ID | String | Message identifier |
| TIMESTAMP | String | Timezone-aware message timestamp |

### 8.1 Protocol Version

The PROTOCOL_VERSION field identifies the EMRP wire protocol version.

The current implementation supports integer value 1.

Messages containing unsupported protocol versions are rejected.

The EMRP protocol version is independent of the software release version.

### 8.2 Message Type

The MESSAGE_TYPE field identifies the purpose of the message.

Unsupported message types are rejected.

### 8.3 Message Identifier

The MESSAGE_ID field identifies the associated communication transaction.

The implementation generates message identifiers using universally unique identifiers (UUIDs).

Example:

```text
550e8400-e29b-41d4-a716-446655440000
```

The same emergency message identifier is preserved during all retransmissions associated with the original emergency request.

The server acknowledgment and device delivery-status notification reference the corresponding emergency message identifier.

The current message validator requires a nonempty identifier string. It does not enforce the complete UUID syntax for every received message.

### 8.4 Timestamp

The TIMESTAMP field represents the message creation time.

The implementation generates timezone-aware UTC timestamps using ISO 8601 formatting.

Example:

```text
2026-12-14T12:00:00.000000+00:00
```

The original emergency timestamp is preserved during retransmissions.

Acknowledgment and status messages contain their own creation timestamps.

The timestamp is not used to enforce a message expiration policy or cryptographic replay protection.

---

## 9. EMERGENCY Message Specification

### 9.1 Purpose

The EMERGENCY message represents an emergency assistance request generated by the emergency device.

### 9.2 Message Structure

| Field | Data Type | Required | Description |
|---|---|---|---|
| PROTOCOL_VERSION | Integer | Yes | Protocol version |
| MESSAGE_TYPE | String | Yes | EMERGENCY |
| DEVICE_ID | String | Yes | Emergency device identifier |
| MESSAGE_ID | String | Yes | Unique emergency identifier |
| TIMESTAMP | String | Yes | Original emergency creation timestamp |
| PRIORITY | String | Yes | Emergency priority |
| PATH_ID | String | Yes | Current communication path |
| ATTEMPT_NUMBER | Integer | Yes | Current transmission attempt number |
| PAYLOAD | String | Yes | Emergency request information |

### 9.3 Example Message

```json
{
    "PROTOCOL_VERSION": 1,
    "MESSAGE_TYPE": "EMERGENCY",
    "DEVICE_ID": "DEV001",
    "MESSAGE_ID": "550e8400-e29b-41d4-a716-446655440000",
    "TIMESTAMP": "2026-12-14T12:00:00+00:00",
    "PRIORITY": "HIGH",
    "PATH_ID": "WIFI",
    "ATTEMPT_NUMBER": 1,
    "PAYLOAD": "ASSISTANCE_REQUEST"
}
```

### 9.4 Device Identifier

DEVICE_ID identifies the emergency device generating the request.

The default emergency device identifier is DEV001.

The identifier is an application-level label and does not constitute authenticated device identity.

### 9.5 Payload

The PAYLOAD field contains the emergency request information.

The default implementation uses:

```text
ASSISTANCE_REQUEST
```

The current implementation does not define a structured medical information schema.

### 9.6 Attempt Number

ATTEMPT_NUMBER identifies the transmission attempt associated with the emergency request.

The initial attempt number is 1.

The attempt number increases when the communication hub initiates an additional transmission attempt.

### 9.7 Retransmission Example

If Wi-Fi fails and cellular communication is attempted, the emergency message becomes:

```json
{
    "PROTOCOL_VERSION": 1,
    "MESSAGE_TYPE": "EMERGENCY",
    "DEVICE_ID": "DEV001",
    "MESSAGE_ID": "550e8400-e29b-41d4-a716-446655440000",
    "TIMESTAMP": "2026-12-14T12:00:00+00:00",
    "PRIORITY": "HIGH",
    "PATH_ID": "CELLULAR",
    "ATTEMPT_NUMBER": 2,
    "PAYLOAD": "ASSISTANCE_REQUEST"
}
```

Only PATH_ID and ATTEMPT_NUMBER are modified during normal routing retransmission.

The emergency identity, original timestamp, device identifier, priority, and payload remain unchanged.

---

## 10. ACK Message Specification

### 10.1 Purpose

The ACK message confirms that the emergency server has accepted the emergency request or recognized it as a previously accepted incident.

### 10.2 Message Structure

| Field | Data Type | Required | Description |
|---|---|---|---|
| PROTOCOL_VERSION | Integer | Yes | Protocol version |
| MESSAGE_TYPE | String | Yes | ACK |
| MESSAGE_ID | String | Yes | Corresponding emergency identifier |
| TIMESTAMP | String | Yes | Acknowledgment creation timestamp |
| STATUS | String | Yes | ACCEPTED |

### 10.3 Example Message

```json
{
    "PROTOCOL_VERSION": 1,
    "MESSAGE_TYPE": "ACK",
    "MESSAGE_ID": "550e8400-e29b-41d4-a716-446655440000",
    "TIMESTAMP": "2026-12-14T12:00:00.012000+00:00",
    "STATUS": "ACCEPTED"
}
```

### 10.4 Acknowledgment Acceptance

The communication hub accepts an acknowledgment when:

- The message is successfully decoded.
- The protocol version is supported.
- The message type is ACK.
- The message identifier matches the current emergency transaction.
- The acknowledgment status is ACCEPTED.
- The sender endpoint corresponds to the gateway associated with the current transmission attempt.
- The acknowledgment is received within the configured waiting interval.

The acknowledgment confirms application-level emergency acceptance.

It does not indicate that medical personnel have been dispatched or that emergency assistance has physically arrived.

---

## 11. HEARTBEAT Message Specification

### 11.1 Purpose

The HEARTBEAT message provides a mechanism for testing communication availability.

### 11.2 Message Structure

| Field | Data Type | Required | Description |
|---|---|---|---|
| PROTOCOL_VERSION | Integer | Yes | Protocol version |
| MESSAGE_TYPE | String | Yes | HEARTBEAT |
| MESSAGE_ID | String | Yes | Heartbeat transaction identifier |
| TIMESTAMP | String | Yes | Heartbeat creation timestamp |
| PATH_ID | String | Yes | Communication path under evaluation |

### 11.3 Example Message

```json
{
    "PROTOCOL_VERSION": 1,
    "MESSAGE_TYPE": "HEARTBEAT",
    "MESSAGE_ID": "550e8400-e29b-41d4-a716-446655440001",
    "TIMESTAMP": "2026-12-14T12:00:05+00:00",
    "PATH_ID": "WIFI"
}
```

### 11.4 Implementation Status

Heartbeat message generation, forwarding, validation, and acknowledgment are implemented.

The current routing architecture does not periodically generate heartbeat messages to maintain a continuously updated path availability table.

---

## 12. HEARTBEAT_ACK Message Specification

### 12.1 Purpose

The HEARTBEAT_ACK message confirms successful processing of a heartbeat request.

### 12.2 Message Structure

| Field | Data Type | Required | Description |
|---|---|---|---|
| PROTOCOL_VERSION | Integer | Yes | Protocol version |
| MESSAGE_TYPE | String | Yes | HEARTBEAT_ACK |
| MESSAGE_ID | String | Yes | Corresponding heartbeat identifier |
| TIMESTAMP | String | Yes | Response creation timestamp |
| PATH_ID | String | Yes | Associated communication path |
| STATUS | String | Yes | Availability response |

### 12.3 Example Message

```json
{
    "PROTOCOL_VERSION": 1,
    "MESSAGE_TYPE": "HEARTBEAT_ACK",
    "MESSAGE_ID": "550e8400-e29b-41d4-a716-446655440001",
    "TIMESTAMP": "2026-12-14T12:00:05.012000+00:00",
    "PATH_ID": "WIFI",
    "STATUS": "AVAILABLE"
}
```

A successful heartbeat response indicates that the corresponding communication transaction completed.

It does not guarantee that the communication path will remain available for subsequent emergency requests.

---

## 13. STATUS Message Specification

### 13.1 Purpose

The STATUS message communicates the emergency transaction outcome from the communication hub to the emergency device.

### 13.2 Message Structure

| Field | Data Type | Required | Description |
|---|---|---|---|
| PROTOCOL_VERSION | Integer | Yes | Protocol version |
| MESSAGE_TYPE | String | Yes | STATUS |
| MESSAGE_ID | String | Yes | Corresponding emergency identifier |
| TIMESTAMP | String | Yes | Status creation timestamp |
| STATUS | String | Yes | Emergency transaction outcome |

### 13.3 Successful Delivery Example

```json
{
    "PROTOCOL_VERSION": 1,
    "MESSAGE_TYPE": "STATUS",
    "MESSAGE_ID": "550e8400-e29b-41d4-a716-446655440000",
    "TIMESTAMP": "2026-12-14T12:00:00.023000+00:00",
    "STATUS": "DELIVERED"
}
```

### 13.4 Unconfirmed Delivery Example

```json
{
    "PROTOCOL_VERSION": 1,
    "MESSAGE_TYPE": "STATUS",
    "MESSAGE_ID": "550e8400-e29b-41d4-a716-446655440000",
    "TIMESTAMP": "2026-12-14T12:00:02.008000+00:00",
    "STATUS": "UNCONFIRMED"
}
```

### 13.5 Operational Status Values

| Status | Meaning |
|---|---|
| DELIVERED | The communication hub received a valid server acknowledgment |
| UNCONFIRMED | Valid delivery confirmation was not obtained |

An UNCONFIRMED status does not necessarily indicate that the emergency server never received the request.

For example, an emergency request may reach the server while its acknowledgment is lost.

If the hub cannot transmit a STATUS message, the emergency device independently reports UNCONFIRMED after its local status timeout.

---

## 14. Message Validation

### 14.1 General Validation

Incoming messages are evaluated for:

1. Successful UTF-8 decoding.
2. Successful JSON deserialization.
3. Valid JSON object structure.
4. Supported protocol version.
5. Supported message type.
6. Presence of mandatory fields.
7. Valid field data types.
8. Nonempty message identifiers.
9. Valid timezone-aware timestamps.
10. Message-specific field requirements.

### 14.2 Emergency Message Validation

Emergency message validation additionally evaluates:

- Device identifier.
- Emergency priority.
- Communication path identifier.
- Positive integer attempt number.
- Emergency payload.

### 14.3 Endpoint Validation

Communication components also evaluate sender endpoint information where required by their respective processing logic.

For example, the hub checks that an acknowledgment originates from the gateway associated with the current attempt.

The emergency device checks that a delivery-status notification originates from the configured hub endpoint.

Endpoint validation provides basic communication consistency checking but does not provide cryptographic authentication.

### 14.4 Invalid Message Handling

Invalid or unsupported messages are rejected.

The current protocol does not define a negative acknowledgment message type.

Invalid emergency messages do not generate successful emergency acceptance acknowledgments.

Diagnostic information is recorded through the corresponding application logs and statistics.

---

## 15. Emergency Transaction Lifecycle

A normal emergency transaction consists of the following stages:

1. Emergency request generation.
2. Unique message identifier assignment.
3. Transmission from emergency device to communication hub.
4. Communication path selection.
5. Transmission from hub to selected gateway.
6. Gateway forwarding to emergency server.
7. Emergency message validation.
8. Unique incident registration or duplicate recognition.
9. Server acknowledgment generation.
10. Gateway acknowledgment forwarding.
11. Hub acknowledgment validation.
12. Delivery-status notification.
13. Transaction record generation.

### 15.1 Normal Communication Sequence

```text
Device        Hub        Wi-Fi Gateway        Server
  |            |               |                 |
  | EMERGENCY  |               |                 |
  |----------->|               |                 |
  |            | EMERGENCY     |                 |
  |            |-------------->|                 |
  |            |               | EMERGENCY       |
  |            |               |---------------->|
  |            |               |                 |
  |            |               | ACK             |
  |            |               |<----------------|
  |            | ACK           |                 |
  |            |<--------------|                 |
  | STATUS     |               |                 |
  |<-----------|               |                 |
  |            |               |                 |
```

A normal successful transaction contains six principal UDP datagrams.

---

## 16. Routing Policies

### 16.1 Single-Path Routing

The single-path routing architecture exclusively uses the residential Wi-Fi communication path.

```text
Candidate Paths = [WIFI]
```

If the Wi-Fi transmission does not produce a valid acknowledgment within the configured timeout, the transaction is reported as unconfirmed.

### 16.2 Static-Priority Multipath Routing

The static-priority multipath architecture uses the following candidate sequence:

```text
Candidate Paths = [WIFI, CELLULAR, RELAY]
```

The communication hub attempts the candidate paths sequentially.

The next candidate path is attempted when the current attempt fails to produce a valid acknowledgment.

The routing procedure terminates when:

- A valid acknowledgment is received.
- All candidate paths have been exhausted.
- Hub power becomes unavailable.
- Another terminal processing condition prevents continuation.

### 16.3 Routing Pseudocode

```text
RECEIVE emergency message

VALIDATE emergency message

CHECK hub power availability

IF hub power unavailable:
    RECORD unconfirmed transaction
    DO NOT transmit emergency message
    DO NOT transmit delivery status
    TERMINATE transaction

SELECT candidate paths according to routing policy

SET attempt number to 1

FOR each candidate path:

    CHECK hub power availability

    IF hub power unavailable:
        TERMINATE forwarding

    PREPARE emergency message
        Preserve original message identifier
        Preserve original timestamp
        Update path identifier
        Update attempt number

    TRANSMIT emergency message to selected gateway

    WAIT for valid acknowledgment

    IF valid acknowledgment received:
        RECORD successful delivery
        TRANSMIT delivery status if power permits
        TERMINATE transaction

    IF hub power unavailable:
        TERMINATE forwarding

    RECORD unsuccessful attempt

    INCREMENT attempt number

END FOR

RECORD unconfirmed transaction

TRANSMIT unconfirmed status if power permits
```

This pseudocode describes the principal routing behavior rather than every implementation-specific exception-handling branch.

### 16.4 Adaptive Routing

An adaptive cost-based routing mode was considered during project design.

The current release implements only SINGLE_PATH and STATIC_PRIORITY routing.

Adaptive cost-based path selection remains future work.

---

## 17. Acknowledgment and Retransmission Mechanism

### 17.1 Acknowledgment Timeout

The default acknowledgment timeout is:

```text
Tack = 2 seconds
```

The communication hub waits for a matching acknowledgment following each emergency transmission attempt.

If no valid acknowledgment is received within the waiting interval, the attempt is classified as unsuccessful.

### 17.2 Retransmission Policy

The current implementation permits one transmission attempt per candidate path.

The maximum number of transmission attempts is therefore:

```text
Single-Path Architecture: 1

Static-Priority Multipath Architecture: 3
```

Retransmissions preserve the original emergency message identifier.

### 17.3 Wi-Fi Failure Sequence

```text
Device       Hub       Wi-Fi      Cellular      Server
  |           |          |            |            |
  | EMERGENCY |          |            |            |
  |---------->|          |            |            |
  |           | Attempt1 |            |            |
  |           |--------->|            |            |
  |           |          X            |            |
  |           |                       |            |
  |           | ACK Timeout           |            |
  |           | approximately 2 s     |            |
  |           |                       |            |
  |           | Attempt2              |            |
  |           |---------------------->|            |
  |           |                       | EMERGENCY  |
  |           |                       |----------->|
  |           |                       | ACK        |
  |           |                       |<-----------|
  |           | ACK                   |            |
  |           |<----------------------|            |
  | STATUS    |                       |            |
  |<----------|                       |            |
```

### 17.4 Dual-Path Failure Sequence

```text
Attempt 1: WIFI
    No valid acknowledgment
    Wait for timeout

Attempt 2: CELLULAR
    No valid acknowledgment
    Wait for timeout

Attempt 3: RELAY
    Valid acknowledgment received

Final Status: DELIVERED
```

### 17.5 Retransmission Limitations

The protocol does not implement:

- Exponential timeout backoff.
- Adaptive retransmission timeout estimation.
- Congestion-window management.
- Persistent retransmission after all paths fail.
- Parallel emergency transmission through multiple paths.

---

## 18. Duplicate Incident Detection

### 18.1 Duplicate Detection Objective

An emergency request may be transmitted multiple times because its acknowledgment is delayed or lost.

Without duplicate detection, repeated transmissions could result in multiple registrations of the same emergency incident.

### 18.2 Server Processing Procedure

The emergency server maintains an in-memory collection of accepted emergency message identifiers.

When an emergency message is received:

```text
IF MESSAGE_ID has not previously been accepted:

    REGISTER emergency incident

    STORE MESSAGE_ID

    GENERATE ACK with status ACCEPTED

ELSE:

    IDENTIFY duplicate emergency message

    DO NOT register another emergency incident

    GENERATE ACK with status ACCEPTED
```

### 18.3 Duplicate Detection Properties

- Duplicate recognition is based on MESSAGE_ID.
- Retransmitted requests retain the original MESSAGE_ID.
- Previously accepted requests can be acknowledged again.
- Duplicate requests do not create additional incident records during the same server execution.

### 18.4 Duplicate Detection Limitations

Accepted emergency identifiers are maintained in memory.

The current implementation does not preserve duplicate detection state across server restarts.

The mechanism does not provide cryptographic replay protection or a permanent exactly-once delivery guarantee.

---

## 19. Power-Aware Communication

### 19.1 Hub Power States

| Mains Available | Backup Available | Hub State |
|---|---|---|
| True | True | MAINS |
| True | False | MAINS |
| False | True | BACKUP |
| False | False | NONE |

### 19.2 Communication Path Power Dependencies

| Communication Path | Mains Dependent |
|---|---|
| Wi-Fi | Yes |
| Cellular | No |
| Relay | No |

Cellular and relay communication paths are modeled as independently powered alternatives.

### 19.3 Effective Path Availability

For the deterministic availability model, a communication path is operationally available when:

```text
Path is administratively enabled

AND

(
    Path does not depend on residential mains
    OR
    Residential mains is available
)
```

Additional packet-loss and delay conditions may still prevent successful delivery.

### 19.4 Residential Power Failure

When residential mains power becomes unavailable and hub backup power remains available:

- The hub continues operating in BACKUP mode.
- The mains-dependent Wi-Fi gateway suppresses forwarding.
- The hub attempts cellular communication following the Wi-Fi acknowledgment timeout.
- Relay communication remains a tertiary alternative.

### 19.5 Complete Hub Power Failure

When both residential mains and backup power are unavailable:

- Emergency forwarding is suppressed.
- Delivery-status transmission is suppressed.
- The emergency device eventually reports UNCONFIRMED.
- The software process remains active for simulation diagnostics.

This behavior represents a simulated power failure rather than an actual electrical shutdown.

### 19.6 Power Restoration

After hub power is restored, the system can process new emergency requests.

Previously unconfirmed emergency requests are not automatically recovered or retransmitted.

---

## 20. Communication Path Modeling

Each communication gateway implements configurable path conditions.

| Parameter | Description |
|---|---|
| ENABLED | Administrative path availability |
| DELAY_MS | One-way forwarding delay |
| PACKET_LOSS | Packet-drop probability |
| MAINS_DEPENDENT | Residential power dependency |

The default forwarding delays are:

| Communication Path | One-Way Delay | Nominal Round-Trip Delay |
|---|---:|---:|
| Wi-Fi | 10 ms | 20 ms |
| Cellular | 30 ms | 60 ms |
| Relay | 60 ms | 120 ms |

Gateway forwarding delays are applied in both emergency-message and acknowledgment directions.

Actual measured round-trip times additionally include operating system scheduling, message processing, and communication overhead.

The configured delays are experimental model parameters and are not physical wireless network measurements.

---

## 21. Protocol Timing Model

### 21.1 Normal Successful Delivery

For a successful transmission through communication path i:

```text
Tdelivery ≈ 2di + Tprocessing
```

Where:

- Tdelivery is successful hub-level delivery latency.
- di is the configured one-way gateway delay.
- Tprocessing represents communication and processing overhead.

For Wi-Fi:

```text
Tdelivery ≈ 2(10 ms) + Tprocessing

Tdelivery ≈ 20 ms + Tprocessing
```

### 21.2 Successful Delivery Following Failover

For successful delivery on attempt k, assuming each previous attempt expires through its acknowledgment timeout:

```text
Tdelivery ≈ (k - 1)Tack + 2dk + Tprocessing
```

### 21.3 Cellular Failover

```text
Tdelivery ≈ 2000 + 2(30) + Tprocessing

Tdelivery ≈ 2060 ms + Tprocessing
```

### 21.4 Relay Failover

```text
Tdelivery ≈ 2(2000) + 2(60) + Tprocessing

Tdelivery ≈ 4120 ms + Tprocessing
```

### 21.5 Device Status Timeout

The default device waiting interval accommodates three acknowledgment waiting intervals and an additional margin:

```text
Tdevice = 3Tack + 2 seconds

Tdevice = 3(2) + 2

Tdevice = 8 seconds
```

The timeout is a local waiting limit and does not constitute a guaranteed end-to-end emergency response deadline.

---

## 22. Performance Metrics

### 22.1 Delivery Confirmation Rate

```text
DCR = (Nconfirmed / Nrequests) × 100%
```

Where:

- Nconfirmed is the number of emergency requests with confirmed delivery.
- Nrequests is the total number of generated emergency requests.

### 22.2 Successful Delivery Latency

```text
Ldelivery = tack_received - ttransaction_start
```

Successful delivery latency is calculated only for transactions that receive a valid acknowledgment.

Unconfirmed transactions are excluded from successful delivery latency statistics.

### 22.3 Transaction Completion Time

```text
Tcompletion = ttransaction_end - ttransaction_start
```

Transaction completion time includes both confirmed and unconfirmed hub-level transaction outcomes.

### 22.4 Device-Side Elapsed Time

```text
Tdevice_elapsed = tdevice_end - tdevice_start
```

Device-side elapsed time includes the device-to-hub communication interval and waiting for a matching delivery-status notification or local timeout.

It is distinct from hub-level successful delivery latency.

### 22.5 Failover Recovery Time

```text
Trecovery = tack_received - tfirst_failure_detected
```

Failover recovery time measures the interval between the first detected unsuccessful transmission attempt and the successful acknowledgment of a subsequent attempt.

This metric is defined only for successfully recovered failover transactions.

### 22.6 Retransmission Count

For a transaction with at least one transmission attempt:

```text
Nretransmissions = Nattempts - 1
```

For a transaction with zero attempts:

```text
Nretransmissions = 0
```

### 22.7 Retransmission Overhead

For the comparative experiments, where each emergency request initiates at least one transmission attempt:

```text
Overhead = ((Nattempts - Nrequests) / Nrequests) × 100%
```

This metric represents additional emergency transmission attempts relative to one initial transmission per emergency request.

It is not a measurement of total network byte overhead.

---

## 23. Protocol State Model

The following conceptual state model describes the communication hub's emergency transaction lifecycle.

| State | Description |
|---|---|
| IDLE | Waiting for an emergency request |
| VALIDATING | Validating received emergency message |
| POWER_CHECK | Evaluating hub power availability |
| PATH_SELECTION | Selecting the next candidate path |
| TRANSMITTING | Sending emergency request |
| WAITING_ACK | Waiting for a valid acknowledgment |
| FAILOVER | Transitioning to another communication path |
| DELIVERED | Valid acknowledgment received |
| UNCONFIRMED | Delivery confirmation not obtained |
| POWER_UNAVAILABLE | Hub forwarding and status transmission suppressed |
| COMPLETED | Transaction processing concluded |

### 23.1 State Transition Diagram

```text
                   IDLE
                     |
                     v
                 VALIDATING
                     |
                     v
                 POWER_CHECK
                  /       \
           Available    Unavailable
               |             |
               v             v
        PATH_SELECTION   POWER_UNAVAILABLE
               |             |
               v             |
         TRANSMITTING        |
               |             |
               v             |
          WAITING_ACK        |
           /       \         |
        Valid     Failure    |
         ACK         |       |
          |          v       |
          |       FAILOVER   |
          |        /    \    |
          |     Next    No   |
          |     Path    Path |
          |       |       |  |
          |       v       v  v
          | PATH_SELECTION  UNCONFIRMED
          |                    |
          v                    |
      DELIVERED                |
          |                    |
          +---------+----------+
                    |
                    v
                COMPLETED
                    |
                    v
                   IDLE
```

Power availability may also be evaluated during transmission, acknowledgment processing, and status generation.

The state names describe the protocol behavior conceptually and are not necessarily implemented as a dedicated finite-state-machine class.

---

## 24. Error Handling

| Condition | Expected Behavior |
|---|---|
| Malformed JSON | Reject message |
| Unsupported protocol version | Reject message |
| Unsupported message type | Reject message |
| Missing mandatory field | Reject message |
| Invalid communication path | Reject or suppress invalid transmission |
| Incorrect acknowledgment identifier | Ignore acknowledgment |
| Unexpected acknowledgment sender | Ignore acknowledgment |
| Acknowledgment timeout | Attempt next candidate path when available |
| Disabled communication path | Gateway suppresses forwarding |
| Mains-dependent path without power | Gateway suppresses forwarding |
| All candidate paths exhausted | Report UNCONFIRMED |
| Complete hub power loss | Suppress forwarding and status transmission |
| Device status timeout | Device reports UNCONFIRMED |
| Duplicate emergency message | Acknowledge without registering another incident |

Diagnostic logs and experimental records provide additional information concerning the corresponding processing outcomes.

---

## 25. Protocol Security Considerations

The current EMRP implementation provides basic message validation and endpoint consistency checking.

It does not implement production-grade communication security.

The following security mechanisms remain outside the current implementation:

- Cryptographic message authentication.
- Device identity authentication.
- Message confidentiality.
- Secure key exchange.
- Digital signatures.
- Cryptographic integrity protection.
- Persistent replay protection.
- Denial-of-service mitigation.
- Secure device enrollment.
- Authorization of emergency assistance requests.

The UUID-based duplicate detection mechanism is intended to prevent repeated incident registration during normal retransmission behavior.

It is not a substitute for cryptographic authentication or replay protection.

The current prototype must therefore remain within a controlled academic testing environment.

---

## 26. Protocol Verification

The protocol was evaluated through component verification, integration testing, automated experimentation, and Wireshark packet inspection.

### 26.1 Message-Level Verification

| Test | Expected Result |
|---|---|
| Valid emergency message | ACK generated |
| Duplicate emergency message | ACK generated without additional incident registration |
| Valid heartbeat message | HEARTBEAT_ACK generated |
| Unsupported protocol version | Message rejected |
| Missing mandatory field | Message rejected |
| Malformed JSON | Message rejected |
| Unsupported message type | Message rejected |

### 26.2 Routing-Level Verification

| Scenario | Expected Multipath Behavior |
|---|---|
| Normal communication | Wi-Fi acknowledgment |
| Wi-Fi failure | Cellular failover |
| Wi-Fi and cellular failure | Relay failover |
| Residential power failure | Backup-powered cellular failover |
| Complete hub power failure | No emergency forwarding |
| Power restoration | Successful processing of a new emergency request |

### 26.3 Experimental Validation

The final comparative evaluation consisted of:

| Measurement | Result |
|---|---:|
| Emergency Requests | 240 |
| Transmission Attempts | 360 |
| Confirmed Deliveries | 150 |
| Unconfirmed Deliveries | 90 |
| Retransmissions | 120 |
| ACK Timeouts | 210 |
| Successful Failover Transactions | 90 |
| Automated Validation Passes | 240 |
| Automated Validation Failures | 0 |

These results validate the expected behavior of the implemented protocol under the selected deterministic experimental configurations.

---

## 27. Protocol Implementation Mapping

| Protocol Responsibility | Implementation File |
|---|---|
| Shared protocol parameters | protocols/config.py |
| Message creation | protocols/emrp.py |
| Message encoding and decoding | protocols/emrp.py |
| Message validation | protocols/emrp.py |
| Emergency generation | emergency_device/device.py |
| Device delivery-status processing | emergency_device/device.py |
| Emergency transaction management | emergency_hub/hub.py |
| Acknowledgment processing | emergency_hub/hub.py |
| Routing and retransmission | emergency_hub/routing.py |
| Hub power management | emergency_hub/power_manager.py |
| Gateway forwarding | communication_paths/gateway.py |
| Communication path conditions | communication_paths/path_config.json |
| Emergency acceptance | emergency_server/server.py |
| Duplicate incident detection | emergency_server/server.py |
| Automated infrastructure management | experiments/system_controller.py |
| Experimental verification | experiments/experiment_runner.py |
| Statistical performance evaluation | experiments/performance_analysis.py |
| Interactive demonstration | dashboard/app.py |

---

## 28. Implemented and Reserved Features

| Feature | Implementation Status |
|---|---|
| UDP communication | Implemented |
| JSON message encoding | Implemented |
| Protocol version validation | Implemented |
| UUID generation | Implemented |
| Emergency acknowledgment | Implemented |
| Sequential retransmission | Implemented |
| Static-priority multipath routing | Implemented |
| Single-path baseline routing | Implemented |
| In-memory duplicate detection | Implemented |
| Heartbeat message support | Implemented |
| Delivery-status notification | Implemented |
| Simulated power-aware communication | Implemented |
| Configurable gateway delay | Implemented |
| Configurable packet loss | Implemented |
| Transaction performance logging | Implemented |
| Adaptive cost-based routing | Reserved |
| Continuous heartbeat monitoring | Reserved |
| Persistent emergency message queuing | Reserved |
| Persistent duplicate detection | Future work |
| Priority-based transaction scheduling | Future work |
| Concurrent emergency transaction handling | Future work |
| Cryptographic authentication | Future work |
| Physical wireless integration | Future work |
| Physical battery measurement | Future work |

---

## 29. Protocol Limitations

EMRP Version 1 is an experimental application-layer protocol.

The current implementation has the following limitations:

1. Communication is evaluated through localhost UDP endpoints.
2. Physical wireless communication paths are not integrated.
3. Communication path failures are simulated.
4. Power availability is simulated.
5. Emergency transactions are processed sequentially.
6. Communication path selection uses a fixed priority sequence.
7. Persistent emergency message queuing is unavailable.
8. Duplicate detection state is not persistent.
9. Continuous heartbeat-based path monitoring is unavailable.
10. Production-grade security mechanisms are unavailable.
11. No application-layer congestion-control mechanism is implemented.
12. No guaranteed delivery mechanism exists when all communication paths are unavailable.
13. The protocol does not guarantee delivery when hub power is unavailable.
14. The prototype is not connected to actual emergency dispatch services.

---

## 30. Conclusion

The Emergency Multi-Path Reliability Protocol provides a specialized application-layer communication mechanism for investigating fault-tolerant emergency assistance systems.

By combining UDP communication, unique emergency message identification, acknowledgment-based retransmission, duplicate incident detection, static-priority multipath routing, and simulated power-aware communication, EMRP provides a reproducible framework for evaluating alternative emergency communication architectures.

The implemented protocol demonstrated successful communication failover under controlled residential communication failures and simulated residential power interruptions.

The protocol remains an academic proof of concept and requires additional security, persistence, hardware integration, and large-scale validation before consideration for operational emergency communication applications.

---

## Author

Mahekkumar Pavthawala

Graduate Student — Electrical and Computer Engineering

University of Detroit Mercy

Fall 2026

**End of EMRP Protocol Specification — Version 1**