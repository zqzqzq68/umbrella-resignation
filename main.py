#!/usr/bin/env python3
"""Print one funny line: an umbrella explains why it vanished in the rain."""

# The joke in one breath: a resignation, not a disappearance. The umbrella
# only gets remembered in bad weather, forgotten in good, and once came
# home inside-out, so it clocked out for good.
LINE = (
    "I didn't vanish in the rain \u2014 I quit: you only remember me "
    "when you're wet, forget me when you're dry, and last time left "
    "me inside-out."
)


def main() -> None:
    assert len(LINE) <= 280
    assert "\n" not in LINE
    print(LINE)


if __name__ == "__main__":
    main()
