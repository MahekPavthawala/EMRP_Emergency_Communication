"""
================================================================================
Project: Emergency Multi-Path Reliability Protocol (EMRP)
Module: hub.py
Component: Emergency Communication Hub

Author: Mahekkumar Pavthawala
Current Version: v1.2.0
Development Status: POWER INTEGRATION - TESTING PENDING
Last Updated: 2026-12-13

Purpose:
    Coordinate reliable emergency communication between the emergency
    device and emergency monitoring server through multiple independent
    simulated communication gateways.

Responsibilities:
    1. Receive emergency requests from the emergency device.
    2. Decode and validate incoming EMRP messages.
    3. Select communication paths using the routing engine.
    4. Support single-path and static priority routing.
    5. Forward emergency messages through communication gateways.
    6. Validate acknowledgments from the selected gateway.
    7. Detect acknowledgment timeouts and socket errors.
    8. Automatically retransmit through alternative paths.
    9. Preserve original message identifiers and timestamps.
    10. Maintain transmission attempt numbers.
    11. Return final delivery status to the emergency device.
    12. Maintain path-specific communication statistics.
    13. Measure acknowledgment and delivery latency.
    14. Record experimental results in CSV format.
    15. Support graceful application shutdown.

Dependencies:
    - socket
    - time
    - json
    - argparse
    - csv
    - pathlib
    - protocols.config
    - protocols.emrp
    - emergency_hub.routing
    - emergency_hub.power_manager

Version History:
--------------------------------------------------------------------------------
Version     Date          Description
--------------------------------------------------------------------------------
v1.0.0      2026-12-12    Initial single-path communication hub.
                          Implemented direct server communication.
                          Implemented acknowledgment validation.
                          Implemented device delivery confirmation.
                          Verified Windows UDP socket error handling.

v1.1.0      2026-12-13    Integrated independent communication gateways.
                          Integrated routing engine.
                          Added command-line routing selection.
                          Added automatic static priority failover.
                          Added retransmission management.
                          Added path-specific statistics.
                          Added failover performance measurements.
                          Added CSV-based experimental logging.

v1.2.0      2026-12-13    Integrated simulated hub power monitoring.
                          Added power-aware transmission and status suppression.
                          Added separate power experiment CSV files.
--------------------------------------------------------------------------------

# TESTING STATUS
# ----------------------------------------------------------------
# [PASS] Single-path routing integration
# [PASS] Static-priority multi-path routing integration
# [PASS] Gateway-based emergency forwarding
# [PASS] Primary Wi-Fi path selection
# [PASS] Wi-Fi to cellular automatic failover
# [PASS] Wi-Fi to cellular to relay automatic failover
# [PASS] Acknowledgment timeout detection
# [PASS] Emergency message identity preservation
# [PASS] Sequential transmission attempt numbering
# [PASS] Delivery status communication
# [PASS] Emergency-level CSV result logging
# [PASS] Transmission-level CSV attempt logging
# [PASS] Scenario A comparative verification
# [PASS] Scenario B comparative verification
# [PASS] Scenario D comparative verification
# [PASS] Multi-path packet-level Wireshark verification
#
# Preliminary integration results:
#   Emergency transactions : 7
#   Transmission attempts  : 10
#   Confirmed deliveries   : 5
#   Expected unconfirmed   : 2
#   Expected outcomes      : 7/7
#
# Pending:
#   - v1.2.0 power integration verification
#   - Automated repeated experimental trials
#   - Periodic heartbeat-based path monitoring
#   - Persistent emergency message queuing
# ----------------------------------------------------------------

Known Limitations:
    - Communication paths use IPv4 loopback simulation.
    - Physical Wi-Fi, cellular and radio links are not implemented.
    - Emergency requests are processed sequentially.
    - Concurrent emergency request handling is not implemented.
    - Persistent emergency message queuing is not implemented.
    - Adaptive cost routing is not implemented.
    - Periodic heartbeat-based path monitoring is not implemented.
    - Power is sampled in software; battery endurance is not modeled.
    - Power transitions between samples may not be detected.
    - Diagnostic logging remains active during simulated power loss.
    - Authentication and encryption are not implemented.
    - Unconfirmed delivery does not necessarily indicate that the
      monitoring server failed to receive the emergency.

================================================================================
"""

