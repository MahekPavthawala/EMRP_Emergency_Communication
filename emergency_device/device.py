"""
================================================================================
Project: Emergency Multi-Path Reliability Protocol (EMRP)
Module: device.py
Component: Emergency Device Simulator

Author: Mahekkumar Pavthawala
Current Version: v1.0.0
Development Status: INTEGRATION TESTED
Last Updated: 2026-12-12

Purpose:
    Simulate an elderly user's emergency assistance device.

Responsibilities:
    1. Generate emergency assistance requests.
    2. Transmit EMRP messages to the communication hub.
    3. Receive and validate delivery status messages.
    4. Measure end-to-end confirmation latency.
    5. Support manual and automated emergency generation.
    6. Handle communication timeouts and socket errors.

Dependencies:
    - socket
    - time
    - json
    - protocols.config
    - protocols.emrp

Version History:
    v1.0.0 - Initial emergency device implementation.

Testing Status:
    - Emergency device socket initialization verified.
    - Emergency message generation verified.
    - Device-to-hub communication verified.
    - Delivery status reception and validation verified.
    - Successful emergency delivery verified.
    - Server unavailability handling verified.
    - Communication restoration verified.
    - End-to-end latency measurement verified.
    - Graceful device shutdown verified.
    - Wireshark packet verification completed.
    - Multipath communication integration pending.
    - Automated experimental execution pending.

Known Limitations:
    - Emergency triggers are simulated through terminal input.
    - Local wearable communication is modeled using UDP.
    - Physical medical sensors are not implemented.
    - Authentication and encryption are not implemented.

================================================================================
"""

import socket
import time
import json

from protocols.config import (
    DEVICE_ADDRESS,
    HUB_ADDRESS,
    BUFFER_SIZE,
    ACK_TIMEOUT,
    SOCKET_POLL_TIMEOUT,
    PATH_PRIORITY,
    MAX_ATTEMPTS_PER_PATH,
    MSG_STATUS
)

from protocols.emrp import (
    create_emergency_message,
    encode_message,
    decode_message,
    validate_message,
    generate_timestamp
)


# ==============================================================================
# SECTION 1: DEVICE CONFIGURATION
# ==============================================================================

DEVICE_ID = "DEV001"

# Allow enough time for future multipath transmission attempts.
DEVICE_STATUS_TIMEOUT = (
    ACK_TIMEOUT
    * len(PATH_PRIORITY)
    * MAX_ATTEMPTS_PER_PATH
    + 2.0
)


# ==============================================================================
# SECTION 2: DEVICE EVENT LOGGING
# ==============================================================================

def log_event(event_type, description):

    print(
        f"[{generate_timestamp()}] "
        f"[{event_type}] {description}"
    )


# ==============================================================================
# SECTION 3: WAIT FOR DELIVERY STATUS
# ==============================================================================

def wait_for_status(device_socket, message_id):

    deadline = time.monotonic() + DEVICE_STATUS_TIMEOUT

    while time.monotonic() < deadline:

        remaining_time = deadline - time.monotonic()

        if remaining_time <= 0:
            break

        device_socket.settimeout(
            min(SOCKET_POLL_TIMEOUT, remaining_time)
        )

        try:

            data, sender_address = device_socket.recvfrom(65535)

        except socket.timeout:

            continue

        except OSError as error:

            log_event("SOCKET_ERROR", str(error))
            return None

        # Accept status messages only from the configured hub.
        if sender_address != HUB_ADDRESS:

            log_event("IGNORED", "Unexpected sender.")
            continue

        if len(data) > BUFFER_SIZE:

            log_event("IGNORED", "Oversized message.")
            continue

        try:

            message = decode_message(data)

        except ValueError:

            log_event("IGNORED", "Invalid JSON message.")
            continue

        if not validate_message(message):
            continue

        if message["MESSAGE_TYPE"] != MSG_STATUS:
            continue

        if message["MESSAGE_ID"] != message_id:
            continue

        return message

    return None


# ==============================================================================
# SECTION 4: GENERATE AND TRANSMIT AN EMERGENCY
# ==============================================================================

def send_emergency(
    device_socket,
    device_id=DEVICE_ID,
    payload="ASSISTANCE_REQUEST"
):

    # Generate a unique emergency request.
    message = create_emergency_message(
        device_id=device_id,
        payload=payload
    )

    message_id = message["MESSAGE_ID"]

    print("\n" + "=" * 75)
    print("EMERGENCY REQUEST GENERATED")
    print("=" * 75)

    print(json.dumps(message, indent=4))

    start_time = time.perf_counter()

    try:

        device_socket.sendto(
            encode_message(message),
            HUB_ADDRESS
        )

        log_event(
            "EMERGENCY_SENT",
            f"Message ID: {message_id}"
        )

        log_event(
            "WAITING_STATUS",
            "Waiting for communication hub confirmation."
        )

        status_message = wait_for_status(
            device_socket,
            message_id
        )

    except (OSError, ValueError) as error:

        log_event("TRANSMISSION_ERROR", str(error))
        status_message = None

    elapsed_ms = (
        time.perf_counter() - start_time
    ) * 1000

    if status_message is None:

        status = "UNCONFIRMED"

        log_event(
            "STATUS_TIMEOUT",
            "No valid delivery confirmation received."
        )

    else:

        status = status_message["STATUS"]

        print("\nReceived STATUS Message:")
        print(json.dumps(status_message, indent=4))

    delivered = status == "DELIVERED"

    print("\n" + "-" * 75)
    print(f"Message ID       : {message_id}")
    print(f"Delivery Status  : {status}")
    print(f"Elapsed Time     : {elapsed_ms:.3f} ms")
    print("-" * 75)

    # Return structured results for future automated experiments.
    return {
        "MESSAGE_ID": message_id,
        "DEVICE_ID": device_id,
        "STATUS": status,
        "DELIVERED": delivered,
        "ELAPSED_MS": elapsed_ms
    }


# ==============================================================================
# SECTION 5: DISPLAY DEVICE INFORMATION
# ==============================================================================

def display_startup_information():

    print("\n" + "=" * 75)
    print("EMRP EMERGENCY DEVICE SIMULATOR")
    print("=" * 75)

    print("Software Version : v1.0.0")
    print(f"Device ID        : {DEVICE_ID}")
    print(f"Device Address   : {DEVICE_ADDRESS}")
    print(f"Hub Address      : {HUB_ADDRESS}")
    print(f"Status Timeout   : {DEVICE_STATUS_TIMEOUT} seconds")
    print("Device Status    : ONLINE")

    print("=" * 75)


# ==============================================================================
# SECTION 6: MAIN DEVICE FUNCTION
# ==============================================================================

def main():

    device_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    try:

        device_socket.bind(DEVICE_ADDRESS)

        display_startup_information()

        while True:

            print("\nEMERGENCY DEVICE MENU")
            print("1. Generate emergency request")
            print("2. Exit")

            choice = input("\nSelect an option: ").strip()

            if choice == "1":

                send_emergency(device_socket)

            elif choice == "2":

                break

            else:

                print("Invalid option.")

    except KeyboardInterrupt:

        log_event(
            "SYSTEM",
            "Device termination requested."
        )

    except OSError as error:

        log_event("SOCKET_ERROR", str(error))

    finally:

        device_socket.close()

        log_event(
            "SYSTEM",
            "Emergency device offline."
        )


# ==============================================================================
# SECTION 7: PROGRAM ENTRY POINT
# ==============================================================================

if __name__ == "__main__":

    main()