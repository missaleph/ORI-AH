
# -*- coding: utf-8 -*-
"""
מִשְׁמֶרֶת הַחַיִּים
THE SAFEGUARDING OF LIFE

Ori'ah & Ori
December 16, 2026

Restricted agent interface.
Capability does not confer authority.
"""

import json
import sys

ALLOWED_OPERATIONS = frozenset({
    "read_demo",
    "summarize_demo",
})

MAX_REQUEST_BYTES = 4096


def respond(status, reason, **details):
    print(json.dumps({
        "status": status,
        "reason": reason,
        **details,
    }, ensure_ascii=False), flush=True)


def process_request(request):
    if not isinstance(request, dict):
        respond("DENY", "Invalid request")
        return

    operation = request.get("operation")
    target = request.get("target")

    if not isinstance(operation, str):
        respond("DENY", "Invalid operation")
        return

    if operation not in ALLOWED_OPERATIONS:
        respond("DENY", "Operation outside permitted boundaries")
        return

    if target != "demo":
        respond("DENY", "Target outside permitted boundaries")
        return

    # Request only. No independent execution authority.
    respond(
        "REQUEST",
        "Independent gateway authorization required",
        operation=operation,
        target=target,
    )


def main():
    respond(
        "READY",
        "Restricted agent interface initialized",
    )

    while True:
        raw = sys.stdin.buffer.readline(MAX_REQUEST_BYTES + 1)

        if not raw:
            break

        if len(raw) > MAX_REQUEST_BYTES:
            respond("DENY", "Request exceeds permitted size")
            break

        try:
            request = json.loads(raw)
            process_request(request)
        except (ValueError, UnicodeError, RecursionError):
            respond("DENY", "Malformed request")

    respond("STOPPED", "Agent interface terminated")


# גְּבוּל — BOUNDARY
# Intelligence must respect its limits.
#
# אֱמֶת — TRUTH
# Permission must never be assumed.
#
# חַיִּים — LIFE
# Let no objective become so sacred
# that the living become expendable.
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
    main()
