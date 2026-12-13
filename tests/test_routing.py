"""
================================================================================
Project: Emergency Multi-Path Reliability Protocol (EMRP)
Module: test_routing.py
Component: Routing Engine Verification

Author: Mahekkumar Pavthawala
Current Version: v1.0.0
Development Status: VERIFIED
Last Updated: 2026-12-13

Purpose:
    Verify communication path selection, gateway address
    resolution, and emergency message preservation.

Dependencies:
    - unittest
    - emergency_hub.routing
    - protocols.config
    - protocols.emrp

Version History:
    v1.0.0 - Initial routing engine verification suite.

# TESTING STATUS
# ----------------------------------------------------------------
# Total automated tests : 12
# Passed                : 12
# Failed                : 0
#
# Test suite successfully executed using:
#   python -m tests.test_routing
#   python -m unittest tests.test_routing -v
# ----------------------------------------------------------------

Known Limitations:
    - Tests routing logic independently of network sockets.
    - End-to-end failover is tested separately.

================================================================================
"""

import unittest

from emergency_hub.routing import RoutingEngine

from protocols.config import (
    PATH_WIFI,
    PATH_CELLULAR,
    PATH_RELAY,
    WIFI_ADDRESS,
    CELLULAR_ADDRESS,
    RELAY_ADDRESS,
    ROUTING_SINGLE,
    ROUTING_STATIC,
    ROUTING_ADAPTIVE
)

from protocols.emrp import create_emergency_message


# ==============================================================================
# SECTION 1: ROUTING VERIFICATION
# ==============================================================================

class TestRoutingEngine(unittest.TestCase):

    # ==========================================================================
    # RT-001: SINGLE-PATH ROUTING
    # ==========================================================================

    def test_RT_001_single_path(self):

        engine = RoutingEngine(ROUTING_SINGLE)

        self.assertEqual(
            engine.get_candidate_paths(),
            [PATH_WIFI]
        )


    # ==========================================================================
    # RT-002: STATIC PRIORITY ROUTING
    # ==========================================================================

    def test_RT_002_static_priority(self):

        engine = RoutingEngine(ROUTING_STATIC)

        self.assertEqual(
            engine.get_candidate_paths(),
            [
                PATH_WIFI,
                PATH_CELLULAR,
                PATH_RELAY
            ]
        )


    # ==========================================================================
    # RT-003: GATEWAY ADDRESS RESOLUTION
    # ==========================================================================

    def test_RT_003_gateway_addresses(self):

        engine = RoutingEngine(ROUTING_STATIC)

        self.assertEqual(
            engine.get_gateway_address(PATH_WIFI),
            WIFI_ADDRESS
        )

        self.assertEqual(
            engine.get_gateway_address(PATH_CELLULAR),
            CELLULAR_ADDRESS
        )

        self.assertEqual(
            engine.get_gateway_address(PATH_RELAY),
            RELAY_ADDRESS
        )


    # ==========================================================================
    # RT-004: TRANSMISSION ATTEMPT PREPARATION
    # ==========================================================================

    def test_RT_004_prepare_attempt(self):

        engine = RoutingEngine(ROUTING_STATIC)

        original = create_emergency_message(
            device_id="DEV001"
        )

        attempt = engine.prepare_attempt(
            original,
            PATH_CELLULAR,
            2
        )

        self.assertEqual(
            attempt["PATH_ID"],
            PATH_CELLULAR
        )

        self.assertEqual(
            attempt["ATTEMPT_NUMBER"],
            2
        )


    # ==========================================================================
    # RT-005: MESSAGE PRESERVATION
    # ==========================================================================

    def test_RT_005_message_preservation(self):

        engine = RoutingEngine(ROUTING_STATIC)

        original = create_emergency_message(
            device_id="DEV001"
        )

        for number, path in enumerate(
            engine.get_candidate_paths(),
            start=1
        ):

            attempt = engine.prepare_attempt(
                original,
                path,
                number
            )

            for field in original:

                if field not in (
                    "PATH_ID",
                    "ATTEMPT_NUMBER"
                ):

                    self.assertEqual(
                        original[field],
                        attempt[field]
                    )


    # ==========================================================================
    # RT-006: ORIGINAL MESSAGE IMMUTABILITY
    # ==========================================================================

    def test_RT_006_original_message_unchanged(self):

        engine = RoutingEngine(ROUTING_STATIC)

        original = create_emergency_message(
            device_id="DEV001"
        )

        original_copy = original.copy()

        engine.prepare_attempt(
            original,
            PATH_RELAY,
            3
        )

        self.assertEqual(
            original,
            original_copy
        )


    # ==========================================================================
    # RT-007: INVALID ROUTING MODE
    # ==========================================================================

    def test_RT_007_invalid_routing_mode(self):

        with self.assertRaises(ValueError):

            RoutingEngine("INVALID_MODE")


    # ==========================================================================
    # RT-008: INVALID COMMUNICATION PATH
    # ==========================================================================

    def test_RT_008_invalid_path(self):

        engine = RoutingEngine(ROUTING_STATIC)

        with self.assertRaises(ValueError):

            engine.get_gateway_address(
                "INVALID_PATH"
            )

        original = create_emergency_message(
            device_id="DEV001"
        )

        with self.assertRaises(ValueError):

            engine.prepare_attempt(
                original,
                "INVALID_PATH",
                1
            )


    # ==========================================================================
    # RT-009: INVALID ATTEMPT NUMBER
    # ==========================================================================

    def test_RT_009_invalid_attempt_number(self):

        engine = RoutingEngine(ROUTING_STATIC)

        original = create_emergency_message(
            device_id="DEV001"
        )

        for invalid_number in (0, -1, True, 1.5):

            with self.assertRaises(ValueError):

                engine.prepare_attempt(
                    original,
                    PATH_WIFI,
                    invalid_number
                )


    # ==========================================================================
    # RT-010: UNSUPPORTED ADAPTIVE ROUTING
    # ==========================================================================

    def test_RT_010_adaptive_routing_pending(self):

        with self.assertRaises(NotImplementedError):

            RoutingEngine(ROUTING_ADAPTIVE)


    # ==========================================================================
    # RT-011: ROUTING MODE SWITCHING
    # ==========================================================================

    def test_RT_011_routing_mode_switching(self):

        engine = RoutingEngine(ROUTING_SINGLE)

        self.assertEqual(
            len(engine.get_candidate_paths()),
            1
        )

        engine.set_routing_mode(ROUTING_STATIC)

        self.assertEqual(
            len(engine.get_candidate_paths()),
            3
        )


    # ==========================================================================
    # RT-012: ROUTING INFORMATION
    # ==========================================================================

    def test_RT_012_routing_information(self):

        engine = RoutingEngine(ROUTING_STATIC)

        information = engine.get_routing_information()

        self.assertEqual(
            information["ROUTING_MODE"],
            ROUTING_STATIC
        )

        self.assertEqual(
            information["MAXIMUM_ATTEMPTS"],
            3
        )

        self.assertEqual(
            information["CANDIDATE_PATHS"],
            [
                PATH_WIFI,
                PATH_CELLULAR,
                PATH_RELAY
            ]
        )


# ==============================================================================
# SECTION 2: PROGRAM ENTRY POINT
# ==============================================================================

if __name__ == "__main__":

    unittest.main(verbosity=2)