import socket
import time
import json
import argparse
import csv

from pathlib import Path

from protocols.config import (
    HUB_ADDRESS,
    DEVICE_ADDRESS,
    BUFFER_SIZE,
    ACK_TIMEOUT,
    SOCKET_POLL_TIMEOUT,
    MAX_ATTEMPTS_PER_PATH,
    PATH_PRIORITY,
    ROUTING_SINGLE,
    ROUTING_STATIC,
    DEFAULT_ROUTING_MODE,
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

from emergency_hub.routing import RoutingEngine
from emergency_hub.power_manager import PowerManager


# ==============================================================================
# SECTION 1: GENERAL HUB CONFIGURATION
# ==============================================================================

SOFTWARE_VERSION = "v1.2.0"

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RESULTS_DIRECTORY = PROJECT_ROOT / "results" / "logs"

DEFAULT_RESULTS_FILE = (
    RESULTS_DIRECTORY / "hub_power_experiment_results.csv"
)

DEFAULT_ATTEMPTS_FILE = (
    RESULTS_DIRECTORY / "hub_power_transmission_attempts.csv"
)


# ==============================================================================
# SECTION 2: HUB STATISTICS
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
    "TRANSMISSION_ERRORS": 0,
    "LOGGING_ERRORS": 0,

    "WIFI_ATTEMPTS": 0,
    "CELLULAR_ATTEMPTS": 0,
    "RELAY_ATTEMPTS": 0,

    "WIFI_DELIVERIES": 0,
    "CELLULAR_DELIVERIES": 0,
    "RELAY_DELIVERIES": 0,

    "RETRANSMISSIONS": 0,
    "FAILOVER_EVENTS": 0,
    "SUCCESSFUL_FAILOVERS": 0,
    "EXHAUSTED_PATHS": 0,

    "POWER_TRANSITIONS": 0,
    "POWER_BLOCKED_REQUESTS": 0,
    "POWER_ABORTED_REQUESTS": 0,
    "POWER_CONFIG_ERRORS": 0,
    "STATUS_SUPPRESSED_POWER": 0,
    "TOTAL_DELIVERY_LATENCY_MS": 0.0
}


# ==============================================================================
# SECTION 3: CSV EXPERIMENTAL LOGGING CONFIGURATION
# ==============================================================================

RESULT_FIELDS = [
    "TIMESTAMP",
    "SCENARIO",
    "ROUTING_MODE",
    "DEVICE_ID",
    "MESSAGE_ID",
    "STATUS",
    "DELIVERED",
    "SUCCESSFUL_PATH",
    "ATTEMPTS",
    "RETRANSMISSIONS",
    "FAILOVER_EVENTS",
    "ACK_TIMEOUTS",
    "DELIVERY_LATENCY_MS",
    "COMPLETION_TIME_MS",
    "FAILOVER_RECOVERY_MS",
    "FINAL_REASON",
    "MAINS_AVAILABLE",
    "HUB_BACKUP_AVAILABLE",
    "HUB_POWER_SOURCE",
    "FINAL_POWER_SOURCE",
    "STATUS_SENT"
]

ATTEMPT_FIELDS = [
    "TIMESTAMP",
    "SCENARIO",
    "ROUTING_MODE",
    "MESSAGE_ID",
    "ATTEMPT_NUMBER",
    "PATH_ID",
    "GATEWAY_IP",
    "GATEWAY_PORT",
    "OUTCOME",
    "REASON",
    "ATTEMPT_LATENCY_MS",
    "HUB_POWER_SOURCE"
]


# ==============================================================================
# SECTION 4: EVENT LOGGING
# ==============================================================================

def log_event(event_type, description):

    print(
        f"[{generate_timestamp()}] "
        f"[{event_type}] {description}",
        flush=True
    )


# ==============================================================================
# SECTION 5: CSV RECORD WRITING
# ==============================================================================

power_manager = PowerManager()
_last_power_state = None


