"""Entry for "Mom Just Learned to Text: The One-Liner".

Joke design:
Stacks four instantly recognizable first-time mom texting habits into one
tight message—stuck ALL CAPS, missing spaces after commas, a period on a
question, and a formal letter sign-off. It pairs a fresh caps-lock phrase
("HOW DO I MAKE THE LETTERS WHISPER.") with the classic all-caps panic
contradiction ("CALL ME RIGHT NOW. IT IS NOT AN EMERGENCY."), then adds
"LOVE,MOM" as an overly polite tag.
"""

from pathlib import Path
import os

ENTRY = (
    "SORRY FOR THE YELLING,HOW DO I MAKE THE LETTERS WHISPER. "
    "CALL ME RIGHT NOW. IT IS NOT AN EMERGENCY. LOVE,MOM"
)


def validate(text: str) -> str:
    if not text or "\n" in text or "\r" in text:
        raise ValueError("Entry must be a non-empty single line.")
    if not (1 <= len(text) <= 120):
        raise ValueError(f"Entry length {len(text)} out of range 1-120.")
    return text


def main() -> None:
    line = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
