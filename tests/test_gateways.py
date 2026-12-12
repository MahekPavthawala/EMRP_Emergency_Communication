"""
================================================================================
Project: Emergency Multi-Path Reliability Protocol (EMRP)
Module: test_gateways.py
Component: Communication Gateway Verification

Author: Mahekkumar Pavthawala
Current Version: v1.0.0
Development Status: IMPLEMENTED
Last Updated: 2026-12-12

Purpose:
    Verify emergency and heartbeat communication through
    each independent communication gateway.

Responsibilities:
    1. Generate emergency messages for each path.
    2. Verify matching emergency acknowledgments.
    3. Generate heartbeat messages for each path.
    4. Verify matching heartbeat acknowledgments.
    5. Measure gateway round-trip latency.
    6. Display consolidated test results.

Dependencies:
    - socket
    - time
    - protocols.config
    - protocols.emrp

Version History:
    v1.0.0 - Initial gateway verification module.

Testing Status:
    - Six functional gateway tests implemented.
    - All six tests passed in normal operation.
    - Normal operation regression testing passed.
    - Wi-Fi unavailability behavior verified.
    - Cellular and relay independence verified.
    - Matching acknowledgment validation verified.
    - Round-trip latency measurement verified.
    - ACK timeout detection verified.
    - Wireshark packet verification completed.
    - All 18 transaction outcomes matched expectations.

Known Limitations:
    - Requires monitoring server and gateways to be running.
    - Temporarily occupies the emergency hub port.
    - Tests normal gateway communication.
    - Failure scenarios are tested separately.

================================================================================
"""

import socket
import time

from protocols.config import (
    HUB_ADDRESS,
    GATEWAY_ADDRESSES,
    PATH_PRIORITY,
    BUFFER_SIZE,
    ACK_TIMEOUT,
    MSG_ACK,
    MSG_HEARTBEAT_ACK
)

from protocols.emrp import (
    create_emergency_message,
    create_heartbeat_message,
    encode_message,
    decode_message,
    validate_message
)


# ==============================================================================
# SECTION 1: TEST RESULT STORAGE
# ==============================================================================

test_results = []


# ==============================================================================
# SECTION 2: RECORD TEST RESULT
# ==============================================================================

def record_result(
    test_id,
    path_id,
    description,
    passed,
    elapsed_ms=None,
    details=""
):

    result = {
        "TEST_ID": test_id,
        "PATH_ID": path_id,
        "DESCRIPTION": description,
        "PASSED": passed,
        "RTT_MS": elapsed_ms,
        "DETAILS": details
    }

    test_results.append(result)

    status = "PASS" if passed else "FAIL"

    print(
        f"[{status}] {test_id} | "
        f"{path_id} | {description}"
    )

    if elapsed_ms is not None:

        print(f"       RTT: {elapsed_ms:.3f} ms")

    if details:

        print(f"       Details: {details}")


# ==============================================================================
# SECTION 3: EXECUTE GATEWAY TRANSACTION
# ==============================================================================

def test_transaction(
    test_socket,
    test_id,
    path_id,
    description,
    message,
    expected_type
):

    gateway_address = GATEWAY_ADDRESSES[path_id]

    start_time = time.perf_counter()

    deadline = time.monotonic() + ACK_TIMEOUT

    try:

        test_socket.sendto(
            encode_message(message),
            gateway_address
        )

        while True:

            remaining = deadline - time.monotonic()

            if remaining <= 0:

                raise socket.timeout(
                    "Acknowledgment deadline expired."
                )

            test_socket.settimeout(remaining)

            data, sender_address = (
                test_socket.recvfrom(65535)
            )

            if sender_address != gateway_address:
                continue

            if len(data) > BUFFER_SIZE:
                continue

            try:

                response = decode_message(data)

            except ValueError:

                continue

            if not validate_message(response):
                continue

            if response["MESSAGE_TYPE"] != expected_type:
                continue

            if response["MESSAGE_ID"] != message["MESSAGE_ID"]:
                continue

            if expected_type == MSG_HEARTBEAT_ACK:

                if response.get("PATH_ID") != path_id:
                    continue

            elapsed_ms = (
                time.perf_counter() - start_time
            ) * 1000

            record_result(
                test_id,
                path_id,
                description,
                True,
                elapsed_ms,
                "Matching acknowledgment received."
            )

            return

    except socket.timeout:

        record_result(
            test_id,
            path_id,
            description,
            False,
            details="Acknowledgment timeout."
        )

    except (OSError, ValueError) as error:

        record_result(
            test_id,
            path_id,
            description,
            False,
            details=str(error)
        )


# ==============================================================================
# SECTION 4: DISPLAY TEST SUMMARY
# ==============================================================================

def display_summary():

    total = len(test_results)

    passed = sum(
        result["PASSED"]
        for result in test_results
    )

    failed = total - passed

    print("\n" + "=" * 75)
    print("EMRP COMMUNICATION GATEWAY TEST SUMMARY")
    print("=" * 75)

    for result in test_results:

        status = (
            "PASS"
            if result["PASSED"]
            else "FAIL"
        )

        latency = (
            f"{result['RTT_MS']:.3f} ms"
            if result["RTT_MS"] is not None
            else "N/A"
        )

        print(
            f"{result['TEST_ID']:<10} "
            f"{result['PATH_ID']:<12} "
            f"{status:<8} "
            f"{latency}"
        )

    print("-" * 75)
    print(f"Total Tests  : {total}")
    print(f"Passed       : {passed}")
    print(f"Failed       : {failed}")

    if total:

        print(
            f"Success Rate : "
            f"{passed / total * 100:.2f}%"
        )

    print("=" * 75)

    return failed == 0 and total == 6


# ==============================================================================
# SECTION 5: MAIN TEST FUNCTION
# ==============================================================================

def main():

    test_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    try:

        test_socket.bind(HUB_ADDRESS)

        print("\n" + "=" * 75)
        print("EMRP COMMUNICATION GATEWAY VERIFICATION")
        print("=" * 75)

        print(f"Test Address: {HUB_ADDRESS}")

        for index, path_id in enumerate(
            PATH_PRIORITY,
            start=1
        ):

            print("\n" + "-" * 75)
            print(f"TESTING {path_id} GATEWAY")
            print("-" * 75)

            emergency = create_emergency_message(
                device_id="GW_TEST_DEVICE",
                path_id=path_id
            )

            test_transaction(
                test_socket,
                f"GW-{index:03d}",
                path_id,
                "Emergency forwarding",
                emergency,
                MSG_ACK
            )

            heartbeat = create_heartbeat_message(
                path_id=path_id
            )

            test_transaction(
                test_socket,
                f"GW-{index + 3:03d}",
                path_id,
                "Heartbeat forwarding",
                heartbeat,
                MSG_HEARTBEAT_ACK
            )

    except OSError as error:

        print(f"Test socket error: {error}")

        return 1

    finally:

        test_socket.close()

    return 0 if display_summary() else 1


# ==============================================================================
# SECTION 6: PROGRAM ENTRY POINT
# ==============================================================================

if __name__ == "__main__":

    raise SystemExit(main())