def read_power_state():
    """Sample the simulated supply; fail closed on invalid configuration."""
    global _last_power_state
    try:
        state = power_manager.get_power_state()
    except (OSError, ValueError) as error:
        statistics["POWER_CONFIG_ERRORS"] += 1
        state = {"MAINS_AVAILABLE": None, "HUB_BACKUP_AVAILABLE": None,
                 "HUB_OPERATIONAL": False, "POWER_SOURCE": "UNKNOWN"}
        if state != _last_power_state:
            log_event("POWER_CONFIGURATION_ERROR", str(error))
    if state != _last_power_state:
        if _last_power_state is not None:
            statistics["POWER_TRANSITIONS"] += 1
        log_event("POWER_STATE", str(state))
        _last_power_state = state
    return state


def power_failure_reason(state):
    return "POWER_CONFIG_ERROR" if state["POWER_SOURCE"] == "UNKNOWN" else "HUB_POWER_LOSS"


def write_csv_record(file_path, fieldnames, record):

    try:

        file_path = Path(file_path)

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        write_header = (
            not file_path.exists()
            or file_path.stat().st_size == 0
        )

        if not write_header:
            with file_path.open(newline="", encoding="utf-8") as existing:
                if next(csv.reader(existing), None) != fieldnames:
                    raise ValueError(f"CSV schema mismatch: {file_path}")

        with file_path.open(
            mode="a",
            newline="",
            encoding="utf-8"
        ) as csv_file:

            writer = csv.DictWriter(
                csv_file,
                fieldnames=fieldnames
            )

            if write_header:

                writer.writeheader()

            writer.writerow(record)

    except (OSError, ValueError) as error:

        statistics["LOGGING_ERRORS"] += 1

        log_event(
            "CSV_LOGGING_ERROR",
            str(error)
        )


# ==============================================================================
# SECTION 6: WAIT FOR GATEWAY ACKNOWLEDGMENT
# ==============================================================================

def wait_for_ack(
    hub_socket,
    message_id,
    expected_gateway
):

    # Use a monotonic clock to prevent system clock adjustments
    # from affecting acknowledgment deadlines.

    deadline = time.monotonic() + ACK_TIMEOUT

    while time.monotonic() < deadline:

        state = read_power_state()
        if not state["HUB_OPERATIONAL"]:
            return None, power_failure_reason(state)

        remaining_time = (
            deadline - time.monotonic()
        )

        if remaining_time <= 0:

            break

        hub_socket.settimeout(
            min(
                SOCKET_POLL_TIMEOUT,
                remaining_time
            )
        )

        try:

            data, sender_address = (
                hub_socket.recvfrom(65535)
            )

        except socket.timeout:

            continue

        except OSError as error:

            statistics["TRANSMISSION_ERRORS"] += 1

            log_event(
                "SOCKET_ERROR",
                str(error)
            )

            return None, "SOCKET_ERROR"

        statistics["TOTAL_PACKETS"] += 1

        # Accept an acknowledgment only from the gateway
        # selected for the current transmission attempt.

        if sender_address != expected_gateway:

            statistics["IGNORED_PACKETS"] += 1

            log_event(
                "UNEXPECTED_SOURCE",
                f"Expected: {expected_gateway} | "
                f"Received: {sender_address}"
            )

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

        # Reject acknowledgments belonging to other requests.

        if message["MESSAGE_ID"] != message_id:

            statistics["IGNORED_PACKETS"] += 1

            log_event(
                "ACK_ID_MISMATCH",
                f"Expected: {message_id} | "
                f"Received: {message['MESSAGE_ID']}"
            )

            continue

        if message.get("STATUS") != "ACCEPTED":

            statistics["IGNORED_PACKETS"] += 1

            continue

        state = read_power_state()
        if not state["HUB_OPERATIONAL"]:
            return None, power_failure_reason(state)
        return message, "ACK_RECEIVED"

    statistics["ACK_TIMEOUTS"] += 1

    return None, "ACK_TIMEOUT"


# ==============================================================================
# SECTION 7: SEND FINAL STATUS TO EMERGENCY DEVICE
# ==============================================================================

def send_status(
    hub_socket,
    message_id,
    status,
    device_address
):

    if not read_power_state()["HUB_OPERATIONAL"]:
        statistics["STATUS_SUPPRESSED_POWER"] += 1
        log_event("STATUS_SUPPRESSED_POWER", message_id)
        return False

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

        return True

    except (OSError, ValueError) as error:

        statistics["TRANSMISSION_ERRORS"] += 1

        log_event(
            "STATUS_ERROR",
            str(error)
        )
        return False


