"""
================================================================================
Project: Emergency Multi-Path Reliability Protocol (EMRP)
Module: config.py
Component: Centralized System Configuration

Author: Mahekkumar Pavthawala
Current Version: v1.3.0
Development Status: INTEGRATED TESTED
Last Updated: 2026-12-05

Purpose:
    Provide centralized configuration parameters for the entire EMRP system.

Responsibilities:
    1. Define system IP addresses and UDP port assignments.
    2. Define communication gateway addresses.
    3. Define EMRP protocol version and buffer size.
    4. Define acknowledgment and heartbeat timing parameters.
    5. Define communication path identifiers and static priorities.
    6. Define supported EMRP message types.
    7. Define emergency message priority levels.
    8. Define supported routing modes.

Dependencies:
    - No external Python libraries.

Version History:
--------------------------------------------------------------------------------
Version     Date          Description
--------------------------------------------------------------------------------
v1.0.0      2026-11-27    Initial centralized configuration.
                          Defined system IP addresses, UDP ports,
                          protocol parameters and component addresses.

v1.1.0      2026-11-30    Added heartbeat-related configuration.
                          Defined acknowledgment timeout and heartbeat
                          intervals for communication monitoring.

v1.2.0      2026-12-05    Extended configuration for multipath communication.
                          Defined Wi-Fi, cellular and relay gateway addresses.
                          Added static path priorities and routing mode
                          identifiers for single-path, static multipath
                          and adaptive multipath communication.
                          Defined queue retry configuration.
v1.3.0      2026-12-05    Added configurable socket polling timeout.
                          Introduced periodic socket timeout handling
                          to support responsive application shutdown
                          on Windows.
--------------------------------------------------------------------------------

Testing Status:
    - Emergency monitoring server integration verified.
    - Emergency message generation verified.
    - ACK message generation verified.
    - Heartbeat and heartbeat ACK generation verified.
    - JSON encoding and decoding verified.
    - Protocol version validation verified.
    - Required field validation verified.
    - Invalid message rejection verified.
    - Initial Wireshark packet verification completed.
    - Emergency device integration pending.
    - Emergency communication hub integration pending.
    - STATUS message integration pending.

Known Limitations:
    - All components currently use the local loopback address.
    - Independent physical communication paths are not yet implemented.
    - Adaptive routing mode is defined, but its algorithm is pending.
    - GNS3 network configuration is pending.

================================================================================
"""

# ----------------------------------------------------------
# SECTION 1: GENERAL NETWORK CONFIGURATION
# ----------------------------------------------------------

# Loopback address for initial local development.
LOCAL_HOST = "127.0.0.1"

# Maximum UDP datagram size accepted by our applications.
BUFFER_SIZE = 4096

# Current version of the EMRP protocol.
PROTOCOL_VERSION = 1


# ----------------------------------------------------------
# SECTION 2: SYSTEM COMPONENT ADDRESSES
# ----------------------------------------------------------

# Emergency monitoring server.
SERVER_IP = LOCAL_HOST
SERVER_PORT = 25001
SERVER_ADDRESS = (SERVER_IP, SERVER_PORT)

# Emergency communication hub.
HUB_IP = LOCAL_HOST
HUB_PORT = 25002
HUB_ADDRESS = (HUB_IP, HUB_PORT)

# Emergency device.
DEVICE_IP = LOCAL_HOST
DEVICE_PORT = 25020
DEVICE_ADDRESS = (DEVICE_IP, DEVICE_PORT)


# ----------------------------------------------------------
# SECTION 3: COMMUNICATION GATEWAYS
# ----------------------------------------------------------

# Primary Wi-Fi communication gateway.
WIFI_IP = LOCAL_HOST
WIFI_PORT = 25011
WIFI_ADDRESS = (WIFI_IP, WIFI_PORT)

# Secondary cellular communication gateway.
CELLULAR_IP = LOCAL_HOST
CELLULAR_PORT = 25012
CELLULAR_ADDRESS = (CELLULAR_IP, CELLULAR_PORT)

# Tertiary low-power relay gateway.
RELAY_IP = LOCAL_HOST
RELAY_PORT = 25013
RELAY_ADDRESS = (RELAY_IP, RELAY_PORT)


# ----------------------------------------------------------
# SECTION 4: EMRP TIMING PARAMETERS
# ----------------------------------------------------------

# Maximum initial waiting time for an acknowledgment.
# Unit: seconds.
ACK_TIMEOUT = 2.0

# Interval between communication-path health checks.
# Unit: seconds.
HEARTBEAT_INTERVAL = 5.0

# Proposed maximum transmission attempts per path
# before considering another path.
MAX_ATTEMPTS_PER_PATH = 1

# Interval before retrying queued emergency messages.
QUEUE_RETRY_INTERVAL = 5.0

# Maximum time a listening socket waits before returning
# control to the application.
#
# This allows the application to periodically process
# keyboard interrupts and shutdown requests.
#
# Unit: seconds.
SOCKET_POLL_TIMEOUT = 0.5


# ----------------------------------------------------------
# SECTION 5: COMMUNICATION PATH IDENTIFIERS
# ----------------------------------------------------------

PATH_WIFI = "WIFI"
PATH_CELLULAR = "CELLULAR"
PATH_RELAY = "RELAY"

# Static routing priority.
# Lower position in the list indicates higher priority.
PATH_PRIORITY = [
    PATH_WIFI,
    PATH_CELLULAR,
    PATH_RELAY
]

# Map communication paths to their gateway addresses.
GATEWAY_ADDRESSES = {
    PATH_WIFI: WIFI_ADDRESS,
    PATH_CELLULAR: CELLULAR_ADDRESS,
    PATH_RELAY: RELAY_ADDRESS
}


# ----------------------------------------------------------
# SECTION 6: EMRP MESSAGE TYPES
# ----------------------------------------------------------

MSG_EMERGENCY = "EMERGENCY"
MSG_ACK = "ACK"
MSG_HEARTBEAT = "HEARTBEAT"
MSG_HEARTBEAT_ACK = "HEARTBEAT_ACK"
MSG_STATUS = "STATUS"

VALID_MESSAGE_TYPES = {
    MSG_EMERGENCY,
    MSG_ACK,
    MSG_HEARTBEAT,
    MSG_HEARTBEAT_ACK,
    MSG_STATUS
}


# ----------------------------------------------------------
# SECTION 7: EMERGENCY PRIORITY LEVELS
# ----------------------------------------------------------

PRIORITY_HIGH = "HIGH"
PRIORITY_MEDIUM = "MEDIUM"
PRIORITY_LOW = "LOW"

VALID_PRIORITIES = {
    PRIORITY_HIGH,
    PRIORITY_MEDIUM,
    PRIORITY_LOW
}


# ----------------------------------------------------------
# SECTION 8: ROUTING MODES
# ----------------------------------------------------------

# Experimental System A:
# Single-path communication.
ROUTING_SINGLE = "SINGLE_PATH"

# Experimental System B:
# Static priority-based multipath communication.
ROUTING_STATIC = "STATIC_PRIORITY"

# Experimental System C:
# Adaptive metric-based multipath communication.
ROUTING_ADAPTIVE = "ADAPTIVE_COST"

# Initial development mode.
DEFAULT_ROUTING_MODE = ROUTING_SINGLE