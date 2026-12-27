"""Validate public templates against the same ordered set of subscriptions."""
import re

from build import SHARED
from validate import PUBLIC_NODE_PLACEHOLDER, ROOT, check_files

BASE = "https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/"
NOTE = "# 将下一行的示例网址替换为自己的节点订阅地址。"
PERSONAL = {"Direct": "DIRECT", "OpenAI": "OpenAI", "Anthropic": "Anthropic",
            "GoogleAI": "Google AI", "OverseasAI": "海外 AI"}
EXPECTED = [(BASE + f"Rules/{name}.list", policy) for name, policy in PERSONAL.items()]
EXPECTED.extend((BASE + f"Dist/Shared/{name}.list", policy)
                for name, (policy, _) in SHARED.items())

check_files()
for filename in ("Loon-public.lcf", "Surge-public.conf"):
    text = (ROOT / "Configs" / filename).read_text()
    lines = text.splitlines()
    comments = [line for line in lines if line.lstrip().startswith(("#", ";", "//"))]
    if comments != [NOTE] or text.count(PUBLIC_NODE_PLACEHOLDER) != 1:
        raise SystemExit(f"{filename}: expected a single subscription and instruction")
    if PUBLIC_NODE_PLACEHOLDER not in lines[lines.index(NOTE) + 1]:
        raise SystemExit(f"{filename}: misplaced subscription instruction")
    rule = text.split("[Rule]\n")[1].split("\n[")[0].strip().splitlines()
    if filename.endswith(".lcf"):
        nodes = text.split("[Remote Proxy]\n")[1].split("\n[")[0].strip().splitlines()
        if nodes != [NOTE, f"节点订阅 = {PUBLIC_NODE_PLACEHOLDER}, enabled=true"]:
            raise SystemExit("Unexpected Loon proxy subscription")
        remote = text.split("[Remote Rule]\n")[1].strip().splitlines()
        expected = [f"{url}, policy={policy}, tag=" +
                    ("PR-" if "/Dist/" in url else "ProxyRules-") +
                    url.split("/")[-1].split(".")[0] + ", enabled=true" for url, policy in EXPECTED]
        end = "FINAL,漏网之鱼"
    else:
        if re.findall(r"policy-path\s*=\s*([^,\s]+)", text) != [PUBLIC_NODE_PLACEHOLDER]:
            raise SystemExit("Unexpected Surge proxy subscription")
        remote = [line for line in rule if line.startswith("RULE-SET,")
                  and line not in {"RULE-SET,LAN,DIRECT,no-resolve", "RULE-SET,SYSTEM,DIRECT,no-resolve"}]
        expected = [f"RULE-SET,{url},{policy},update-interval=21600" +
                    (",no-resolve" if "/Dist/" in url else "") for url, policy in EXPECTED]
        remote = [line.replace('"', '') for line in remote]
        end = "FINAL,漏网之鱼,dns-failed"
    if remote != expected or rule[-2:] != ["GEOIP,CN,DIRECT", end]:
        raise SystemExit(f"{filename}: subscriptions, order, policy or fallback changed")
    print(f"{filename}: {len(remote)} subscriptions verified")

