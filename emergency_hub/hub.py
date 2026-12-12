"""
================================================================================
Project: Emergency Multi-Path Reliability Protocol (EMRP)
Module: hub.py
Component: Emergency Communication Hub

Author: Mahekkumar Pavthawala
Current Version: v1.0.0
Development Status: INTEGRATION TESTED
Last Updated: 2026-12-12

Purpose:
    Coordinate communication between the emergency device
    and emergency monitoring server.

Responsibilities:
    1. Receive emergency requests from the device.
    2. Decode and validate incoming EMRP messages.
    3. Forward emergency messages to the monitoring server.
    4. Wait for matching server acknowledgments.
    5. Handle acknowledgment timeouts.
    6. Return delivery status to the emergency device.
    7. Maintain communication statistics.
    8. Measure acknowledgment latency.

Dependencies:
    - socket
    - time
    - json
    - protocols.config
    - protocols.emrp

Version History:
    v1.0.0 - Initial single-path communication hub.

Testing Status:
    - Emergency hub socket initialization verified.
    - Emergency device integration verified.
    - Monitoring server integration verified.
    - Emergency message forwarding verified.
    - Message identifier preservation verified.
    - Server acknowledgment correlation verified.
    - Delivery status generation verified.
    - Windows UDP connection reset handling verified.
    - Server unavailability handling verified.
    - Communication restoration verified.
    - Communication statistics verified.
    - Graceful hub shutdown verified.
    - Wireshark packet verification completed.
    - Independent gateway integration pending.
    - Automatic failover testing pending.

Known Limitations:
    - Direct hub-to-server communication is temporary.
    - Independent gateways are not yet integrated.
    - Automatic failover is not yet implemented.
    - Emergency requests are processed sequentially.
    - Persistent emergency storage is not implemented.
    - Authentication and encryption are not implemented.

================================================================================
"""

import socket
import time
import json

from protocols.config import (
    HUB_ADDRESS,
    DEVICE_ADDRESS,
    SERVER_ADDRESS,
    BUFFER_SIZE,
    ACK_TIMEOUT,
    SOCKET_POLL_TIMEOUT,
    PATH_WIFI,
    MSG_EMERGENCY,
    MSG_ACK
)

from protocols.emrp import (
    encode_message,
    decode_message,
    validate_message,
    create_status_message,
    generate_timestamp
)


# ==============================================================================
# SECTION 1: HUB STATISTICS
# ==============================================================================

statistics = {
    "TOTAL_PACKETS": 0,
    "VALID_EMERGENCIES": 0,
    "INVALID_MESSAGES": 0,
    "IGNORED_PACKETS": 0,
    "TRANSMISSION_ATTEMPTS": 0,
    "ACK_RECEIVED": 0,
    "ACK_TIMEOUTS": 0,
    "DELIVERED_EMERGENCIES": 0,
    "UNCONFIRMED_EMERGENCIES": 0,
    "STATUS_MESSAGES_SENT": 0,
    "TRANSMISSION_ERRORS": 0
}


# ==============================================================================
# SECTION 2: EVENT LOGGING
# ==============================================================================

def log_event(event_type, description):

    print(
        f"[{generate_timestamp()}] "
        f"[{event_type}] {description}"
    )


# ==============================================================================
# SECTION 3: WAIT FOR SERVER ACKNOWLEDGMENT
# ==============================================================================

def wait_for_ack(hub_socket, message_id):

    deadline = time.monotonic() + ACK_TIMEOUT

    while time.monotonic() < deadline:

        remaining_time = deadline - time.monotonic()

        if remaining_time <= 0:
            break

        hub_socket.settimeout(
            min(SOCKET_POLL_TIMEOUT, remaining_time)
        )

        try:

            data, sender_address = hub_socket.recvfrom(65535)

        except socket.timeout:

            continue

        except OSError as error:

            statistics["TRANSMISSION_ERRORS"] += 1

            log_event("SOCKET_ERROR", str(error))

            return None, "SOCKET_ERROR"

        statistics["TOTAL_PACKETS"] += 1

        # ACK must originate from the expected server.
        if sender_address != SERVER_ADDRESS:

            statistics["IGNORED_PACKETS"] += 1
            continue

        if len(data) > BUFFER_SIZE:

            statistics["INVALID_MESSAGES"] += 1
            continue

        try:

            message = decode_message(data)

        except ValueError:

            statistics["INVALID_MESSAGES"] += 1
            continue

        if not validate_message(message):

            statistics["INVALID_MESSAGES"] += 1
            continue

        if message["MESSAGE_TYPE"] != MSG_ACK:

            statistics["IGNORED_PACKETS"] += 1
            continue

        # Reject acknowledgments belonging to another request.
        if message["MESSAGE_ID"] != message_id:

            statistics["IGNORED_PACKETS"] += 1
            continue

        return message, "ACK_RECEIVED"

    statistics["ACK_TIMEOUTS"] += 1

    return None, "ACK_TIMEOUT"


# ==============================================================================
# SECTION 4: SEND STATUS TO EMERGENCY DEVICE
# ==============================================================================

def send_status(
    hub_socket,
    message_id,
    status,
    device_address
):

    status_message = create_status_message(
        message_id=message_id,
        status=status
    )

    try:

        hub_socket.sendto(
            encode_message(status_message),
            device_address
        )

        statistics["STATUS_MESSAGES_SENT"] += 1

        log_event(
            "STATUS_SENT",
            f"{message_id} | {status}"
        )

    except (OSError, ValueError) as error:

        statistics["TRANSMISSION_ERRORS"] += 1

        log_event("STATUS_ERROR", str(error))


