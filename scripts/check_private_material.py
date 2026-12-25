"""Inspect the Git index, including force-added files, without logging their contents."""
import hashlib
import re
import subprocess
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1]
    entries = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=root)
    restricted = re.compile(
        rb"business[ ._-]*plan|financial[ ._-]*(forecast|projection)|franchise[ ._-]*fee"
        rb"|(^|/)(confidential|private|internal|financials)(/|$)"
        rb"|\.(bundle|xls[xm]?|ods|numbers)$", re.I
    )
    for entry in entries.split(b"\0"):
        if not entry:
            continue
        meta, name = entry.split(b"\t", 1)
        oid = meta.split()[1]
        if restricted.search(name):
            raise SystemExit("Restricted filename in index. Review staged paths before committing.")
        if meta.startswith(b"160000 "):
            continue
        data = subprocess.check_output(["git", "cat-file", "blob", oid], cwd=root)
        if hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest() == "1bea8feae4b8c4610b1da8cba07a1a82972392aa4dab677f651b2e69e326437b":
            raise SystemExit("Private material detected. Review staged files and remove the document from Git.")


if __name__ == "__main__":
    check()
