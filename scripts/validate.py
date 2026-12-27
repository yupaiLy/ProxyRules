"""Check public domain lists and flag accidental profile or credential uploads."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_NODE_PLACEHOLDER = "https://example.com/replace-with-your-node-subscription"
REQUIRED = {"Direct", "OpenAI", "Anthropic", "GoogleAI", "OverseasAI"}
LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
SENSITIVE = re.compile(
    r"(?i)(?:ca-p12|ca-passphrase|auth-key|http-api|password|policy-path)\s*="
    r"|[?&](?:access_token|token|key|secret|password)="
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[a-zA-Z0-9]{30,}|github_pat_\w{40,}"
    r"|https?://[^/\s]+:[^/\s]+@"
)


def check_files():
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if rel.parts[0] == ".git" or "__pycache__" in rel.parts:
            continue
        if path.is_symlink():
            sys.exit(f"{rel}: unexpected symlink")
        if not path.is_file():
            continue
        if path.suffix == ".png" and rel.parts[0] == "Icons":
            if not path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
                sys.exit(f"{rel}: invalid PNG")
            continue
        public_config = rel.as_posix() in {
            "Configs/Loon-public.lcf",
            "Configs/Surge-public.conf",
        }
        if path.suffix.lower() in {".lcf", ".conf", ".p12", ".key", ".pem", ".env", ".zip"} and not public_config:
            sys.exit(f"{rel}: private file type")
        content = path.read_text(encoding="utf-8")
        if rel.as_posix() == "Configs/Surge-public.conf":
            content = re.sub(r"policy-path\s*=\s*" + re.escape(PUBLIC_NODE_PLACEHOLDER) + ",", "", content, count=1)
        if SENSITIVE.search(content):
            sys.exit(f"{rel}: possible credential or subscription")


def check_rules():
    files = sorted((ROOT / "Rules").iterdir())
    missing = REQUIRED - {p.stem for p in files}
    if missing:
        sys.exit(f"Missing rule lists: {sorted(missing)}")
    domains = {}
    suffixes = {}
    for path in files:
        if not re.fullmatch(r"[A-Za-z0-9_-]+\.list", path.name):
            sys.exit(f"Unexpected file: {path.name}")
        count = 0
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line or line.startswith("#"):
                continue
            where = f"{path.name}:{number}"
            kind, _, host = line.partition(",")
            if kind not in {"DOMAIN", "DOMAIN-SUFFIX"}:
                sys.exit(f"{where}: unknown rule type")
            labels = host.split(".")
            if (len(host) > 253 or len(labels) < 2 or not labels[-1].isalpha()
                    or labels[-1] in {"local", "lan", "home", "internal", "test", "localhost"}
                    or not all(LABEL.fullmatch(label) for label in labels)):
                sys.exit(f"{where}: invalid or local domain")
            if host in domains:
                sys.exit(f"{where}: duplicate or conflicting domain at {domains[host]}")
            domains[host] = where
            if kind == "DOMAIN-SUFFIX":
                suffixes[host] = where
            count += 1
        if not count:
            sys.exit(f"{path.name}: empty list")
        print(f"{path.name}: {count}")
    for host, where in domains.items():
        parent = host.partition(".")[2]
        while parent:
            if parent in suffixes:
                sys.exit(f"{where}: covered by {suffixes[parent]}")
            parent = parent.partition(".")[2]
    print(f"Validated {len(domains)} rules")


if __name__ == "__main__":
    check_files()
    check_rules()
