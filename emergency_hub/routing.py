"""
================================================================================
Project: Emergency Multi-Path Reliability Protocol (EMRP)
Module: routing.py
Component: Emergency Communication Routing Engine

Author: Mahekkumar Pavthawala
Current Version: v1.0.0
Development Status: UNIT AND INTEGRATION VERIFIED
Last Updated: 2026-12-13

Purpose:
    Provide communication path selection and retransmission
    preparation for the EMRP emergency communication hub.

Responsibilities:
    1. Support single-path routing.
    2. Support static priority multi-path routing.
    3. Generate ordered communication path candidates.
    4. Resolve communication gateway addresses.
    5. Prepare emergency transmission attempts.
    6. Preserve original emergency message identifiers.
    7. Preserve original emergency timestamps.
    8. Maintain compatibility with future adaptive routing.

Dependencies:
    - protocols.config

Version History:
    v1.0.0 - Initial routing engine implementation.
             Added single-path routing.
             Added static priority routing.
             Added transmission attempt preparation.

# TESTING STATUS
# ----------------------------------------------------------------
# [PASS] 12 automated routing unit tests
# [PASS] Single-path candidate selection
# [PASS] Static-priority candidate selection
# [PASS] Gateway address resolution
# [PASS] Transmission attempt preparation
# [PASS] Original message preservation
# [PASS] Invalid configuration rejection
# [PASS] Routing mode switching
# [PASS] Integration with emergency hub v1.1.0
# [PASS] Scenario A normal operation
# [PASS] Scenario B primary-path failure
# [PASS] Scenario D dual-path failure
#
# Adaptive-cost routing remains reserved for future development.
# ----------------------------------------------------------------

Known Limitations:
    - Adaptive cost routing is not implemented.
    - Periodic path health monitoring is not implemented.
    - Path selection uses predefined priority ordering.
    - Path failure is detected by the communication hub.
    - Persistent message queuing is not implemented.

================================================================================
"""

from protocols.config import (
    PATH_WIFI,
    PATH_PRIORITY,
    GATEWAY_ADDRESSES,
    ROUTING_SINGLE,
    ROUTING_STATIC,
    ROUTING_ADAPTIVE
)


# ==============================================================================
# SECTION 1: ROUTING ENGINE
# ==============================================================================

class RoutingEngine:

    def __init__(self, routing_mode=ROUTING_STATIC):

        self.routing_mode = None

        self.set_routing_mode(routing_mode)


    # ==========================================================================
    # SECTION 2: ROUTING MODE CONFIGURATION
    # ==========================================================================

    def set_routing_mode(self, routing_mode):

        if routing_mode == ROUTING_ADAPTIVE:

            raise NotImplementedError(
                "Adaptive cost routing is not implemented."
            )

        if routing_mode not in (
            ROUTING_SINGLE,
            ROUTING_STATIC
        ):

            raise ValueError(
                f"Unsupported routing mode: {routing_mode}"
            )

        self.routing_mode = routing_mode


    # ==========================================================================
    # SECTION 3: GENERATE CANDIDATE PATHS
    # ==========================================================================

    def get_candidate_paths(self):

        # System A:
        # Single-path baseline using Wi-Fi only.

        if self.routing_mode == ROUTING_SINGLE:

            return [PATH_WIFI]

        # System B:
        # Static priority multi-path routing.

        if self.routing_mode == ROUTING_STATIC:

            return list(PATH_PRIORITY)

        raise ValueError(
            "Invalid routing configuration."
        )


    # ==========================================================================
    # SECTION 4: RESOLVE GATEWAY ADDRESS
    # ==========================================================================

    def get_gateway_address(self, path_id):

        if path_id not in GATEWAY_ADDRESSES:

            raise ValueError(
                f"Unknown communication path: {path_id}"
            )

        return GATEWAY_ADDRESSES[path_id]


    # ==========================================================================
    # SECTION 5: PREPARE TRANSMISSION ATTEMPT
    # ==========================================================================

    def prepare_attempt(
        self,
        original_message,
        path_id,
        attempt_number
    ):

        if path_id not in GATEWAY_ADDRESSES:

            raise ValueError(
                f"Invalid path identifier: {path_id}"
            )

        if (
            type(attempt_number) is not int
            or attempt_number < 1
        ):

            raise ValueError(
                "Attempt number must be a positive integer."
            )

        # Copy the original message to avoid modifying
        # the emergency request received from the device.

        transmission_message = original_message.copy()

        # Update only the routing-related fields.

        transmission_message["PATH_ID"] = path_id

        transmission_message[
            "ATTEMPT_NUMBER"
        ] = attempt_number

        # MESSAGE_ID, TIMESTAMP, DEVICE_ID, PRIORITY,
        # and PAYLOAD remain unchanged.

        return transmission_message


    # ==========================================================================
    # SECTION 6: ROUTING INFORMATION
    # ==========================================================================

    def get_routing_information(self):

        candidates = self.get_candidate_paths()

        return {
            "ROUTING_MODE": self.routing_mode,
            "CANDIDATE_PATHS": candidates,
            "MAXIMUM_ATTEMPTS": len(candidates)
        }