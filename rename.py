"""Preview, then apply, a find-and-replace across file names."""
import argparse, re
from pathlib import Path


def plan(folder, pattern, replacement):
    files = sorted(p for p in Path(folder).iterdir() if p.is_file())
    moves = [(p, p.with_name(re.sub(pattern, replacement, p.name))) for p in files]
    moves = [(a, b) for a, b in moves if a != b]
    targets = [b for _, b in moves]
    if len(set(targets)) != len(targets) or any(t.exists() for t in targets):
        raise ValueError("two files would get the same name, or a name is already taken")
    return moves


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    p.add_argument("pattern", help="regular expression")
    p.add_argument("replacement")
    p.add_argument("--apply", action="store_true", help="really rename")
    a = p.parse_args()
    for old, new in plan(a.folder, a.pattern, a.replacement):
        print(f"{old.name} -> {new.name}")
        if a.apply:
            old.rename(new)
    if not a.apply:
        print("Preview only. Add --apply to rename.")


if __name__ == "__main__":
    main()