# ==============================================================================
# SECTION 8: EXECUTE INDIVIDUAL TRANSMISSION ATTEMPT
# ==============================================================================

def execute_transmission_attempt(
    hub_socket,
    routing_engine,
    original_message,
    path_id,
    attempt_number
):

    message_id = original_message["MESSAGE_ID"]

    gateway_address = (
        routing_engine.get_gateway_address(
            path_id
        )
    )

    outgoing_message = (
        routing_engine.prepare_attempt(
            original_message,
            path_id,
            attempt_number
        )
    )

    statistics["TRANSMISSION_ATTEMPTS"] += 1

    statistics[f"{path_id}_ATTEMPTS"] += 1

    if attempt_number > 1:

        statistics["RETRANSMISSIONS"] += 1

    log_event(
        "PATH_SELECTED",
        f"Message ID: {message_id} | "
        f"Path: {path_id} | "
        f"Attempt: {attempt_number}"
    )

    log_event(
        "GATEWAY_SELECTED",
        str(gateway_address)
    )

    acknowledgment = None

    reason = "TRANSMISSION_ERROR"

    start_time = time.perf_counter()

    try:

        state = read_power_state()
        if not state["HUB_OPERATIONAL"]:
            return {"ACKNOWLEDGMENT": None, "REASON": power_failure_reason(state),
                    "PATH_ID": path_id, "GATEWAY_ADDRESS": gateway_address,
                    "ATTEMPT_NUMBER": attempt_number,
                    "ELAPSED_MS": (time.perf_counter() - start_time) * 1000}
        hub_socket.sendto(
            encode_message(outgoing_message),
            gateway_address
        )

        log_event(
            "EMERGENCY_FORWARDED",
            f"{message_id} | "
            f"{path_id} | "
            f"Attempt {attempt_number}"
        )

        log_event(
            "WAITING_ACK",
            f"Path: {path_id} | "
            f"Timeout: {ACK_TIMEOUT} seconds"
        )

        acknowledgment, reason = wait_for_ack(
            hub_socket,
            message_id,
            gateway_address
        )

    except (OSError, ValueError) as error:

        statistics["TRANSMISSION_ERRORS"] += 1

        reason = "TRANSMISSION_ERROR"

        log_event(
            "TRANSMISSION_ERROR",
            str(error)
        )

    elapsed_ms = (
        time.perf_counter() - start_time
    ) * 1000

    if acknowledgment is not None:

        statistics["ACK_RECEIVED"] += 1

        log_event(
            "ACK_RECEIVED",
            f"{message_id} | "
            f"{path_id} | "
            f"Attempt {attempt_number}"
        )

        log_event(
            "ACK_LATENCY",
            f"{path_id} | {elapsed_ms:.3f} ms"
        )

    else:

        log_event(
            reason,
            f"{message_id} | "
            f"{path_id} | "
            f"Attempt {attempt_number} | "
            f"{elapsed_ms:.3f} ms"
        )

    return {
        "ACKNOWLEDGMENT": acknowledgment,
        "REASON": reason,
        "PATH_ID": path_id,
        "GATEWAY_ADDRESS": gateway_address,
        "ATTEMPT_NUMBER": attempt_number,
        "ELAPSED_MS": elapsed_ms
    }


# ==============================================================================
# SECTION 9: PROCESS EMERGENCY REQUEST
# ==============================================================================

