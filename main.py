#!/usr/bin/env python3
"""Make Fun entry: How to Make Madam Moiselle Perfume (Akun 2).

Writes one short DIY recipe for an 'inspired by' Madam Moiselle perfume
to /output/entry.txt. Stdlib only. Gate: UTF-8 text of 1-280 characters.
"""

import os

ENTRY = (
    "Madam Moiselle, 30ml alcohol, drops: top bergamot 10, orange 8, "
    "mandarin 5, orange blossom 4; heart Turkish rose 6, jasmine 5, "
    "ylang ylang 4, mimosa 3; base patchouli 5, vanilla 4, vetiver 3, "
    "tonka 2, opoponax 2, white musk 3. Shake daily; age 21d dark; "
    "strain. Patch-test first."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
