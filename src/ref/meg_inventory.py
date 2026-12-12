#!/usr/bin/env python3
"""List every file of pnpl/MegNIST on Hugging Face with its byte size.

usage: meg_inventory.py > results/inventory.json
Uses only the public HF tree API (no bulk download).
"""
import json
import sys
import urllib.request

REPO = "pnpl/MegNIST"
API = f"https://huggingface.co/api/datasets/{REPO}/tree/main?recursive=true&expand=false&limit=1000"


def fetch_tree():
    """Fetch all file entries in the Hugging Face dataset repository."""
    out = []
    url = API
    while url:
        with urllib.request.urlopen(url, timeout=60) as r:
            page = json.load(r)
            link = r.headers.get("Link", "")
        out.extend(
            {"path": e["path"], "size": e.get("lfs", {}).get("size", e.get("size", 0))}
            for e in page
            if e["type"] == "file"
        )
        url = None
        for part in link.split(","):
            if 'rel="next"' in part:
                url = part.split(";")[0].strip().strip("<>")
    return sorted(out, key=lambda x: x["path"])


def main():
    files = fetch_tree()
    total_bytes = sum(f["size"] for f in files)
    inv = {
        "repo": REPO,
        "total_files": len(files),
        "total_bytes": total_bytes,
        "files": files,
    }
    print(
        f"{REPO}: {len(files)} files, {total_bytes / 1e9:.2f} GB ({total_bytes / (1024**3):.2f} GiB)",
        file=sys.stderr,
    )
    json.dump(inv, sys.stdout, indent=2)


if __name__ == "__main__":
    main()
