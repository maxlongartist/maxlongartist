"""Compare selected Chrome extension declarations locally. Exit 1 for additions."""
import json
from pathlib import Path
import sys


def declarations(manifest):
    if manifest.get("manifest_version") != 3:
        raise ValueError("Expected a Manifest V3 document")
    fields = ("permissions", "optional_permissions", "host_permissions",
              "optional_host_permissions")
    entries = {(field, value) for field in fields for value in manifest.get(field, [])}
    for script in manifest.get("content_scripts", []):
        entries.update(("content_scripts.matches", value) for value in script["matches"])
    return entries


def compare(before, after):
    old, new = declarations(before), declarations(after)
    return sorted(new - old), sorted(old - new)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        base = {"manifest_version": 3, "optional_permissions": ["tabs"]}
        candidate = {"manifest_version": 3, "permissions": ["tabs"],
                     "content_scripts": [{"matches": ["https://*.example.org/*"]}]}
    elif len(sys.argv) == 3:
        base, candidate = (json.loads(Path(p).read_text(encoding="utf8")) for p in sys.argv[1:])
    else:
        sys.exit("Usage: python3 permissions.py [before.json after.json]")
    added, removed = compare(base, candidate)
    for sign, rows in [("+", added), ("-", removed)]:
        for row in rows:
            print(sign, json.dumps(row))
    sys.exit(int(bool(added)))
