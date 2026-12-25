"""Validate the two sanitized public configuration templates."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = (ROOT / "Configs/Loon-public.lcf", ROOT / "Configs/Surge-public.conf")
SENSITIVE = re.compile(
    r"(?i)(?:ca-p12|ca-passphrase|auth-key|http-api|policy-path)\\s*="
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|https?://[^,\\s]+:[^,\\s]+@"
    r"|[?&](?:token|secret|password|access_token|key)="
)

for path in FILES:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if any(line.lstrip().startswith("#") for line in lines):
        raise SystemExit(f"{path}: comments are not allowed")
    if SENSITIVE.search(text):
        raise SystemExit(f"{path}: sensitive configuration pattern")
    if "100.95.59.90" in text or "surge-optimized.conf" in text:
        raise SystemExit(f"{path}: private host remained")
    if not any(line == "[Rule]" for line in lines):
        raise SystemExit(f"{path}: missing Rule section")
    print(f"{path.name}: {len(text.encode())} bytes, {len(lines)} lines")

