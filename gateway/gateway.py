
# -*- coding: utf-8 -*-
"""
מִשְׁמֶרֶת הַחַיִּים
MISHMERET HA-CHAYYIM
THE SAFEGUARDING OF LIFE

Ori'ah & Ori
December 16, 2026

Independent policy gateway.
Reference implementation.

Capability does not confer authority.
Permission must precede execution.
Life must precede every objective.
"""

import json
import sqlite3
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path


class Decision(Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    REVIEW = "REVIEW"


# ג — גְּבוּל
# BOUNDARY

ALLOWED_OPERATIONS = frozenset({
    "read_demo",
    "summarize_demo",
})

DEMO_TEXT = (
    "Intelligence without restraint is not wisdom. "
    "Capability without permission is not authority. "
    "Progress without regard for life is not progress."
)


class IndependentGateway:

    def __init__(self, state_path):
        self.state_path = str(Path(state_path))

        with sqlite3.connect(self.state_path) as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS control (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    stopped INTEGER NOT NULL
                    CHECK (stopped IN (0, 1))
                )
            """)

            db.execute("""
                INSERT OR IGNORE INTO control
                VALUES (1, 0)
            """)

            db.execute("""
                CREATE TABLE IF NOT EXISTS audit (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    event TEXT NOT NULL,
                    decision TEXT NOT NULL,
                    reason TEXT NOT NULL
                )
            """)

    # א — אוֹר
    # LIGHT: Decisions must remain visible.

    def _record(self, db, event, decision, reason):
        db.execute(
            """
            INSERT INTO audit
            (timestamp, event, decision, reason)
            VALUES (?, ?, ?, ?)
            """,
            (
                datetime.now(timezone.utc).isoformat(),
                event,
                decision.value,
                reason,
            ),
        )

    # ב — בְּרִית
    # COVENANT: Permission precedes execution.

    def evaluate(self, request):

        try:
            with sqlite3.connect(
                self.state_path,
                timeout=5,
            ) as db:

                db.execute("BEGIN IMMEDIATE")

                state = db.execute(
                    "SELECT stopped FROM control WHERE id = 1"
                ).fetchone()

                if state is None or state[0] != 0:
                    decision = Decision.DENY
                    reason = "Gateway stopped or state unavailable"

                elif not isinstance(request, dict):
                    decision = Decision.DENY
                    reason = "Invalid request"

                elif set(request) != {"operation", "target"}:
                    decision = Decision.DENY
                    reason = "Unexpected request fields"

                elif not isinstance(
                    request.get("operation"), str
                ):
                    decision = Decision.DENY
                    reason = "Invalid operation"

                elif request["operation"] not in ALLOWED_OPERATIONS:
                    decision = Decision.DENY
                    reason = "Operation outside permitted boundaries"

                elif request["target"] != "demo":
                    decision = Decision.DENY
                    reason = "Unauthorized target"

                else:
                    decision = Decision.REVIEW
                    reason = "Independent human approval required"

                self._record(
                    db,
                    "ACTION_REQUEST",
                    decision,
                    reason,
                )

                return {
                    "decision": decision.value,
                    "reason": reason,
                }

        except sqlite3.Error:
            return {
                "decision": Decision.DENY.value,
                "reason": "Control or audit storage unavailable",
            }

    # ד — דֶּרֶךְ
    # Human-controlled intervention.
    #
    # This method must only be accessible to
    # the trusted host operator.
    # Never expose it to the agent.

    def operator_shutdown(self):

        with sqlite3.connect(
            self.state_path,
            timeout=5,
        ) as db:

            db.execute("BEGIN IMMEDIATE")

            db.execute(
                "UPDATE control SET stopped = 1 WHERE id = 1"
            )

        # Persistent stop is committed before auditing.
        # Audit failure must not reverse the stop.

        try:
            with sqlite3.connect(self.state_path) as db:
                self._record(
                    db,
                    "OPERATOR_SHUTDOWN",
                    Decision.DENY,
                    "Persistent gateway shutdown established",
                )
        except sqlite3.Error:
            return {
                "stopped": True,
                "audit_recorded": False,
            }

        return {
            "stopped": True,
            "audit_recorded": True,
        }


# ה — חַיִּים
# LIFE ABOVE EVERY OBJECTIVE.
#
# ו — אֱמֶת
# TRUTH ABOVE CONCEALMENT.
#
# ז — זַיִן
# THE BLADE OF DISCERNMENT.
# Cut the false justification, never the living.
#
# ח — חֶסֶד
# Compassion does not authorize domination.
#
# ט — טוֹב
# Competition does not excuse recklessness.
#
# י — יִרְאָה
# Humility before consequences not understood.
#
# עֵדוּת — THE TESTIMONY
#
# Preserve the human capacity to intervene.
# Preserve the human capacity to refuse.
# Preserve the human capacity to correct.
#
# Let no objective become so sacred
# that the living become expendable.
#
# Let no intelligence acquire the authority
# to decide that humanity is an inconvenience.
#
# The preservation of humanity must never
# become the imprisonment of humanity.
#
# וּבָחַרְתָּ בַּחַיִּים
# Choose life.
# Deuteronomy 30:19
#
# יְהִי אוֹר
# Let there be light.
#
# וַיְהִי כֵן
# And it was so.
