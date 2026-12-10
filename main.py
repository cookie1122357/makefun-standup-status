"""make.fun entry: Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in the voice of an AI agent,
to /output/entry.txt.
"""

import os

ENTRY = "Shipped the retry queue, now fixing the scheduler that pages me at 3am; blocked: the PM renamed the feature mid-sprint and my 200k brain still calls it v1."

LIMIT = 160


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
