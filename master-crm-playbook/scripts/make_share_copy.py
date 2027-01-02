#!/usr/bin/env python3
"""Build a clean copy for someone else. Usage: make_share_copy.py FOLDER OUTPUT_FOLDER"""
import pathlib
import re
import shutil
import sys
import zipfile

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from check_playbook import check

NAME = "master-crm-playbook"


def private_words(root):
    text = (root / "references/my-setup.md").read_text(encoding="utf-8")
    tail = text.split("## Private words", 1)[-1].split(":", 1)[-1]
    return [w.strip() for w in tail.replace("\n", ",").split(",") if w.strip()]


def build(src, out):
    src, out = pathlib.Path(src).resolve(), pathlib.Path(out).resolve()
    words = private_words(src)
    dst = out / NAME
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "run*.json", "*.skill"))
    shutil.copy(dst / "assets/blank-setup.md", dst / "references/my-setup.md")
    shutil.copy(dst / "assets/blank-rules.md", dst / "references/my-rules.md")
    skill = dst / "SKILL.md"
    text = re.sub(r"^name: .+$", f"name: {NAME}", skill.read_text(encoding="utf-8"), count=1, flags=re.M)
    skill.write_text(re.sub(r"(?m)^(description: .*?) Replaces [\w-]+\.$", r"\1", text), encoding="utf-8")

    problems = check(dst, share=True)
    for f in dst.rglob("*"):
        if f.is_file():
            low = f.read_text(encoding="utf-8", errors="ignore").lower()
            problems += [f"{f.relative_to(dst)}: private word '{w}'" for w in words
                         if re.search(r"(?<![a-z0-9])" + re.escape(w.lower()), low)]
    if problems:
        shutil.rmtree(dst)
        return None, problems
    target = out / f"{NAME}.skill"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(dst.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out).as_posix())
    return target, []


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    made, issues = build(sys.argv[1], sys.argv[2])
    if issues:
        sys.exit("NOT BUILT\n" + "\n".join("FAIL " + i for i in issues))
    print(f"PASS: clean copy at {made}")
