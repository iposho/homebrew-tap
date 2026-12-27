"""Update the cask from the latest stable FastPad release."""
from hashlib import sha256
from pathlib import Path
import json
import re
import urllib.request


def read(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read()


release = json.loads(read("https://api.github.com/repos/iposho/fastpad/releases/latest"))
tag = release["tag_name"]
if release["draft"] or release["prerelease"] or not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
    raise ValueError("Expected a stable release")

cask = Path("Casks/fastpad.rb")
source = cask.read_text()
current = re.search(r'^  version "([0-9.]+)"$', source, re.M)[1]
version = tag[1:]
if tuple(map(int, version.split("."))) < tuple(map(int, current.split("."))):
    raise ValueError("Refusing to downgrade FastPad")
name = f"FastPad-{version}.dmg"
digest = next(asset["digest"] for asset in release["assets"] if asset["name"] == name)
if current == version and digest == "sha256:" + re.search(r'^  sha256 "([a-f0-9]+)"$', source, re.M)[1]:
    print("FastPad is up to date")
    raise SystemExit(0)
if current == version:
    raise ValueError("Published DMG changed. Review the release manually.")

base = f"https://github.com/iposho/fastpad/releases/download/{tag}/"
checksum = sha256(read(base + name)).hexdigest()
if digest != "sha256:" + checksum or f"{checksum}  {name}" not in read(base + "SHA256SUMS").decode().splitlines():
    raise ValueError("DMG checksum mismatch")
source = source.replace(f'version "{current}"', f'version "{version}"')
source = re.sub(r'^  sha256 "[a-f0-9]+"$', f'  sha256 "{checksum}"', source, flags=re.M)
cask.write_text(source)