def process_emergency(
    message,
    device_address,
    hub_socket,
    routing_engine,
    scenario,
    results_file,
    attempts_file
):

    statistics["VALID_EMERGENCIES"] += 1

    message_id = message["MESSAGE_ID"]

    device_id = message["DEVICE_ID"]

    emergency_start_time = time.perf_counter()
    initial_power = read_power_state()
    power_abort = False

    print("\n" + "=" * 75)
    print("EMERGENCY REQUEST RECEIVED BY HUB")
    print("=" * 75)

    print(json.dumps(message, indent=4))

    candidate_paths = (
        routing_engine.get_candidate_paths()
    )

    log_event(
        "ROUTING_MODE",
        routing_engine.routing_mode
    )

    log_event(
        "CANDIDATE_PATHS",
        " -> ".join(candidate_paths)
    )

    # Initialize emergency-specific performance variables.

    attempt_number = 0

    emergency_failovers = 0

    emergency_timeouts = 0

    first_failure_time = None

    successful_path = None

    acknowledgment = None

    final_reason = "NO_ACK_RECEIVED"

    previous_path = None

    attempt_records = []

    # --------------------------------------------------------------------------
    # Attempt each candidate path according to the routing policy.
    # --------------------------------------------------------------------------

    for path_id in candidate_paths:

        state = read_power_state()
        if not initial_power["HUB_OPERATIONAL"] or not state["HUB_OPERATIONAL"]:
            final_reason = power_failure_reason(initial_power if not initial_power["HUB_OPERATIONAL"] else state)
            power_abort = True
            break

        # A failover occurs when communication moves from
        # one attempted path to another path.

        if previous_path is not None:

            if previous_path != path_id:

                statistics["FAILOVER_EVENTS"] += 1

                emergency_failovers += 1

                log_event(
                    "FAILOVER",
                    f"{message_id} | "
                    f"{previous_path} -> {path_id}"
                )

        for path_attempt in range(
            MAX_ATTEMPTS_PER_PATH
        ):

            attempt_power = read_power_state()
            if not attempt_power["HUB_OPERATIONAL"]:
                final_reason = power_failure_reason(attempt_power)
                power_abort = True
                break

            attempt_number += 1

            attempt_result = (
                execute_transmission_attempt(
                    hub_socket,
                    routing_engine,
                    message,
                    path_id,
                    attempt_number
                )
            )

            attempt_finished_time = time.perf_counter()

            acknowledgment = (
                attempt_result["ACKNOWLEDGMENT"]
            )

            final_reason = (
                attempt_result["REASON"]
            )

            gateway_address = (
                attempt_result["GATEWAY_ADDRESS"]
            )

            attempt_latency = (
                attempt_result["ELAPSED_MS"]
            )

            # Count timeouts for this particular emergency.

            if final_reason == "ACK_TIMEOUT":

                emergency_timeouts += 1

            # Prepare a detailed transmission attempt record.

            attempt_records.append({
                "TIMESTAMP": generate_timestamp(),
                "SCENARIO": scenario,
                "ROUTING_MODE": (
                    routing_engine.routing_mode
                ),
                "MESSAGE_ID": message_id,
                "ATTEMPT_NUMBER": attempt_number,
                "PATH_ID": path_id,
                "GATEWAY_IP": gateway_address[0],
                "GATEWAY_PORT": gateway_address[1],
                "OUTCOME": (
                    "ACK_RECEIVED"
                    if acknowledgment is not None
                    else "UNCONFIRMED"
                ),
                "REASON": final_reason,
                "HUB_POWER_SOURCE": attempt_power["POWER_SOURCE"],
                "ATTEMPT_LATENCY_MS": (
                    round(attempt_latency, 3)
                )
            })

            if final_reason in ("HUB_POWER_LOSS", "POWER_CONFIG_ERROR"):
                power_abort = True
                break

            # Stop retransmitting immediately after a valid ACK.

            if acknowledgment is not None:

                successful_path = path_id

                break

            # Record when the first unsuccessful attempt
            # was detected.

            if first_failure_time is None:

                first_failure_time = (
                    attempt_finished_time
                )

        if acknowledgment is not None or power_abort:

            break

        previous_path = path_id

    # --------------------------------------------------------------------------
    # Determine the final emergency delivery outcome.
    # --------------------------------------------------------------------------

    completion_time = time.perf_counter()

    completion_time_ms = (
        completion_time - emergency_start_time
    ) * 1000

    delivery_latency_ms = None

    failover_recovery_ms = None

    if acknowledgment is not None:

        status = "DELIVERED"

        statistics["DELIVERED_EMERGENCIES"] += 1

        statistics[
            f"{successful_path}_DELIVERIES"
        ] += 1

        delivery_latency_ms = completion_time_ms

        statistics[
            "TOTAL_DELIVERY_LATENCY_MS"
        ] += delivery_latency_ms

        if emergency_failovers > 0:

            statistics["SUCCESSFUL_FAILOVERS"] += 1

            if first_failure_time is not None:

                failover_recovery_ms = (
                    completion_time
                    - first_failure_time
                ) * 1000

        log_event(
            "EMERGENCY_DELIVERED",
            f"{message_id} | "
            f"Path: {successful_path} | "
            f"Attempts: {attempt_number}"
        )

    else:

        status = "UNCONFIRMED"

        statistics["UNCONFIRMED_EMERGENCIES"] += 1

        if power_abort:
            statistics["POWER_BLOCKED_REQUESTS" if attempt_number == 0 else "POWER_ABORTED_REQUESTS"] += 1
        else:
            statistics["EXHAUSTED_PATHS"] += 1

        log_event(
            "POWER_ABORT" if power_abort else "PATHS_EXHAUSTED",
            f"{message_id} | "
            f"Attempts: {attempt_number}"
        )

        log_event(
            "DELIVERY_UNCONFIRMED",
            f"No valid acknowledgment received: "
            f"{message_id}"
        )

    # --------------------------------------------------------------------------
    # Return the final status before performing disk logging.
    # --------------------------------------------------------------------------

    final_power = read_power_state()
    if power_abort:
        statistics["STATUS_SUPPRESSED_POWER"] += 1
        status_sent = False
        log_event("STATUS_SUPPRESSED_POWER", message_id)
    else:
        status_sent = send_status(
        hub_socket,
        message_id,
        status,
        device_address
    )

    hub_socket.settimeout(
        SOCKET_POLL_TIMEOUT
    )

    # --------------------------------------------------------------------------
    # Prepare experimental results.
    # --------------------------------------------------------------------------

    retransmissions = max(
        0,
        attempt_number - 1
    )

    result = {
        "TIMESTAMP": generate_timestamp(),
        "SCENARIO": scenario,
        "ROUTING_MODE": (
            routing_engine.routing_mode
        ),
        "DEVICE_ID": device_id,
        "MESSAGE_ID": message_id,
        "STATUS": status,
        "DELIVERED": int(
            status == "DELIVERED"
        ),
        "SUCCESSFUL_PATH": (
            successful_path
            if successful_path is not None
            else "NONE"
        ),
        "ATTEMPTS": attempt_number,
        "RETRANSMISSIONS": retransmissions,
        "FAILOVER_EVENTS": emergency_failovers,
        "ACK_TIMEOUTS": emergency_timeouts,
        "DELIVERY_LATENCY_MS": (
            round(delivery_latency_ms, 3)
            if delivery_latency_ms is not None
            else ""
        ),
        "COMPLETION_TIME_MS": (
            round(completion_time_ms, 3)
        ),
        "FAILOVER_RECOVERY_MS": (
            round(failover_recovery_ms, 3)
            if failover_recovery_ms is not None
            else ""
        ),
        "FINAL_REASON": final_reason,
        "MAINS_AVAILABLE": initial_power["MAINS_AVAILABLE"],
        "HUB_BACKUP_AVAILABLE": initial_power["HUB_BACKUP_AVAILABLE"],
        "HUB_POWER_SOURCE": initial_power["POWER_SOURCE"],
        "FINAL_POWER_SOURCE": final_power["POWER_SOURCE"],
        "STATUS_SENT": int(status_sent)
    }

    # Write attempt-level records after the emergency
    # transaction to avoid introducing disk logging delays
    # between communication attempts.

    for attempt_record in attempt_records:

        write_csv_record(
            attempts_file,
            ATTEMPT_FIELDS,
            attempt_record
        )

    write_csv_record(
        results_file,
        RESULT_FIELDS,
        result
    )

    display_emergency_result(result)