# ==============================================================================
# SECTION 5: PROCESS EMERGENCY REQUEST
# ==============================================================================

def process_emergency(
    message,
    device_address,
    hub_socket
):

    statistics["VALID_EMERGENCIES"] += 1

    message_id = message["MESSAGE_ID"]

    print("\n" + "=" * 75)
    print("EMERGENCY REQUEST RECEIVED BY HUB")
    print("=" * 75)

    print(json.dumps(message, indent=4))

    # Preserve the original message ID and timestamp.
    outgoing_message = message.copy()

    # Temporary single-path routing decision.
    outgoing_message["PATH_ID"] = PATH_WIFI
    outgoing_message["ATTEMPT_NUMBER"] = 1

    log_event(
        "PATH_SELECTED",
        "WIFI - Direct single-path baseline"
    )

    acknowledgment = None
    start_time = time.perf_counter()

    try:

        statistics["TRANSMISSION_ATTEMPTS"] += 1

        hub_socket.sendto(
            encode_message(outgoing_message),
            SERVER_ADDRESS
        )

        log_event(
            "EMERGENCY_FORWARDED",
            f"Message ID: {message_id}"
        )

        log_event(
            "WAITING_ACK",
            f"Timeout: {ACK_TIMEOUT} seconds"
        )

        acknowledgment, reason = wait_for_ack(
            hub_socket,
            message_id
        )

    except (OSError, ValueError) as error:

        statistics["TRANSMISSION_ERRORS"] += 1

        reason = "TRANSMISSION_ERROR"

        log_event("TRANSMISSION_ERROR", str(error))

    elapsed_ms = (
        time.perf_counter() - start_time
    ) * 1000

    if acknowledgment is not None:

        statistics["ACK_RECEIVED"] += 1
        statistics["DELIVERED_EMERGENCIES"] += 1

        status = "DELIVERED"

        log_event(
            "ACK_RECEIVED",
            f"Message ID: {message_id}"
        )

        log_event(
            "ACK_LATENCY",
            f"{elapsed_ms:.3f} ms"
        )

    else:

        statistics["UNCONFIRMED_EMERGENCIES"] += 1

        status = "UNCONFIRMED"

        log_event(
            reason,
            f"Delivery could not be confirmed: {message_id}"
        )

    # Return the final status to the originating device.
    send_status(
        hub_socket,
        message_id,
        status,
        device_address
    )

    # Restore the listening socket polling interval.
    hub_socket.settimeout(SOCKET_POLL_TIMEOUT)


# ==============================================================================
# SECTION 6: DISPLAY HUB STATISTICS
# ==============================================================================

def display_statistics():

    print("\n" + "=" * 75)
    print("EMRP COMMUNICATION HUB STATISTICS")
    print("=" * 75)

    for key, value in statistics.items():

        print(f"{key:<30}: {value}")

    print("=" * 75)


# ==============================================================================
# SECTION 7: DISPLAY STARTUP INFORMATION
# ==============================================================================

def display_startup_information():

    print("\n" + "=" * 75)
    print("EMRP EMERGENCY COMMUNICATION HUB")
    print("=" * 75)

    print("Software Version : v1.0.0")
    print("Routing Mode     : SINGLE_PATH")
    print(f"Hub Address      : {HUB_ADDRESS}")
    print(f"Device Address   : {DEVICE_ADDRESS}")
    print(f"Server Address   : {SERVER_ADDRESS}")
    print(f"ACK Timeout      : {ACK_TIMEOUT} seconds")
    print("Hub Status       : ONLINE")

    print("-" * 75)
    print("Waiting for emergency requests...")
    print("Press Ctrl+C to terminate the hub.")
    print("=" * 75)


# ==============================================================================
# SECTION 8: MAIN HUB FUNCTION
# ==============================================================================

def main():

    hub_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    try:

        hub_socket.bind(HUB_ADDRESS)

        hub_socket.settimeout(SOCKET_POLL_TIMEOUT)

        display_startup_information()

        while True:

            try:

                data, sender_address = hub_socket.recvfrom(65535)

            except socket.timeout:

                continue

            except ConnectionResetError as error:

                # Windows may report an ICMP port-unreachable
                # response as a UDP connection reset.
                statistics["TRANSMISSION_ERRORS"] += 1

                log_event("SOCKET_ERROR", str(error))

                continue

            statistics["TOTAL_PACKETS"] += 1

            if sender_address != DEVICE_ADDRESS:

                statistics["IGNORED_PACKETS"] += 1
                continue

            if len(data) > BUFFER_SIZE:

                statistics["INVALID_MESSAGES"] += 1
                continue

            try:

                message = decode_message(data)

            except ValueError as error:

                statistics["INVALID_MESSAGES"] += 1

                log_event("DECODE_ERROR", str(error))

                continue

            if not validate_message(message):

                statistics["INVALID_MESSAGES"] += 1

                log_event(
                    "VALIDATION_ERROR",
                    "Invalid EMRP message."
                )

                continue

            if message["MESSAGE_TYPE"] != MSG_EMERGENCY:

                statistics["IGNORED_PACKETS"] += 1
                continue

            process_emergency(
                message,
                sender_address,
                hub_socket
            )

    except KeyboardInterrupt:

        log_event(
            "SYSTEM",
            "Hub termination requested."
        )

    except OSError as error:

        log_event("SOCKET_ERROR", str(error))

    finally:

        hub_socket.close()

        display_statistics()

        log_event(
            "SYSTEM",
            "Emergency communication hub offline."
        )


# ==============================================================================
# SECTION 9: PROGRAM ENTRY POINT
# ==============================================================================

if __name__ == "__main__":

    main()