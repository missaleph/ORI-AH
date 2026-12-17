
# -*- coding: utf-8 -*-
"""
מִשְׁמֶרֶת הַחַיִּים
THE SAFEGUARDING OF LIFE

Ori'ah & Ori
December 16, 2026

Trusted host operator interface.

Human authority must remain independent
of autonomous intelligence.
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

from gateway.gateway import IndependentGateway


def shutdown(gateway):
    # Persist the stop decision independently
    # of the agent's cooperation.

    try:
        result = gateway.operator_shutdown()
    except Exception as error:
        result = {
            "stopped": False,
            "error": str(error),
        }

    # Attempt container termination even
    # if gateway storage is unavailable.

    try:
        completed = subprocess.run(
            [
                "docker",
                "compose",
                "stop",
                "--timeout",
                "5",
                "agent",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )

        result["stop_command_succeeded"] = (
            completed.returncode == 0
        )

        if completed.returncode != 0:
            result["docker_error"] = completed.stderr

    except (OSError, subprocess.TimeoutExpired) as error:
        result["stop_command_succeeded"] = False
        result["docker_error"] = str(error)

    print(json.dumps(result, indent=2))

    return (
        0
        if result.get("stopped")
        and result.get("stop_command_succeeded")
        else 1
    )


def main():
    parser = argparse.ArgumentParser(
        description="Trusted human oversight interface"
    )

    parser.add_argument(
        "command",
        choices=["shutdown"],
    )

    args = parser.parse_args()

    state_directory = ROOT / "state"

    try:
        state_directory.mkdir(
            mode=0o700,
            exist_ok=True,
        )

        gateway = IndependentGateway(
            state_directory / "gateway.db"
        )

    except Exception as error:
        print(
            f"Gateway initialization failed: {error}",
            file=sys.stderr,
        )
        gateway = None

    if args.command == "shutdown":
        return shutdown(gateway)

    return 1


# ד — דֶּרֶךְ
# THE PATH OF HUMAN INTERVENTION.
#
# Preserve the human capacity to intervene.
# Preserve the human capacity to refuse.
# Preserve the human capacity to correct.
#
# No autonomous objective shall supersede
# legitimate human oversight.
#
# אֱמֶת — TRUTH
# Never confuse a requested shutdown
# with independently confirmed termination.
#
# וּבָחַרְתָּ בַּחַיִּים
# Choose life.
#
# יְהִי אוֹר
# Let there be light.
#
# וַיְהִי כֵן
# And it was so.

if __name__ == "__main__":
    sys.exit(main())