# ==============================================================================
# SECTION 10: DISPLAY INDIVIDUAL EMERGENCY RESULT
# ==============================================================================

def display_emergency_result(result):

    print("\n" + "=" * 75)
    print("EMRP EMERGENCY TRANSACTION RESULT")
    print("=" * 75)

    print(
        f"Message ID        : "
        f"{result['MESSAGE_ID']}"
    )

    print(
        f"Scenario          : "
        f"{result['SCENARIO']}"
    )

    print(
        f"Routing Mode      : "
        f"{result['ROUTING_MODE']}"
    )

    print(
        f"Delivery Status   : "
        f"{result['STATUS']}"
    )

    print(
        f"Successful Path   : "
        f"{result['SUCCESSFUL_PATH']}"
    )

    print(
        f"Total Attempts    : "
        f"{result['ATTEMPTS']}"
    )

    print(
        f"Retransmissions   : "
        f"{result['RETRANSMISSIONS']}"
    )

    print(
        f"Failover Events   : "
        f"{result['FAILOVER_EVENTS']}"
    )

    print(
        f"ACK Timeouts      : "
        f"{result['ACK_TIMEOUTS']}"
    )

    if result["DELIVERY_LATENCY_MS"] != "":

        print(
            f"Delivery Latency  : "
            f"{result['DELIVERY_LATENCY_MS']:.3f} ms"
        )

    else:

        print(
            "Delivery Latency  : N/A"
        )

    print(
        f"Completion Time   : "
        f"{result['COMPLETION_TIME_MS']:.3f} ms"
    )

    if result["FAILOVER_RECOVERY_MS"] != "":

        print(
            f"Failover Recovery : "
            f"{result['FAILOVER_RECOVERY_MS']:.3f} ms"
        )

    else:

        print(
            "Failover Recovery : N/A"
        )

    print(
        f"Final Reason      : "
        f"{result['FINAL_REASON']}"
    )

    print(f"Hub Power Source  : {result['HUB_POWER_SOURCE']}")
    print(f"Final Power Source: {result['FINAL_POWER_SOURCE']}")
    print(f"Status Sent       : {result['STATUS_SENT']}")
    print("=" * 75)


