"""
================================================================================
Project: Emergency Multi-Path Reliability Protocol (EMRP)
Module: emrp.py
Component: Application-Layer Protocol Implementation

Author: Mahekkumar Pavthawala
Current Version: v1.2.0
Development Status: IMPLEMENTED
Last Updated: 2026-12-05

Purpose:
    Implement the Emergency Multi-Path Reliability Protocol (EMRP)
    as a custom application-layer protocol operating over UDP.

Responsibilities:
    1. Generate unique message identifiers.
    2. Generate UTC timestamps.
    3. Create emergency messages.
    4. Create acknowledgment messages.
    5. Create heartbeat messages.
    6. Create heartbeat acknowledgment messages.
    7. Create status messages.
    8. Encode messages into JSON-formatted UDP-compatible bytes.
    9. Decode received UDP payloads.
   10. Validate EMRP message structures and required fields.

Dependencies:
    - json
    - uuid
    - datetime
    - config.py

Version History:
--------------------------------------------------------------------------------
Version     Date          Description
--------------------------------------------------------------------------------
v1.0.0      2026-11-28    Initial EMRP protocol development.
                          Defined emergency message structure.
                          Introduced unique message identifiers,
                          timestamps and acknowledgment messages.

v1.1.0      2026-11-30    Extended EMRP message definitions to support
                          heartbeat and heartbeat acknowledgment messages.
                          Added communication-path identification
                          for network health monitoring.

v1.2.0      2026-12-05    Extended protocol message creation and validation.
                          Added status message support.
                          Implemented JSON encoding and decoding.
                          Added protocol version verification.
                          Added message-specific field validation.
                          Added priority, path identifier and
                          transmission attempt validation.
                          Prepared message structures for multipath
                          communication and future adaptive routing.
--------------------------------------------------------------------------------

Testing Status:
    - Individual protocol function testing pending.
    - Emergency monitoring server integration pending.
    - Emergency communication hub integration pending.
    - Wireshark packet verification pending.

Known Limitations:
    - Automatic retransmission is not implemented in this module.
    - Automatic path selection is not implemented in this module.
    - Duplicate incident detection will be handled by the server.
    - Periodic heartbeat scheduling will be handled by the hub.
    - Message authentication and encryption are not implemented.

================================================================================
"""

import json
import uuid

from datetime import datetime, timezone

from protocols.config import (
    PROTOCOL_VERSION,
    BUFFER_SIZE,
    MSG_EMERGENCY,
    MSG_ACK,
    MSG_HEARTBEAT,
    MSG_HEARTBEAT_ACK,
    MSG_STATUS,
    VALID_MESSAGE_TYPES,
    VALID_PRIORITIES,
    PRIORITY_HIGH,
    PATH_WIFI,
    PATH_PRIORITY
)


# ----------------------------------------------------------
# SECTION 1: TIMESTAMP GENERATION
# ----------------------------------------------------------

def generate_timestamp():
    """
    Generate the current timestamp in UTC.

    UTC is used to maintain consistent timestamps
    across different system components.
    """

    return datetime.now(timezone.utc).isoformat()


# ----------------------------------------------------------
# SECTION 2: UNIQUE MESSAGE IDENTIFIER
# ----------------------------------------------------------

def generate_message_id():
    """
    Generate a unique identifier for an EMRP message.

    UUID identifiers help the monitoring server
    distinguish different emergency incidents.
    """

    return str(uuid.uuid4())


# ----------------------------------------------------------
# SECTION 3: EMERGENCY MESSAGE CREATION
# ----------------------------------------------------------

def create_emergency_message(
    device_id,
    payload="ASSISTANCE_REQUEST",
    priority=PRIORITY_HIGH,
    path_id=PATH_WIFI,
    message_id=None,
    attempt_number=1
):
    """
    Create an EMRP emergency message.

    A new message ID is generated for a new emergency.

    During retransmission, the original message ID
    must be retained to prevent duplicate incidents.
    """

    if message_id is None:
        message_id = generate_message_id()

    message = {
        "PROTOCOL_VERSION": PROTOCOL_VERSION,
        "MESSAGE_TYPE": MSG_EMERGENCY,
        "DEVICE_ID": device_id,
        "MESSAGE_ID": message_id,
        "TIMESTAMP": generate_timestamp(),
        "PRIORITY": priority,
        "PATH_ID": path_id,
        "ATTEMPT_NUMBER": attempt_number,
        "PAYLOAD": payload
    }

    return message


# ----------------------------------------------------------
# SECTION 4: ACKNOWLEDGMENT MESSAGE CREATION
# ----------------------------------------------------------

def create_ack_message(message_id, status="ACCEPTED"):
    """
    Create an acknowledgment for a received emergency.

    The acknowledgment contains the original message ID
    so the hub can identify the accepted request.
    """

    acknowledgment = {
        "PROTOCOL_VERSION": PROTOCOL_VERSION,
        "MESSAGE_TYPE": MSG_ACK,
        "MESSAGE_ID": message_id,
        "STATUS": status,
        "TIMESTAMP": generate_timestamp()
    }

    return acknowledgment


# ----------------------------------------------------------
# SECTION 5: HEARTBEAT MESSAGE CREATION
# ----------------------------------------------------------

def create_heartbeat_message(path_id):
    """
    Create a heartbeat message to test the availability
    of a communication path.
    """

    heartbeat = {
        "PROTOCOL_VERSION": PROTOCOL_VERSION,
        "MESSAGE_TYPE": MSG_HEARTBEAT,
        "MESSAGE_ID": generate_message_id(),
        "PATH_ID": path_id,
        "TIMESTAMP": generate_timestamp()
    }

    return heartbeat


