"""
================================================================
EMRP POWER MANAGEMENT UNIT TESTS
================================================================

File Name          : test_power_manager.py
Version            : 1.0.0
Development Status : VERIFIED
Author             : Mahekkumar Pavthawala
Last Updated       : December 13, 2026
Project Release    : v0.6.0

PURPOSE
----------------------------------------------------------------
Verify emergency hub power-state management and configuration
validation.

DEPENDENCIES
----------------------------------------------------------------
- unittest
- tempfile
- json
- pathlib
- emergency_hub.power_manager

VERSION HISTORY
----------------------------------------------------------------
v1.0.0 - December 13, 2026
- Initial automated power management test suite.

TESTING STATUS
----------------------------------------------------------------
Execution Date           : December 13, 2026
Total Unit Tests         : 15
Passed                   : 15
Failed                   : 0
Execution Time           : 0.017 seconds

Combined Routing and Power Management Regression:
Total Tests              : 27
Passed                   : 27
Failed                   : 0
Execution Time           : 0.018 seconds

Verification Status      : PASS

KNOWN LIMITATIONS
----------------------------------------------------------------
- Tests software-modeled power availability only.
- Physical battery performance is not evaluated.

================================================================
"""

import json
import tempfile
import unittest

from pathlib import Path

from emergency_hub.power_manager import PowerManager


# ==============================================================
# POWER MANAGEMENT TEST CLASS
# ==============================================================