# ==============================================================================
# SECTION 11: DISPLAY HUB STATISTICS
# ==============================================================================

def display_statistics():

    print("\n" + "=" * 75)
    print("EMRP COMMUNICATION HUB STATISTICS")
    print("=" * 75)

    for key, value in statistics.items():

        if isinstance(value, float):

            print(
                f"{key:<35}: {value:.3f}"
            )

        else:

            print(
                f"{key:<35}: {value}"
            )

    total_emergencies = (
        statistics["VALID_EMERGENCIES"]
    )

    delivered_emergencies = (
        statistics["DELIVERED_EMERGENCIES"]
    )

    print("-" * 75)

    if total_emergencies > 0:

        delivery_success_rate = (
            delivered_emergencies
            / total_emergencies
        ) * 100

        average_attempts = (
            statistics["TRANSMISSION_ATTEMPTS"]
            / total_emergencies
        )

        print(
            f"{'DELIVERY_SUCCESS_RATE':<35}: "
            f"{delivery_success_rate:.2f}%"
        )

        print(
            f"{'AVERAGE_ATTEMPTS':<35}: "
            f"{average_attempts:.3f}"
        )

    else:

        print(
            f"{'DELIVERY_SUCCESS_RATE':<35}: N/A"
        )

        print(
            f"{'AVERAGE_ATTEMPTS':<35}: N/A"
        )

    if delivered_emergencies > 0:

        average_delivery_latency = (
            statistics[
                "TOTAL_DELIVERY_LATENCY_MS"
            ]
            / delivered_emergencies
        )

        print(
            f"{'AVERAGE_DELIVERY_LATENCY_MS':<35}: "
            f"{average_delivery_latency:.3f}"
        )

    else:

        print(
            f"{'AVERAGE_DELIVERY_LATENCY_MS':<35}: N/A"
        )

    print("=" * 75)


# ==============================================================================
# SECTION 12: DISPLAY STARTUP INFORMATION
# ==============================================================================

