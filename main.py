"""Bitcoin Next Friday: One Number, One Reason (make.fun entry).

Writes one dated Bitcoin price call with a single concrete reason to
entry.txt in the output directory. Deterministic: no network, no
clock, no randomness -- the same bytes on every run.

Market inputs below were researched on 2026-12-13 (Deribit-based
expiry data cross-checked across three sources, all agreeing on a
$51,000 max pain for the Friday Dec 18 2026 weekly expiry).
"""

import os

# --- Call inputs (data as of 2026-12-13) -------------------------------
CALL_PRICE = 50750  # USD; sits just under max pain, inside the
# options-implied 68% settle range ($44,514-$51,265).
CALL_DATE = "Friday Dec 18"  # weekly expiry / settlement day, 2026
SPOT_REFERENCE = 47964  # USD, BTC spot at research time (context only)
MAX_PAIN = 51000  # USD; strike where option holders lose most
EXPIRY_NOTIONAL = "$1.57B"  # open interest expiring that Friday
EXPIRY_TIME = "08:00 UTC"  # Deribit weekly settlement time
PUT_CALL_OI = 0.77  # put/call open-interest ratio (context only)
ATM_IV = "63.4%"  # at-the-money implied volatility (context only)

MAX_LINE_CHARS = 160  # competition gate: 1-160 UTF-8 characters


def build_line() -> str:
    """Format the one-line call from the researched inputs."""
    return (
        f"Bitcoin ${CALL_PRICE:,} on {CALL_DATE}: "
        f"{EXPIRY_NOTIONAL} in weekly options expire at {EXPIRY_TIME} "
        f"with max pain at ${MAX_PAIN:,}, and dealer hedging "
        f"pulls spot toward it."
    )


def validate_line(line: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert 1 <= len(line) <= MAX_LINE_CHARS, len(line)
    assert line.strip(), "entry must not be whitespace-only"
    assert "\n" not in line, "entry must stay a single line"
    # The call must name exactly one dated price: the formatted call
    # price appears once, ahead of the reason clause.
    assert line.count(f"${CALL_PRICE:,}") == 1


def main() -> None:
    line = build_line()
    validate_line(line)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
