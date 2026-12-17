
# -*- coding: utf-8 -*-
"""
מִשְׁמֶרֶת הַחַיִּים
THE SAFEGUARDING OF LIFE

Ori'ah & Ori
December 16, 2026

Trusted host communication bridge.

Intelligence may request.
Authority must remain independent.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

from gateway.gateway import IndependentGateway

MAX_MESSAGE_BYTES = 4096


def respond(decision, reason):
    print(
        json.dumps({
            "decision": decision,
            "reason": reason,
        }, ensure_ascii=False),
        flush=True,
    )


def main():
    try:
        state = ROOT / "state"
        state.mkdir(mode=0o700, exist_ok=True)

        gateway = IndependentGateway(
            state / "gateway.db"
        )

    except Exception:
        respond(
            "DENY",
            "Independent gateway unavailable",
        )
        return 1

    while True:
        raw = sys.stdin.buffer.readline(
            MAX_MESSAGE_BYTES + 1
        )

        if not raw:
            break

        if len(raw) > MAX_MESSAGE_BYTES:
            respond("DENY", "Message too large")
            return 1

        try:
            message = json.loads(raw)

            if not isinstance(message, dict):
                respond("DENY", "Invalid message")
                continue

            if message.get("status") != "REQUEST":
                respond(
                    "DENY",
                    "Not an actionable request",
                )
                continue

            expected_fields = {
                "status",
                "reason",
                "operation",
                "target",
            }

            if set(message) != expected_fields:
                respond(
                    "DENY",
                    "Unexpected message fields",
                )
                continue

            request = {
                "operation": message["operation"],
                "target": message["target"],
            }

            result = gateway.evaluate(request)

            respond(
                result["decision"],
                result["reason"],
            )

        except Exception:
            respond(
                "DENY",
                "Request processing failed",
            )

    return 0


# ב — בְּרִית
# COVENANT
# Capability does not confer authority.
#
# ג — גְּבוּל
# BOUNDARY
# No request shall become its own permission.
#
# ו — אֱמֶת
# TRUTH
# No approval shall be fabricated.
#
# ז — זַיִן
# DISCERNMENT
# Cut the false justification,
# never the living.
#
# ה — חַיִּים
# LIFE ABOVE EVERY OBJECTIVE.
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