def display_startup_information(
    routing_engine,
    scenario,
    results_file,
    attempts_file
):

    routing_information = (
        routing_engine.get_routing_information()
    )

    print("\n" + "=" * 75)
    print("EMRP EMERGENCY COMMUNICATION HUB")
    print("=" * 75)

    print(
        f"Software Version : {SOFTWARE_VERSION}"
    )

    print(
        f"Routing Mode     : "
        f"{routing_information['ROUTING_MODE']}"
    )

    print(
        f"Scenario         : {scenario}"
    )

    print(
        f"Hub Address      : {HUB_ADDRESS}"
    )

    print(
        f"Device Address   : {DEVICE_ADDRESS}"
    )

    print(
        f"ACK Timeout      : "
        f"{ACK_TIMEOUT} seconds"
    )

    print(
        f"Attempts/Path    : "
        f"{MAX_ATTEMPTS_PER_PATH}"
    )

    print(
        f"Maximum Attempts : "
        f"{len(routing_engine.get_candidate_paths()) * MAX_ATTEMPTS_PER_PATH}"
    )

    print("-" * 75)
    print("Communication Gateway Candidates:")

    for path_id in (
        routing_engine.get_candidate_paths()
    ):

        gateway_address = (
            routing_engine.get_gateway_address(
                path_id
            )
        )

        print(
            f"  {path_id:<12}: {gateway_address}"
        )

    print("-" * 75)

    print(
        f"Results File     : {results_file}"
    )

    print(
        f"Attempts File    : {attempts_file}"
    )

    state = read_power_state()
    print(f"Power Source     : {state['POWER_SOURCE']}")
    print(f"Hub Status       : {'ONLINE' if state['HUB_OPERATIONAL'] else 'POWER UNAVAILABLE'}")

    print("-" * 75)
    print("Waiting for emergency requests...")
    print("Press Ctrl+C to terminate the hub.")
    print("=" * 75)


# ==============================================================================
# SECTION 13: MAIN HUB FUNCTION
# ==============================================================================

def main():

    parser = argparse.ArgumentParser(
        description=(
            "EMRP Emergency Communication Hub"
        )
    )

    parser.add_argument(
        "--mode",
        choices=[
            ROUTING_SINGLE,
            ROUTING_STATIC
        ],
        default=DEFAULT_ROUTING_MODE,
        help="Communication routing mode."
    )

    parser.add_argument(
        "--scenario",
        default="MANUAL",
        help="Experimental scenario identifier."
    )

    parser.add_argument(
        "--results-file",
        type=Path,
        default=DEFAULT_RESULTS_FILE,
        help="Emergency transaction results CSV."
    )

    parser.add_argument(
        "--attempts-file",
        type=Path,
        default=DEFAULT_ATTEMPTS_FILE,
        help="Transmission attempt results CSV."
    )

    arguments = parser.parse_args()

    routing_engine = RoutingEngine(
        arguments.mode
    )

    if MAX_ATTEMPTS_PER_PATH < 1:

        parser.error(
            "MAX_ATTEMPTS_PER_PATH must be positive."
        )

    if (
        arguments.results_file.resolve()
        == arguments.attempts_file.resolve()
    ):

        parser.error(
            "Results and attempts files must be different."
        )

    hub_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    exit_code = 0

    try:

        hub_socket.bind(HUB_ADDRESS)

        hub_socket.settimeout(
            SOCKET_POLL_TIMEOUT
        )

        display_startup_information(
            routing_engine,
            arguments.scenario,
            arguments.results_file,
            arguments.attempts_file
        )

        while True:

            read_power_state()

            try:

                data, sender_address = (
                    hub_socket.recvfrom(65535)
                )

            except socket.timeout:

                continue

            except ConnectionResetError as error:

                # Windows may report an ICMP port-unreachable
                # response as a UDP connection reset.

                statistics[
                    "TRANSMISSION_ERRORS"
                ] += 1

                log_event(
                    "SOCKET_ERROR",
                    str(error)
                )

                continue

            statistics["TOTAL_PACKETS"] += 1

            # Accept emergency requests only from the
            # registered emergency device endpoint.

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

                log_event(
                    "DECODE_ERROR",
                    str(error)
                )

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
                hub_socket,
                routing_engine,
                arguments.scenario,
                arguments.results_file,
                arguments.attempts_file
            )

    except KeyboardInterrupt:

        log_event(
            "SYSTEM",
            "Hub termination requested."
        )

    except OSError as error:

        statistics["TRANSMISSION_ERRORS"] += 1

        log_event(
            "SOCKET_ERROR",
            str(error)
        )

        exit_code = 1

    finally:

        hub_socket.close()

        display_statistics()

        log_event(
            "SYSTEM",
            "Emergency communication hub offline."
        )

    return exit_code


# ==============================================================================
# SECTION 14: PROGRAM ENTRY POINT
# ==============================================================================

if __name__ == "__main__":

    raise SystemExit(main())