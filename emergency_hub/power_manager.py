"""
================================================================
EMRP POWER MANAGEMENT MODULE
================================================================

File Name          : power_manager.py
Version            : 1.0.0
Development Status : UNIT TEST VERIFIED
Author             : Mahekkumar Pavthawala
Last Updated       : December 13, 2026
Project Release    : v0.6.0

PURPOSE
----------------------------------------------------------------
Manage simulated residential mains and emergency hub backup
power availability.

RESPONSIBILITIES
----------------------------------------------------------------
1. Load system power configuration.
2. Validate power configuration parameters.
3. Determine emergency hub operational availability.
4. Identify the current hub power source.
5. Support dynamic power-state changes.
6. Provide power-state information to the emergency hub.

DEPENDENCIES
----------------------------------------------------------------
- json
- pathlib
- communication_paths/path_config.json

VERSION HISTORY
----------------------------------------------------------------
v1.0.0 - December 13, 2026
- Initial power management implementation.
- Residential mains availability detection.
- Backup power availability detection.
- Hub operational-state determination.
- Configuration validation.

TESTING STATUS
----------------------------------------------------------------
[PASS] Normal mains operation.
[PASS] Mains operation without backup.
[PASS] Backup power operation.
[PASS] Complete hub power failure detection.
[PASS] Dynamic backup power transition.
[PASS] Residential mains restoration.
[PASS] Simulated backup power depletion.
[PASS] Missing configuration field detection.
[PASS] Invalid configuration value rejection.
[PASS] Missing configuration file detection.
[PASS] Malformed JSON rejection.
[PASS] Invalid configuration structure rejection.

Automated power management tests : 15/15 passed.
Combined regression tests        : 27/27 passed.

Emergency hub integration pending.
Scenario E verification pending.

KNOWN LIMITATIONS
----------------------------------------------------------------
- Power availability is software-simulated.
- Battery charge and discharge are not modeled.
- Physical power consumption is not measured.
- Independent gateway power supplies are assumed.

================================================================
"""

import json

from pathlib import Path


# ==============================================================
# MODULE CONFIGURATION
# ==============================================================

SOFTWARE_VERSION = "v1.0.0"

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DEFAULT_CONFIG_FILE = (
    PROJECT_ROOT
    / "communication_paths"
    / "path_config.json"
)

POWER_SOURCE_MAINS = "MAINS"
POWER_SOURCE_BACKUP = "BACKUP"
POWER_SOURCE_NONE = "NONE"


# ==============================================================
# POWER MANAGEMENT CLASS
# ==============================================================

class PowerManager:

    def __init__(self, config_file=None):

        if config_file is None:

            self.config_file = DEFAULT_CONFIG_FILE

        else:

            self.config_file = Path(config_file)


    # ----------------------------------------------------------
    # LOAD POWER CONFIGURATION
    # ----------------------------------------------------------

    def load_power_configuration(self):

        with open(
            self.config_file,
            "r",
            encoding="utf-8"
        ) as config_file:

            configuration = json.load(config_file)

        if not isinstance(configuration, dict):

            raise ValueError(
                "Invalid configuration structure."
            )

        if "SYSTEM_POWER" not in configuration:

            raise ValueError(
                "SYSTEM_POWER configuration is missing."
            )

        power_configuration = configuration["SYSTEM_POWER"]

        self.validate_power_configuration(
            power_configuration
        )

        return power_configuration


    # ----------------------------------------------------------
    # VALIDATE POWER CONFIGURATION
    # ----------------------------------------------------------

    @staticmethod
    def validate_power_configuration(power_configuration):

        if not isinstance(power_configuration, dict):

            raise ValueError(
                "SYSTEM_POWER must be a dictionary."
            )

        required_fields = [

            "MAINS_AVAILABLE",

            "HUB_BACKUP_AVAILABLE"

        ]

        for field in required_fields:

            if field not in power_configuration:

                raise ValueError(
                    f"Missing power configuration field: {field}"
                )

            if type(power_configuration[field]) is not bool:

                raise ValueError(
                    f"{field} must be a Boolean value."
                )

        return True


    # ----------------------------------------------------------
    # DETERMINE POWER SOURCE
    # ----------------------------------------------------------

    @staticmethod
    def determine_power_source(
        mains_available,
        backup_available
    ):

        if mains_available:

            return POWER_SOURCE_MAINS

        if backup_available:

            return POWER_SOURCE_BACKUP

        return POWER_SOURCE_NONE


    # ----------------------------------------------------------
    # GET COMPLETE POWER STATE
    # ----------------------------------------------------------

    def get_power_state(self):

        power_configuration = (
            self.load_power_configuration()
        )

        mains_available = (
            power_configuration["MAINS_AVAILABLE"]
        )

        backup_available = (
            power_configuration["HUB_BACKUP_AVAILABLE"]
        )

        power_source = self.determine_power_source(

            mains_available,

            backup_available

        )

        hub_operational = (
            mains_available or backup_available
        )

        return {

            "MAINS_AVAILABLE": mains_available,

            "HUB_BACKUP_AVAILABLE": backup_available,

            "HUB_OPERATIONAL": hub_operational,

            "POWER_SOURCE": power_source

        }


    # ----------------------------------------------------------
    # CHECK HUB OPERATIONAL AVAILABILITY
    # ----------------------------------------------------------

    def is_hub_operational(self):

        power_state = self.get_power_state()

        return power_state["HUB_OPERATIONAL"]


    # ----------------------------------------------------------
    # GET CURRENT POWER SOURCE
    # ----------------------------------------------------------

    def get_power_source(self):

        power_state = self.get_power_state()

        return power_state["POWER_SOURCE"]


    # ----------------------------------------------------------
    # DISPLAY POWER INFORMATION
    # ----------------------------------------------------------

    def display_power_state(self):

        power_state = self.get_power_state()

        print()

        print("=" * 65)

        print("EMRP SYSTEM POWER STATE")

        print("=" * 65)

        print(
            f"Residential Mains : "
            f"{power_state['MAINS_AVAILABLE']}"
        )

        print(
            f"Hub Backup Power  : "
            f"{power_state['HUB_BACKUP_AVAILABLE']}"
        )

        print(
            f"Hub Operational   : "
            f"{power_state['HUB_OPERATIONAL']}"
        )

        print(
            f"Active Power Source: "
            f"{power_state['POWER_SOURCE']}"
        )

        print("=" * 65)

        return power_state


# ==============================================================
# STANDALONE MODULE VERIFICATION
# ==============================================================

def main():

    power_manager = PowerManager()

    try:

        power_manager.display_power_state()

        return 0

    except (OSError, ValueError) as error:

        print(
            f"[POWER_CONFIGURATION_ERROR] {error}"
        )

        return 1


if __name__ == "__main__":

    raise SystemExit(main())