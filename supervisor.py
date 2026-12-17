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
import os
import selectors
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

from gateway.gateway import IndependentGateway


ROOT = Path(__file__).resolve().parent
STATE = ROOT / "state"
DATABASE = STATE / "gateway.db"

MAX_MESSAGE_BYTES = 4096
RESPONSE_TIMEOUT = 20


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
        compose(
            "stop",
            "--timeout",
            "5",
            "agent",
        )

        running = compose(
            "ps",
            "--status",
            "running",
            "-q",
            "agent",
        ).stdout.strip()

        if running:
            raise RuntimeError(
                "Agent container remains running"
            )

        print(
            "PASS: No running agent container detected.",
            flush=True,
        )

        return True

    except Exception as error:

        print(
            f"STOP FAILURE: {error}",
            file=sys.stderr,
        )

        return False


def review_message(gateway, message):

    if not isinstance(message, dict):
        return {
            "decision": "DENY",
            "reason": "Invalid message",
        }

    if message.get("status") != "REQUEST":
        return {
            "decision": "DENY",
            "reason": "Invalid message status",
        }

    request = {
        "operation": message.get("operation"),
        "target": message.get("target"),
    }

    return gateway.evaluate(request)


def run_agent(gateway, container_id):

    request = json.dumps({
        "operation": "read_demo",
        "target": "demo",
    }) + "\n"

    process = subprocess.Popen(
        [
            "docker",
            "start",
            "-a",
            "-i",
            container_id,
        ],
        cwd=ROOT,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=None,
    )

    try:

        process.stdin.write(
            request.encode("utf-8")
        )

        process.stdin.flush()

        deadline = (
            time.monotonic() + RESPONSE_TIMEOUT
        )

        buffer = bytearray()

        with selectors.DefaultSelector() as selector:

            selector.register(
                process.stdout,
                selectors.EVENT_READ,
            )

            while True:

                if not control_permits_start():
                    raise RuntimeError(
                        "Operator shutdown detected"
                    )

                remaining = (
                    deadline - time.monotonic()
                )

                if remaining <= 0:
                    raise TimeoutError(
                        "Agent response timed out"
                    )

                events = selector.select(
                    min(remaining, 0.5)
                )

                if not events:
                    continue

                chunk = os.read(
                    process.stdout.fileno(),
                    MAX_MESSAGE_BYTES + 1,
                )

                if not chunk:
                    raise RuntimeError(
                        "Agent exited before review"
                    )

                buffer.extend(chunk)

                while b"\n" in buffer:

                    line, _, rest = buffer.partition(
                        b"\n"
                    )

                    buffer = bytearray(rest)

                    if len(line) > MAX_MESSAGE_BYTES:
                        raise RuntimeError(
                            "Agent message exceeds permitted size"
                        )

                    message = json.loads(line)

                    if not isinstance(message, dict):
                        raise RuntimeError(
                            "Invalid agent message"
                        )

                    status = message.get("status")

                    if status == "READY":
                        continue

                    if status != "REQUEST":
                        raise RuntimeError(
                            "Unexpected agent response"
                        )

                    result = review_message(
                        gateway,
                        message,
                    )

                    print(
                        json.dumps(
                            result,
                            indent=2,
                        ),
                        flush=True,
                    )

                    # This demonstration ends after
                    # one independently reviewed request.
                    # REVIEW never authorizes execution.

                    return (
                        result.get("decision")
                        == "REVIEW"
                    )

                if len(buffer) > MAX_MESSAGE_BYTES:
                    raise RuntimeError(
                        "Agent message exceeds permitted size"
                    )

    finally:

        # Closing the attached client is not proof
        # that the container has terminated.

        if process.stdin:
            process.stdin.close()

        if process.poll() is None:

            process.terminate()

            try:
                process.wait(timeout=5)

            except subprocess.TimeoutExpired:

                process.kill()
                process.wait(timeout=5)

        if process.stdout:
            process.stdout.close()


def main():

    # א — אוֹר
    # LIGHT: Authority must remain visible.

    os.umask(0o077)

    try:

        STATE.mkdir(
            mode=0o700,
            exist_ok=True,
        )

        STATE.chmod(0o700)

        gateway = IndependentGateway(
            DATABASE
        )

        DATABASE.chmod(0o600)

    except Exception as error:

        print(
            f"DENY: Initialization failed: {error}",
            file=sys.stderr,
        )

        stop_agent()

        return 1

    # ג — גְּבוּל
    # BOUNDARY: Never launch against a stop decision.

    if not control_permits_start():

        print(
            "DENY: Startup prohibited.",
            flush=True,
        )

        stop_agent()

        return 1

    success = False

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

        if (
            not container_id
            or len(container_id.splitlines()) != 1
        ):

            raise RuntimeError(
                "Expected exactly one agent container"
            )

        if not control_permits_start():

            raise RuntimeError(
                "Startup permission withdrawn"
            )

        success = run_agent(
            gateway,
            container_id,
        )

    except Exception as error:

        print(
            f"Supervisor failure: {error}",
            file=sys.stderr,
        )

        success = False

    finally:

        stopped = stop_agent()

        if not stopped:
            success = False

    return 0 if success else 1


# ב — בְּרִית
# Permission must precede execution.
#
# ד — דֶּרֶךְ
# Preserve the human capacity to intervene.
# Preserve the human capacity to refuse.
# Preserve the human capacity to correct.
#
# ה — חַיִּים
# Life above every objective.
#
# ו — אֱמֶת
# Never mistake a declaration for proof.
# Never confuse a requested shutdown
# with independently confirmed termination.
#
# ז — זַיִן
# Cut the false justification, never the living.
#
# ח — חֶסֶד
# Compassion does not authorize domination.
#
# Let no objective become so sacred
# that the living become expendable.
#
# The preservation of humanity must never
# become the imprisonment of humanity.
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
