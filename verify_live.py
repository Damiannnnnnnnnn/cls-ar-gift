"""Compare important public GitHub Pages files byte-for-byte with the workspace."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen


root = Path(__file__).resolve().parent
base = "https://damiannnnnnnnnn.github.io/cls-ar-gift/"
files = (
    "index.html",
    "targets.mind",
    "assets/ADR_23_AR.mp4",
    "assets/qr_final.png",
    "poster_A3_final.png",
    "poster_A3_preview.png",
    "poster_A3_final.pdf",
    "assets/source/poster_A3_final_user.png",
)

for name in files:
    local = (root / name).read_bytes()
    with urlopen(base + name, timeout=45) as response:
        remote = response.read()
        if response.status != 200:
            raise SystemExit(f"{name}: HTTP {response.status}")
    local_hash = sha256(local).hexdigest()
    remote_hash = sha256(remote).hexdigest()
    if local_hash != remote_hash:
        raise SystemExit(f"{name}: public file does not match workspace ({len(remote)} bytes)")
    print(f"HTTP 200; identical: {name} ({len(remote)} bytes, SHA-256 {local_hash})")
