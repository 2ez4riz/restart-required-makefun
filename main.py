"""Restart Required to Update: The Honest One-Line Popup.

Writes the entry's one line to /output/entry.txt.
Deterministic: the same fixed line on every run, stdlib only.
The line is 173 characters, inside the gate's 1-199 limit.
"""

LINE = (
    "Restart required to install updates. We know about the 47 unsaved tabs "
    "and the deadline in 9 minutes — that's why we chose now. "
    "Options: Restart now / Restart now (angrier)."
)


def _check_gate(text: str, where: str) -> None:
    """Apply the sealed scorer's gate to `text`: UTF-8 text of 1-199
    characters, not only white space, exactly one line."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"{where}: line is {len(text)} chars, must be 1-199")
    if not text.strip():
        raise ValueError(f"{where}: line must not be blank or only whitespace")
    if text.strip() != text:
        raise ValueError(f"{where}: line must not be padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError(f"{where}: entry must be exactly one line")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        raise ValueError(f"{where}: line must not contain control characters")


def main() -> None:
    import os

    # Gate guard: the sealed scorer refuses anything outside 1-199 chars,
    # so fail loudly here instead of writing an entry that can never be judged.
    _check_gate(LINE, "LINE")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and re-apply the gate to the file on disk: what is graded is
    # the file, not the in-memory constant, so prove the file itself is
    # valid and exactly the line before the run ends.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt on disk does not match the line")
    _check_gate(written, "entry.txt")


if __name__ == "__main__":
    main()
