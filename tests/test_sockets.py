"""
================================================================================
Project: Emergency Multi-Path Reliability Protocol (EMRP)
Module: test_sockets.py
Component: UDP Network Diagnostic and Connectivity Testing

Author: Mahekkumar Pavthawala
Current Version: v1.0.0
Development Status: UNIT TESTED
Last Updated: 2026-12-05

Purpose:
    Verify the availability and functionality of the UDP sockets
    required by the EMRP emergency communication system.

Responsibilities:
    1. Verify Python UDP socket functionality.
    2. Verify availability of all assigned UDP ports.
    3. Identify socket-binding and permission errors.
    4. Verify UDP message transmission.
    5. Verify UDP acknowledgment reception.
    6. Release all diagnostic sockets after testing.

Dependencies:
    - socket

Version History:
--------------------------------------------------------------------------------
Version     Date          Description
--------------------------------------------------------------------------------
v1.0.0      2026-11-28    Initial UDP socket diagnostic implementation.
                          Added port availability verification.
                          Added two-way UDP communication testing.
                          Added acknowledgment verification.
                          Added socket cleanup and diagnostic reporting.
--------------------------------------------------------------------------------

Test History:
--------------------------------------------------------------------------------
Test ID: NET-001
Test Date: 2026-12-05
Test Environment: Windows / Python / IPv4 Loopback

Test Results:
    Monitoring Server Port (25001) : PASS
    Emergency Hub Port     (25002) : PASS
    Wi-Fi Gateway Port     (25011) : PASS
    Cellular Gateway Port  (25012) : PASS
    Relay Gateway Port     (25013) : PASS
    Emergency Device Port  (25020) : PASS

    UDP Message Transmission       : PASS
    UDP Message Reception          : PASS
    UDP Acknowledgment             : PASS
    Socket Cleanup                 : PASS

    Total Port Tests               : 6
    Passed Port Tests              : 6
    Failed Port Tests              : 0

Overall Test Result: PASS

Observations:
    All six assigned UDP ports were available.
    Successful two-way UDP communication was established
    between the simulated emergency hub and monitoring server.

    The previously encountered socket-binding permission error
    was not observed using the current port configuration.
--------------------------------------------------------------------------------

Known Limitations:
    - Testing is restricted to local loopback communication.
    - Independent network paths have not been tested.
    - Network failure scenarios have not been tested.
    - GNS3 connectivity has not been tested.

================================================================================
"""

import socket

# ----------------------------------------------------------
# SECTION 1: NETWORK CONFIGURATION
# ----------------------------------------------------------

# Loopback IP address for local communication.
HOST = "127.0.0.1"

# UDP port assignments for each system component.
PORTS = {
    "Monitoring Server": 25001,
    "Emergency Hub": 25002,
    "Wi-Fi Gateway": 25011,
    "Cellular Gateway": 25012,
    "Relay Gateway": 25013,
    "Emergency Device": 25020
}

# Dictionary for storing successfully created sockets.
active_sockets = {}

# Counter for failed port tests.
failed_tests = 0


# ----------------------------------------------------------
# SECTION 2: DISPLAY TEST INFORMATION
# ----------------------------------------------------------

print("=" * 65)
print("EMRP SYSTEM - NETWORK DIAGNOSTIC TEST")
print("=" * 65)

print(f"Testing IP address: {HOST}")
print(f"Number of ports: {len(PORTS)}")
print()


# ----------------------------------------------------------
# SECTION 3: UDP PORT AVAILABILITY TEST
# ----------------------------------------------------------

try:

    for component, port in PORTS.items():

        # Create an IPv4 UDP socket.
        test_socket = socket.socket(
            socket.AF_INET,
            socket.SOCK_DGRAM
        )

        try:

            # Bind the socket to its assigned IP and port.
            test_socket.bind((HOST, port))

            # Prevent indefinite waiting during reception.
            test_socket.settimeout(2.0)

            # Store the socket for subsequent testing.
            active_sockets[component] = test_socket

            print(
                f"[PASS] {component:<22} "
                f"{HOST}:{port}"
            )

        except OSError as error:

            failed_tests += 1

            print(
                f"[FAIL] {component:<22} "
                f"{HOST}:{port}"
            )

            print(f"       Error: {error}")

            test_socket.close()


    # ------------------------------------------------------
    # SECTION 4: UDP TRANSMISSION AND RECEPTION TEST
    # ------------------------------------------------------

    print()
    print("=" * 65)
    print("UDP MESSAGE TRANSMISSION TEST")
    print("=" * 65)

    # Only perform the communication test if both the
    # monitoring server and emergency hub ports are available.

    if (
        "Monitoring Server" in active_sockets
        and "Emergency Hub" in active_sockets
    ):

        server_socket = active_sockets["Monitoring Server"]
        hub_socket = active_sockets["Emergency Hub"]

        # Temporary diagnostic message.
        test_message = b"EMRP_NETWORK_TEST"

        try:

            # Hub transmits a UDP datagram to the server.
            hub_socket.sendto(
                test_message,
                (HOST, PORTS["Monitoring Server"])
            )

            print("[HUB] Test message transmitted.")

            # Server receives the UDP datagram.
            received_data, sender_address = (
                server_socket.recvfrom(4096)
            )

            print(
                f"[SERVER] Message received: "
                f"{received_data.decode('utf-8')}"
            )

            print(f"[SERVER] Sender: {sender_address}")

            # Verify the received message.
            if received_data != test_message:
                raise ValueError("Received message mismatch.")

            # Server sends an acknowledgment to the hub.
            server_socket.sendto(
                b"EMRP_TEST_ACK",
                sender_address
            )

            print("[SERVER] Acknowledgment transmitted.")

            # Hub receives the acknowledgment.
            ack_data, ack_address = hub_socket.recvfrom(4096)

            print(
                f"[HUB] Acknowledgment received: "
                f"{ack_data.decode('utf-8')}"
            )

            # Verify acknowledgment content and source.
            expected_address = (
                HOST,
                PORTS["Monitoring Server"]
            )

            if (
                ack_data == b"EMRP_TEST_ACK"
                and ack_address == expected_address
            ):
                print("[PASS] Two-way UDP communication.")
            else:
                print("[FAIL] Invalid acknowledgment.")

        except (OSError, ValueError) as error:

            print(f"[FAIL] UDP communication test: {error}")

    else:

        print("[SKIPPED] Required UDP ports are unavailable.")


# ----------------------------------------------------------
# SECTION 5: SOCKET CLEANUP
# ----------------------------------------------------------

finally:

    # Close all successfully created sockets.
    for test_socket in active_sockets.values():

        test_socket.close()

    print()
    print("[SYSTEM] All diagnostic sockets closed.")


# ----------------------------------------------------------
# SECTION 6: FINAL PORT TEST SUMMARY
# ----------------------------------------------------------

print()
print("=" * 65)
print("NETWORK DIAGNOSTIC SUMMARY")
print("=" * 65)

print(f"Total port tests : {len(PORTS)}")
print(f"Passed           : {len(PORTS) - failed_tests}")
print(f"Failed           : {failed_tests}")

if failed_tests == 0:

    print("[PASS] All assigned UDP ports are available.")

else:

    print("[FAIL] Network configuration requires attention.")

print("=" * 65)