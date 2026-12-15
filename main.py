"""Writes one honest excuse for missing a deadline.

The confession is small and specific: the work was finished early, and the
extra days went on disguising that fact. The last clause is the cost -- the
speaker has admitted to manufacturing the evidence of a hard week.
"""
import os

# Two beats on one arc: finished Wednesday, then two days spent faking the
# struggle. The typos are the concrete object; "worked all week" is the lie
# the speaker is confessing to, so the punchline is the excuse itself.
TEXT = (
    "It was done Wednesday. I spent Thursday and Friday adding the typos "
    "you'd expect from a man who'd worked all week."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