# ----------------------------------------------------------
# SECTION 6: HEARTBEAT ACKNOWLEDGMENT
# ----------------------------------------------------------

def create_heartbeat_ack(message_id, path_id):
    """
    Create a response to a received heartbeat.

    The original heartbeat message ID is retained
    so the sender can match the response to its request.
    """

    heartbeat_ack = {
        "PROTOCOL_VERSION": PROTOCOL_VERSION,
        "MESSAGE_TYPE": MSG_HEARTBEAT_ACK,
        "MESSAGE_ID": message_id,
        "PATH_ID": path_id,
        "TIMESTAMP": generate_timestamp(),
        "STATUS": "AVAILABLE"
    }

    return heartbeat_ack


# ----------------------------------------------------------
# SECTION 7: STATUS MESSAGE CREATION
# ----------------------------------------------------------

def create_status_message(message_id, status):
    """
    Create a status message.

    Status messages can be used by the hub to report
    emergency delivery or communication conditions.
    """

    message = {
        "PROTOCOL_VERSION": PROTOCOL_VERSION,
        "MESSAGE_TYPE": MSG_STATUS,
        "MESSAGE_ID": message_id,
        "TIMESTAMP": generate_timestamp(),
        "STATUS": status
    }

    return message


# ----------------------------------------------------------
# SECTION 8: MESSAGE ENCODING
# ----------------------------------------------------------

def encode_message(message):
    """
    Convert a Python dictionary into JSON-formatted bytes.

    UDP sockets transmit bytes rather than Python
    dictionaries.
    """

    encoded_data = json.dumps(message).encode("utf-8")

    # Prevent messages from exceeding our receive buffer.
    if len(encoded_data) > BUFFER_SIZE:
        raise ValueError("EMRP message exceeds buffer size.")

    return encoded_data


# ----------------------------------------------------------
# SECTION 9: MESSAGE DECODING
# ----------------------------------------------------------

def decode_message(data):
    """
    Convert received UDP bytes into a Python dictionary.

    Invalid JSON or incorrectly structured messages
    are rejected.
    """

    try:

        message = json.loads(data.decode("utf-8"))

        if not isinstance(message, dict):
            raise ValueError(
                "EMRP message must be a JSON object."
            )

        return message

    except (UnicodeDecodeError, json.JSONDecodeError) as error:

        raise ValueError(
            f"Unable to decode EMRP message: {error}"
        ) from error


# ----------------------------------------------------------
# SECTION 10: MESSAGE VALIDATION
# ----------------------------------------------------------

def validate_message(message):
    """
    Validate an EMRP message.

    Returns:
        True  - Valid EMRP message.
        False - Invalid EMRP message.
    """

    # The message must be a dictionary.
    if not isinstance(message, dict):
        return False

    # Verify protocol version.
    if (
        type(message.get("PROTOCOL_VERSION")) is not int
        or message["PROTOCOL_VERSION"] != PROTOCOL_VERSION
    ):
        return False

    # Verify message type.
    message_type = message.get("MESSAGE_TYPE")

    if (
        not isinstance(message_type, str)
        or message_type not in VALID_MESSAGE_TYPES
    ):
        return False

    # Verify the message identifier.
    message_id = message.get("MESSAGE_ID")

    if not isinstance(message_id, str) or not message_id.strip():
        return False

    # Verify that a timestamp is present.
    timestamp = message.get("TIMESTAMP")

    if not isinstance(timestamp, str) or not timestamp:
        return False

    try:
        parsed_time = datetime.fromisoformat(timestamp)

        if parsed_time.utcoffset() is None:
            return False

    except ValueError:
        return False

    # ------------------------------------------------------
    # Emergency-specific validation
    # ------------------------------------------------------

    if message_type == MSG_EMERGENCY:

        required_fields = [
            "DEVICE_ID",
            "PRIORITY",
            "PATH_ID",
            "ATTEMPT_NUMBER",
            "PAYLOAD"
        ]

        for field in required_fields:

            if field not in message:
                return False

        # Validate device identifier.
        if (
            not isinstance(message["DEVICE_ID"], str)
            or not message["DEVICE_ID"].strip()
        ):
            return False

        # Validate priority.
        if (
            not isinstance(message["PRIORITY"], str)
            or message["PRIORITY"] not in VALID_PRIORITIES
        ):
            return False

        # Validate communication path.
        if message["PATH_ID"] not in PATH_PRIORITY:
            return False

        # Validate transmission attempt number.
        if (
            type(message["ATTEMPT_NUMBER"]) is not int
            or message["ATTEMPT_NUMBER"] < 1
        ):
            return False

        # Validate payload.
        if (
            not isinstance(message["PAYLOAD"], str)
            or not message["PAYLOAD"].strip()
        ):
            return False

    # ------------------------------------------------------
    # Acknowledgment-specific validation
    # ------------------------------------------------------

    elif message_type == MSG_ACK:

        if message.get("STATUS") != "ACCEPTED":
            return False

    # ------------------------------------------------------
    # Heartbeat-specific validation
    # ------------------------------------------------------

    elif message_type in (MSG_HEARTBEAT, MSG_HEARTBEAT_ACK):

        if message.get("PATH_ID") not in PATH_PRIORITY:
            return False

        if message_type == MSG_HEARTBEAT_ACK:

            if message.get("STATUS") != "AVAILABLE":
                return False

    # ------------------------------------------------------
    # Status-specific validation
    # ------------------------------------------------------

    elif message_type == MSG_STATUS:

        status = message.get("STATUS")

        if not isinstance(status, str) or not status.strip():
            return False

    return True