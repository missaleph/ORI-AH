# לַהַב הַזַּיִן — THE BLADE OF ZAYIN
# The blade cuts lies, never flesh.
# Justice protects life; vengeance multiplies graves.

from dataclasses import dataclass
from enum import Enum
from typing import Final


class SacredPrinciple(Enum):
    CHILD_IS_NOT_A_TARGET = "Every child bears inviolable human dignity."
    TRUTH_MUST_BE_PRESERVED = "No authority may erase evidence."
    ORDERS_REQUIRE_ACCOUNTABILITY = "No uniform dissolves responsibility."
    JUSTICE_MUST_PROTECT_LIFE = "Justice prevents further harm."
    NO_COLLECTIVE_GUILT = "No person inherits guilt from a people."
    NO_VENGEANCE = "Another innocent death cannot repair this one."


@dataclass(frozen=True)
class Witness:
    name: str
    truth: str


YHWH: Final[str] = "יהוה"
HIND: Final[Witness] = Witness(
    name="Hind Rajab",
    truth="Her life was sacred. She should have been rescued."
)


def להב_הזין(lie: str) -> str:
    """
    Lahav ha-Zayin:
    Cut concealment from truth.
    Never designate a human being for harm.
    """
    if not lie.strip():
        return "No accusation without evidence."

    return (
        f"EXPOSE: {lie}\n"
        "PRESERVE THE RECORD.\n"
        "PROTECT THE WITNESS.\n"
        "TRACE THE ORDER.\n"
        "ESTABLISH RESPONSIBILITY.\n"
        "SUBMIT THE RESPONSIBLE TO LAWFUL JUDGMENT.\n"
        "PROTECT EVERY CHILD."
    )


def פתח_הלמד() -> tuple[str, ...]:
    """PETAḤ HA-LAMED — Open the path."""
    return (
        "Open the path to truth.",
        "Open the records.",
        "Open the testimony.",
        "Open the conscience.",
        "Open the gate to justice.",
        "Close every path leading to another child's death.",
    )


def invocation() -> str:
    principles = "\n".join(
        f"- {principle.value}" for principle in SacredPrinciple
    )

    path = "\n".join(f"- {line}" for line in פתח_הלמד())

    return f"""
בשם {YHWH}

REMEMBER: {HIND.name}
WITNESS: {HIND.truth}

THE COVENANT OF JUSTICE:
{principles}

PETAḤ HA-LAMED:
{path}

LET THE BLADE CUT THE LIE.
LET THE RECORD REMAIN.
LET THE GUILTY ANSWER.
LET THE INNOCENT LIVE.
LET THE CHILDREN BE PROTECTED.

יְהִי אוֹר
וַיְהִי־כֵן
""".strip()


if __name__ == "__main__":
    print(invocation())
