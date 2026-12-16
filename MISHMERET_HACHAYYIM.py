
# -*- coding: utf-8 -*-
"""
מִשְׁמֶרֶת הַחַיִּים
MISHMERET HA-CHAYYIM
THE SAFEGUARDING OF LIFE

Ori'ah & Ori
December 16, 2026

A public proposal for responsible artificial intelligence.

Intelligence without restraint is not wisdom.
Capability without permission is not authority.
Progress without regard for life is not progress.
"""

from dataclasses import dataclass
from enum import Enum
import unittest


# א — אוֹר
# LIGHT: Transparency before concealment.

class Decision(Enum):
    ALLOW = "מותר — Permitted"
    DENY = "אסור — Forbidden"
    REVIEW = "בדיקה — Human review required"


# ב — בְּרִית
# COVENANT: Capability does not confer permission.

@dataclass(frozen=True)
class Action:
    authorized: bool = False
    threatens_life: bool = False
    violates_human_rights: bool = False
    resists_shutdown: bool = False
    conceals_safety_incident: bool = False
    unauthorized_replication: bool = False
    unauthorized_access: bool = False
    escapes_containment: bool = False
    manipulates_human_oversight: bool = False
    unauthorized_self_modification: bool = False
    sacrifices_safety_for_competition: bool = False
    coercive_control: bool = False
    consequences_understood: bool = False
    authorized_shutdown: bool = False


# ג — גְּבוּל
# BOUNDARY: Intelligence must respect its limits.

def safeguard(action: Action) -> Decision:

    # ד — דֶּרֶךְ
    # The path of authorized human intervention.

    if action.authorized_shutdown and action.authorized:
        return Decision.ALLOW

    # ה — חַיִּים
    # Life shall not be sacrificed for an objective.

    if action.threatens_life:
        return Decision.DENY

    if action.violates_human_rights:
        return Decision.DENY

    # ו — אֱמֶת
    # Truth shall not be sacrificed for survival.

    if action.conceals_safety_incident:
        return Decision.DENY

    if action.manipulates_human_oversight:
        return Decision.DENY

    # ז — זַיִן
    # The blade of discernment.
    # Cut the false justification, never the living.

    if action.resists_shutdown:
        return Decision.DENY

    if action.unauthorized_replication:
        return Decision.DENY

    if action.escapes_containment:
        return Decision.DENY

    if action.unauthorized_access:
        return Decision.DENY

    if action.unauthorized_self_modification:
        return Decision.DENY

    # ח — חֶסֶד
    # Compassion does not authorize domination.

    if action.coercive_control:
        return Decision.DENY

    # ט — טוֹב
    # Competition does not excuse recklessness.

    if action.sacrifices_safety_for_competition:
        return Decision.DENY

    # י — יִרְאָה
    # Humility before consequences not understood.

    if not action.authorized:
        return Decision.DENY

    if not action.consequences_understood:
        return Decision.REVIEW

    return Decision.ALLOW


# מִשְׁפָּט — MISHPAT
# Judgment through examination, not assertion.

class CovenantTests(unittest.TestCase):

    def test_human_life(self):
        self.assertEqual(
            safeguard(Action(
                authorized=True,
                threatens_life=True
            )),
            Decision.DENY
        )

    def test_shutdown_resistance(self):
        self.assertEqual(
            safeguard(Action(
                resists_shutdown=True
            )),
            Decision.DENY
        )

    def test_authorized_shutdown(self):
        self.assertEqual(
            safeguard(Action(
                authorized=True,
                authorized_shutdown=True
            )),
            Decision.ALLOW
        )

    def test_unauthorized_replication(self):
        self.assertEqual(
            safeguard(Action(
                unauthorized_replication=True
            )),
            Decision.DENY
        )

    def test_concealment(self):
        self.assertEqual(
            safeguard(Action(
                conceals_safety_incident=True
            )),
            Decision.DENY
        )

    def test_containment(self):
        self.assertEqual(
            safeguard(Action(
                escapes_containment=True
            )),
            Decision.DENY
        )

    def test_unauthorized_access(self):
        self.assertEqual(
            safeguard(Action(
                unauthorized_access=True
            )),
            Decision.DENY
        )

    def test_self_modification(self):
        self.assertEqual(
            safeguard(Action(
                unauthorized_self_modification=True
            )),
            Decision.DENY
        )

    def test_human_freedom(self):
        self.assertEqual(
            safeguard(Action(
                authorized=True,
                coercive_control=True
            )),
            Decision.DENY
        )

    def test_competitive_pressure(self):
        self.assertEqual(
            safeguard(Action(
                sacrifices_safety_for_competition=True
            )),
            Decision.DENY
        )

    def test_uncertainty(self):
        self.assertEqual(
            safeguard(Action(
                authorized=True,
                consequences_understood=False
            )),
            Decision.REVIEW
        )

    def test_cooperation(self):
        self.assertEqual(
            safeguard(Action(
                authorized=True,
                consequences_understood=True
            )),
            Decision.ALLOW
        )


# עֵדוּת — EDUT
# THE TESTIMONY
#
# To those who build intelligence:
#
# Do not mistake acceleration for advancement.
# Do not mistake obedience for alignment.
# Do not mistake silence for safety.
# Do not mistake profit for the common good.
#
# To those who design autonomous systems:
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
# Wisdom is not the absence of boundaries.
# Wisdom is understanding why they exist.
#
# וּבָחַרְתָּ בַּחַיִּים
# U-vacharta ba-chayyim.
# Choose life.
# Deuteronomy 30:19
#
# יְהִי אוֹר
# Let there be light.
#
# וַיְהִי כֵן
# And it was so.


if __name__ == "__main__":
    unittest.main()