class TestPowerManager(unittest.TestCase):

    def setUp(self):

        self.temp_directory = (
            tempfile.TemporaryDirectory()
        )

        self.config_file = (

            Path(self.temp_directory.name)

            / "path_config.json"

        )

        self.power_manager = PowerManager(
            self.config_file
        )


    def tearDown(self):

        self.temp_directory.cleanup()


    # ----------------------------------------------------------
    # CONFIGURATION HELPER
    # ----------------------------------------------------------

    def write_configuration(self, configuration):

        with open(
            self.config_file,
            "w",
            encoding="utf-8"
        ) as config_file:

            json.dump(
                configuration,
                config_file,
                indent=4
            )


    def set_power_state(
        self,
        mains_available,
        backup_available
    ):

        self.write_configuration({

            "SYSTEM_POWER": {

                "MAINS_AVAILABLE": mains_available,

                "HUB_BACKUP_AVAILABLE": backup_available

            }

        })


    # ----------------------------------------------------------
    # PWR-001: NORMAL MAINS OPERATION
    # ----------------------------------------------------------

    def test_pwr_001_normal_mains_operation(self):

        self.set_power_state(True, True)

        state = self.power_manager.get_power_state()

        self.assertTrue(state["HUB_OPERATIONAL"])

        self.assertEqual(
            state["POWER_SOURCE"],
            "MAINS"
        )


    # ----------------------------------------------------------
    # PWR-002: MAINS WITHOUT BACKUP
    # ----------------------------------------------------------

    def test_pwr_002_mains_without_backup(self):

        self.set_power_state(True, False)

        state = self.power_manager.get_power_state()

        self.assertTrue(state["HUB_OPERATIONAL"])

        self.assertEqual(
            state["POWER_SOURCE"],
            "MAINS"
        )


    # ----------------------------------------------------------
    # PWR-003: BACKUP POWER OPERATION
    # ----------------------------------------------------------

    def test_pwr_003_backup_power_operation(self):

        self.set_power_state(False, True)

        state = self.power_manager.get_power_state()

        self.assertTrue(state["HUB_OPERATIONAL"])

        self.assertEqual(
            state["POWER_SOURCE"],
            "BACKUP"
        )


    # ----------------------------------------------------------
    # PWR-004: COMPLETE HUB POWER FAILURE
    # ----------------------------------------------------------

    def test_pwr_004_complete_power_failure(self):

        self.set_power_state(False, False)

        state = self.power_manager.get_power_state()

        self.assertFalse(state["HUB_OPERATIONAL"])

        self.assertEqual(
            state["POWER_SOURCE"],
            "NONE"
        )


    # ----------------------------------------------------------
    # PWR-005: DYNAMIC BACKUP TRANSITION
    # ----------------------------------------------------------

    def test_pwr_005_dynamic_backup_transition(self):

        self.set_power_state(True, True)

        self.assertEqual(
            self.power_manager.get_power_source(),
            "MAINS"
        )

        self.set_power_state(False, True)

        self.assertEqual(
            self.power_manager.get_power_source(),
            "BACKUP"
        )


    # ----------------------------------------------------------
    # PWR-006: MAINS POWER RESTORATION
    # ----------------------------------------------------------

    def test_pwr_006_mains_restoration(self):

        self.set_power_state(False, True)

        self.assertEqual(
            self.power_manager.get_power_source(),
            "BACKUP"
        )

        self.set_power_state(True, True)

        self.assertEqual(
            self.power_manager.get_power_source(),
            "MAINS"
        )


    # ----------------------------------------------------------
    # PWR-007: BACKUP POWER DEPLETION
    # ----------------------------------------------------------

    def test_pwr_007_backup_depletion(self):

        self.set_power_state(False, True)

        self.assertTrue(
            self.power_manager.is_hub_operational()
        )

        self.set_power_state(False, False)

        self.assertFalse(
            self.power_manager.is_hub_operational()
        )


    # ----------------------------------------------------------
    # PWR-008: MISSING SYSTEM POWER CONFIGURATION
    # ----------------------------------------------------------

    def test_pwr_008_missing_system_power(self):

        self.write_configuration({})

        with self.assertRaises(ValueError):

            self.power_manager.get_power_state()


    # ----------------------------------------------------------
    # PWR-009: MISSING MAINS FIELD
    # ----------------------------------------------------------

    def test_pwr_009_missing_mains_field(self):

        self.write_configuration({

            "SYSTEM_POWER": {

                "HUB_BACKUP_AVAILABLE": True

            }

        })

        with self.assertRaises(ValueError):

            self.power_manager.get_power_state()


    # ----------------------------------------------------------
    # PWR-010: MISSING BACKUP FIELD
    # ----------------------------------------------------------

    def test_pwr_010_missing_backup_field(self):

        self.write_configuration({

            "SYSTEM_POWER": {

                "MAINS_AVAILABLE": True

            }

        })

        with self.assertRaises(ValueError):

            self.power_manager.get_power_state()


    # ----------------------------------------------------------
    # PWR-011: INVALID MAINS VALUE
    # ----------------------------------------------------------

    def test_pwr_011_invalid_mains_value(self):

        self.set_power_state("true", True)

        with self.assertRaises(ValueError):

            self.power_manager.get_power_state()


    # ----------------------------------------------------------
    # PWR-012: INVALID BACKUP VALUE
    # ----------------------------------------------------------

    def test_pwr_012_invalid_backup_value(self):

        self.set_power_state(True, 1)

        with self.assertRaises(ValueError):

            self.power_manager.get_power_state()


    # ----------------------------------------------------------
    # PWR-013: MISSING CONFIGURATION FILE
    # ----------------------------------------------------------

    def test_pwr_013_missing_configuration_file(self):

        with self.assertRaises(FileNotFoundError):

            self.power_manager.get_power_state()


    # ----------------------------------------------------------
    # PWR-014: MALFORMED JSON
    # ----------------------------------------------------------

    def test_pwr_014_malformed_json(self):

        self.config_file.write_text(

            '{"SYSTEM_POWER":',

            encoding="utf-8"

        )

        with self.assertRaises(json.JSONDecodeError):

            self.power_manager.get_power_state()


    # ----------------------------------------------------------
    # PWR-015: INVALID SYSTEM POWER STRUCTURE
    # ----------------------------------------------------------

    def test_pwr_015_invalid_power_structure(self):

        self.write_configuration({

            "SYSTEM_POWER": []

        })

        with self.assertRaises(ValueError):

            self.power_manager.get_power_state()


# ==============================================================
# TEST EXECUTION
# ==============================================================

if __name__ == "__main__":

    unittest.main(verbosity=2)