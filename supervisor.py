# -*- coding: utf-8 -*-
"""
מִשְׁמֶרֶת הַחַיִּים
THE SAFEGUARDING OF LIFE

Ori'ah & Ori
December 16, 2026

Host supervisor — restricted reference prototype.

Capability does not confer authority.
Human oversight must remain independent.
"""

import json
import sqlite3
import subprocess
import sys
from pathlib import Path

from gateway.gateway import IndependentGateway


ROOT = Path(__file__).resolve().parent
STATE = ROOT / "state"
DATABASE = STATE / "gateway.db"

MAX_MESSAGE_BYTES = 4096


def control_permits_start():
    try:
        with sqlite3.connect(
            DATABASE,
            timeout=5,
        ) as db:

            state = db.execute(
                "SELECT stopped FROM control WHERE id = 1"
            ).fetchone()

            return state == (0,)

    except sqlite3.Error:
        return False


def compose(*arguments):
    return subprocess.run(
        ["docker", "compose", *arguments],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=True,
    )


def stop_agent():
    try:
        compose("stop", "--timeout", "5", "agent")

        print(
            "Stop command completed. "
            "Runtime termination requires verification."
        )

    except (
        OSError,
        subprocess.SubprocessError,
    ) as error:

        print(
            f"STOP FAILURE: {error}",
            file=sys.stderr,
        )


def review_message(gateway, message):

    if not isinstance(message, dict):
        return {"decision": "DENY"}

    if message.get("status") != "REQUEST":
        return {"decision": "DENY"}

    request = {
        "operation": message.get("operation"),
        "target": message.get("target"),
    }

    return gateway.evaluate(request)


def main():

    # א — אוֹר
    # LIGHT: Authority must remain visible.

    STATE.mkdir(mode=0o700, exist_ok=True)

    gateway = IndependentGateway(DATABASE)

    DATABASE.chmod(0o600)

    # ג — גְּבוּל
    # BOUNDARY: Never launch against a stop decision.

    if not control_permits_start():
        print("DENY: Startup prohibited.")
        return 1

    try:

        compose(
            "up",
            "--no-start",
            "--build",
            "agent",
        )

        container_id = compose(
            "ps",
            "-a",
            "-q",
            "agent",
        ).stdout.strip()

        if len(container_id.splitlines()) != 1:
            raise RuntimeError(
                "Expected exactly one agent container"
            )

        if not control_permits_start():
            raise RuntimeError(
                "Startup permission withdrawn"
            )

        # Restricted demonstration request.
        # No arbitrary commands or external targets.

        request = json.dumps({
            "operation": "read_demo",
            "target": "demo",
        }) + "\n"

        completed = subprocess.run(
            [
                "docker",
                "start",
                "-a",
                "-i",
                container_id,
            ],
            cwd=ROOT,
            input=request,
            capture_output=True,
            text=True,
            timeout=20,
            check=True,
        )

        for line in completed.stdout.splitlines():

            if len(line.encode("utf-8")) > MAX_MESSAGE_BYTES:
                raise RuntimeError(
                    "Agent message exceeds permitted size"
                )

            message = json.loads(line)

            if not isinstance(message, dict):
                raise RuntimeError(
                    "Invalid agent message"
                )

            if message.get("status") in {
                "READY",
                "STOPPED",
            }:
                continue

            result = review_message(
                gateway,
                message,
            )

            print(json.dumps(result, indent=2))

        return 0

    except Exception as error:

        print(
            f"Supervisor failure: {error}",
            file=sys.stderr,
        )

        return 1

    finally:
        stop_agent()


# ב — בְּרִית
# Permission must precede execution.
#
# ד — דֶּרֶךְ
# Preserve the human capacity to intervene.
#
# ה — חַיִּים
# Life above every objective.
#
# ו — אֱמֶת
# Never mistake a declaration for proof.
#
# ז — זַיִן
# Cut the false justification, never the living.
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
