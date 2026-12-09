"""Generator entri Make Fun Akun 2: How to Make Madam Moiselle Perfume.

Menulis entry.txt berisi resep parfum 279 karakter ke direktori output
yang ditunjuk MAKEFUN_OUTPUT_DIR (default /output). Stdlib saja.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Madam Moiselle, 30ml alcohol, drops: top bergamot 10, orange 8, "
    "mandarin 5, orange blossom 4; heart Turkish rose 6, jasmine 5, "
    "ylang ylang 4, mimosa 3; base patchouli 5, vanilla 4, vetiver 3, "
    "tonka 2, opoponax 2, white musk 3. Shake daily; age 21d dark; "
    "strain. Patch-test first."
)

MIN_LEN = 1
MAX_LEN = 280
EXPECTED_LEN = 279


def resolve_output_dir():
    """Ambil direktori output dari env, fallback ke /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw)


def check_entry(text):
    """Validasi entri sebelum ditulis: panjang dan isi wajib."""
    problems = []
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        problems.append("length %d outside %d-%d" % (len(text), MIN_LEN, MAX_LEN))
    if len(text) != EXPECTED_LEN:
        problems.append("length %d != expected %d" % (len(text), EXPECTED_LEN))
    if "Madam Moiselle" not in text:
        problems.append("missing perfume name")
    if "Patch-test first." not in text:
        problems.append("missing safety note")
    if "Shake daily" not in text:
        problems.append("missing shake instruction")
    if "age 21d dark" not in text:
        problems.append("missing aging instruction")
    if text.count(";") < 3:
        problems.append("expected at least 3 note-group separators")
    return problems


def write_entry():
    """Tulis entry.txt langsung (tanpa file temp) dengan mode 0644."""
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(target, 0o644)
    return target


def main():
    issues = check_entry(ENTRY)
    if issues:
        print("entry invalid: " + "; ".join(issues), file=sys.stderr)
        return 1
    target = write_entry()
    written = target.read_text(encoding="utf-8")
    if written != ENTRY:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    print("entry written to %s (%d chars)" % (target, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
