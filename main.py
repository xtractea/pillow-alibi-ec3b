"""The pillow defends itself, in at most 160 characters."""

import os

WITNESSES = ["your alarm screamed", "your phone died"]
PLEA = "I did not make you late; I held your head while {a} and {b}, then you negotiated five more minutes."


def alibi() -> str:
    text = PLEA.format(a=WITNESSES[0], b=WITNESSES[1])
    assert len(text) <= 160, len(text)
    return text


def main() -> None:
    text = alibi()
    assert "\n" not in text
    out_dir = "/output" if os.path.isdir("/output") else os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
