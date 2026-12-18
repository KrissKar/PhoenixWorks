"""
Updates repo.json for a published release.

The release tag names the plugin and its version: "<Plugin>-v<version>", where <Plugin> is the
plugin's Name without spaces or its InternalName (FineMotion-v0.1.0, FuriganaReader-v0.9.2).
The release must have a .zip asset (the latest.zip DalamudPackager builds).

A normal release updates the stable and testing version and links; a pre-release only the
testing ones, so only users with testing builds turned on get it.
"""
import json
import os
import re
import sys
import time

tag = os.environ["TAG"]
zip_url = os.environ["ZIP_URL"]
prerelease = os.environ.get("PRERELEASE", "false") == "true"

match = re.fullmatch(r"(.+)-v(\d+(?:\.\d+){1,3})", tag)
if not match:
    sys.exit(f"Tag '{tag}' is not <Plugin>-v<version>, e.g. FineMotion-v0.1.0")
plugin, version = match.groups()
parts = version.split(".")
version = ".".join(parts + ["0"] * (4 - len(parts)))  # 0.1.0 -> 0.1.0.0

with open("repo.json", encoding="utf-8") as f:
    entries = json.load(f)

key = plugin.lower()
entry = next((e for e in entries
              if e["Name"].replace(" ", "").lower() == key or e["InternalName"].lower() == key), None)
if entry is None:
    sys.exit(f"No plugin named '{plugin}' in repo.json")

entry["TestingAssemblyVersion"] = version
entry["DownloadLinkTesting"] = zip_url
if not prerelease:
    entry["AssemblyVersion"] = version
    entry["DownloadLinkInstall"] = zip_url
    entry["DownloadLinkUpdate"] = zip_url
entry["LastUpdate"] = int(time.time())

with open("repo.json", "w", encoding="utf-8") as f:
    json.dump(entries, f, indent=2, ensure_ascii=False)
    f.write("\n")

print(f"{entry['Name']} -> {version} ({'testing' if prerelease else 'stable'}): {zip_url}")
