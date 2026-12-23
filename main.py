"""Caught Red-Pawed: The Guilty Dog Christmas Picture Contest.

Writes the bundled 1024x1024 picture to the output directory as
entry.png (JPEG bytes, within the 1 MiB gate). Standard library only.

The picture: a golden retriever sits upright in the head chair at a
ruined Christmas dinner, napkin tucked as a bib, wide guilty eyes
staring at the camera in feigned innocence, a holly wreath slipped
over one ear like a crooked halo. Before it lies a picked-clean
turkey carcass and a toppled gravy boat -- and a trail of red
cranberry pawprints marches across the white tablecloth straight
to the dog, whose one paw is still standing in the cranberry
sauce bowl, paw coated red. The evidence accuses it; the face
denies everything.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(here, "entry.png"), "rb") as f:
        data = f.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
