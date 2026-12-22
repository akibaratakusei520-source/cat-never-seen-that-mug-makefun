"""Entry runner: copy the committed picture to /output/entry.png.

draw.py renders the scene with Pillow; this file stays on the
standard library so the grader needs nothing extra installed.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Grey tabby, halo on, eyes rolled away from the fallen teal mug;
    # the coffee paw prints in the spill are the only witnesses, and
    # the cat's alibi ("Never seen that mug.") fools absolutely nobody.
    shutil.copyfile(SOURCE, TARGET)
    print("entry picture ready:", TARGET, os.path.getsize(TARGET), "bytes")


if __name__ == "__main__":
    main()
