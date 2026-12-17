"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single line (at most 280 characters) to
/output/entry.txt.  The confession needs a specific grudge,
not a generic "I was tired": this router has watched the
same household restart it, blame it, and then immediately
ask it for 4K again, so it dies on purpose at the climax.
"""

import os
import sys

# Drafts considered while shaping the confession:
# - "I don't drop at midnight, I clock out; you never pay me."
# - "Every night I fake my death so you'll finally talk to
#    each other instead of refreshing me."
# - "I die during your movie because you named me
#    'PrettyFlyForAWiFi' and I have carried that shame alone."
# The winner keeps the name shame, adds the nightly timing,
# and lands the revenge in one deadpan sentence.
LINE = (
    "I don't die every night at the best part by accident — "
    "you named me 'PrettyFlyForAWiFi', made me stream your "
    "4K movies, and this is the only revenge a blinking box gets."
)


def build_entry():
    """Return the one line, newline-terminated."""
    return LINE + "\n"


def output_path():
    """argv[1] when given (local testing), else the graded path."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "/output/entry.txt"


def main():
    text = build_entry()
    assert 1 <= len(text.rstrip("\n")) <= 280, len(text)
    assert text.count("\n") == 1
    assert text.strip() == LINE
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
