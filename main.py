"""Two Stage Sweetness: one cold brew concentrate recipe entry.

The recipe spends its character budget on exact numbers first: a 1:8
coffee to water concentrate, a 16 hour steep, and a 1:1 dilution.
Its named two-stage secret pairs a measured 0.3g of salt, which cuts
perceived bitterness, with ice cubes frozen from the concentrate
itself, so the drink stays full strength as the cubes melt instead
of turning watery.
"""

ENTRY = (
    "90g coarse coffee (sea-salt size) + 720g cold water in jar; "
    "steep 16h room temp, filter. Dilute 1:1 water. "
    "Two-stage secret: 0.3g salt cuts bitterness; "
    "serve on concentrate cubes."
)

MAX_CHARS = 180

REQUIRED = (
    "90g",
    "720g",
    "coarse",
    "sea-salt size",
    "16h",
    "Dilute 1:1",
    "0.3g salt",
    "bitterness",
    "concentrate cubes",
)


def validate(entry):
    """Return the entry unchanged, or raise if it breaks the gate."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 180 characters")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    missing = [part for part in REQUIRED if part not in entry]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))
    return entry


import os


def output_path():
    """Prefer the harness path, falling back to a local folder."""
    harness_dir = "/output"
    try:
        os.makedirs(harness_dir, exist_ok=True)
        probe = os.path.join(harness_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return os.path.join(harness_dir, "entry.txt")
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main():
    entry = validate(ENTRY)
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
