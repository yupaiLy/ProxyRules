"""Compile reviewed public sources into ordered Loon and Surge rule sets."""
import ipaddress
import json
import re
from pathlib import Path

from validate import ROOT, check_rules

SOURCES = json.loads((ROOT / "sources.json").read_text())
# The original URLs stay live for profiles imported before the shared feed.
RECIPES = {
    "Surge": {
        "Ads": "BanAD BanProgramAD",
        "Telegram": "Telegram V2Telegram",
        "TelegramIP": "TelegramIP",
        "Streaming": "YouTube V2Youtube Netflix BilibiliHMT",
        "LocalMedia": "Bilibili NetEaseMusic",
        "Services": "GoogleFCM Epic Origin Sony Steam Nintendo",
        "China": "LocalAreaNetwork UnBan GoogleCN SteamCN ChinaMedia ChinaDomain ChinaCompanyIp",
        "AppleCN": "AppleCN",
        "Proxy": "ProxyGFWlist",
        "OtherMedia": "ProxyMedia",
    },
    "Loon": {
        "Ads": "BanAD BanProgramAD",
        "Telegram": "Telegram V2Telegram",
        "TelegramIP": "TelegramIP",
        "Streaming": "YouTube V2Youtube ProxyMedia",
        "LocalServices": "NetEaseMusic Microsoft V2Microsoft V2Bing V2Onedrive V2MicrosoftPki V2Msn",
        "Proxy": "V2Google V2GooglePlay V2GoogleTrustServices ProxyGFWlist",
    },
}
SHARED = {
    "Ads": ("广告拦截", "BanAD BanProgramAD"),
    "Telegram": ("Telegram", "Telegram V2Telegram"),
    "TelegramIP": ("Telegram", "TelegramIP"),
    "Streaming": ("流媒体", "YouTube V2Youtube Netflix V2TikTok ProxyMedia"),
    "LocalServices": ("DIRECT", "Bilibili NetEaseMusic Microsoft V2Microsoft V2Bing V2Onedrive V2MicrosoftPki V2Msn"),
    "AppleCN": ("DIRECT", "AppleCN"),
    "Apple": ("DIRECT", "Apple V2Apple V2iCloud"),
    "Services": ("节点选择", "GoogleFCM Epic Origin Sony Steam Nintendo"),
    "China": ("DIRECT", "LocalAreaNetwork UnBan GoogleCN SteamCN ChinaMedia ChinaDomain ChinaCompanyIp"),
    "ChinaDomains": ("DIRECT", "ChinaDirect"),
    "Proxy": ("节点选择", "V2Google V2GooglePlay V2GoogleTrustServices ProxyGFWlist"),
    "Speedtest": ("自动选择", "Speedtest"),
    "ChinaIP": ("DIRECT", "ChinaCIDR"),
    "ChinaASN": ("DIRECT", "ChinaASN"),
}
RECIPES["Shared"] = {group: names for group, (_, names) in SHARED.items()}
LICENSES = {"V2Fly": "MIT", "ACL4SSR": "CC-BY-SA-4.0", "Sukka": "AGPL-3.0",
            "Loyalsoldier": "GPL-3.0", "ASN-China": "MIT"}
SAFE_REGEX = {
    r"^https?:\/\/int[\w-\.]+iqiyi\.com",
    r"^https?:\/\/www\.amazon\.com\/(Amazon-Video|gp\/video)\/",
}
# Known legacy typo in BanProgramAD. Drop it instead of generating an invalid domain.
SKIP = {"DOMAIN-SUFFIX,fc-.cdn.bcebos.com"}
LABEL = re.compile(r"[a-z0-9_](?:[a-z0-9_-]{0,61}[a-z0-9_])?")


def provider(name):
    if name in {"ChinaDirect", "ChinaCIDR"}:
        return "Loyalsoldier"
    if name == "ChinaASN":
        return "ASN-China"
    if name.startswith("V2"):
        return "V2Fly"
    return "Sukka" if name in {"AppleCN", "TelegramIP", "Speedtest"} else "ACL4SSR"


def path_for(name):
    return Path("Upstream") / provider(name) / (name + ".list")


def normalize(line):
    fields = line.split(",")
    if len(fields) not in (2, 3) or not fields[1]:
        raise ValueError("invalid field count")
    kind, value = fields[:2]
    if kind in ("IP-CIDR", "IP-CIDR6"):
        net = ipaddress.ip_network(value, strict=False)
        if net.version != (6 if kind == "IP-CIDR6" else 4):
            raise ValueError("wrong IP version")
        if net.prefixlen < 6 and str(net) != "224.0.0.0/4":
            raise ValueError("unexpected IP range")
        if fields[2:] not in ([], ["no-resolve"]):
            raise ValueError("invalid IP option")
        return f"{kind},{net},no-resolve"
    if len(fields) != 2:
        raise ValueError("policy field not permitted")
    if kind in ("DOMAIN", "DOMAIN-SUFFIX"):
        value = value.lower()
        if len(value) > 253 or not all(LABEL.fullmatch(x) for x in value.split(".")):
            raise ValueError("invalid domain")
    elif kind == "DOMAIN-KEYWORD":
        value = value.lower()
        if not re.fullmatch(r"[a-z0-9_.-]{3,128}", value):
            raise ValueError("invalid keyword")
    elif kind == "PROCESS-NAME":
        if value not in {"com.viu.pad", "com.viu.phone", "com.vuclip.viu"}:
            raise ValueError("unreviewed process")
    elif kind != "URL-REGEX" or value not in SAFE_REGEX:
        raise ValueError("unknown rule type or unreviewed regular expression")
    return kind + "," + value


def parse(name, text):
    rules = []
    for index, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith(("#", "//", ";")) or line in SKIP:
            continue
        if name == "ChinaASN":
            match = re.fullmatch(r"IP-ASN,(\d{1,10})", line.partition("//")[0].strip())
            if not match or not 1 <= int(match[1]) < 4294967295:
                raise ValueError(f"{name}:{index}: invalid ASN")
            rules.append(f"IP-ASN,{int(match[1])},no-resolve")
            continue
        if name == "ChinaDirect" and not line.startswith(("DOMAIN,", "DOMAIN-SUFFIX,")):
            raise ValueError(f"{name}:{index}: expected a domain")
        if name == "ChinaCIDR" and not line.startswith(("IP-CIDR,", "IP-CIDR6,")):
            raise ValueError(f"{name}:{index}: expected a network")
        if name == "Speedtest":
            line = "DOMAIN-SUFFIX," + line[1:] if line.startswith(".") else "DOMAIN," + line
        if provider(name) == "V2Fly":
            # Consume only the named file. For example, Microsoft includes GitHub.
            words = line.partition("#")[0].split()
            first = words[0]
            if first.startswith(("include:", "regexp:", "keyword:")):
                continue
            if not all(a.startswith("@") for a in words[1:]):
                raise ValueError(f"{name}:{index}: unexpected attribute")
            if "@ads" in words or "@telemetry" in words:
                continue
            kind = "DOMAIN" if first.startswith("full:") else "DOMAIN-SUFFIX"
            line = kind + "," + first.removeprefix("full:").removeprefix("domain:")
        try:
            rules.append(normalize(line))
        except ValueError as exc:
            raise ValueError(f"{name}:{index}: {exc}") from exc
    if not rules:
        raise ValueError(f"{name}: no usable rules")
    return list(dict.fromkeys(rules))


def custom_domains():
    check_rules()
    exact, suffix = set(), set()
    for path in (ROOT / "Rules").glob("*.list"):
        for line in path.read_text().splitlines():
            if line.startswith("DOMAIN"):
                kind, host = line.split(",")
                (exact if kind == "DOMAIN" else suffix).add(host)
    return exact, suffix


def covered(rule, exact, suffix):
    kind, host = rule.split(",")[:2]
    if kind not in {"DOMAIN", "DOMAIN-SUFFIX"}:
        return False
    if kind == "DOMAIN" and host in exact:
        return True
    while host:
        if host in suffix:
            return True
        host = host.partition(".")[2]
    return False


def build(sources):
    personal = custom_domains()
    files = {}
    counts = {}
    for client, recipes in RECIPES.items():
        seen = set()
        counts[client] = {}
        for group, names in recipes.items():
            result = []
            providers = sorted({provider(n) for n in names.split()})
            for name in names.split():
                for rule in sources[name]:
                    if client != "Surge" and rule.startswith(("PROCESS-NAME,", "URL-REGEX,")):
                        continue
                    if rule in seen or covered(rule, *personal):
                        continue
                    seen.add(rule)
                    result.append(rule)
            if not result:
                raise ValueError(f"{client}/{group}: empty output")
            credits = ", ".join(f"{p} ({LICENSES[p]})" for p in providers)
            header = [f"# {client} / {group} - {credits}",
                      "# Filtered and merged by ProxyRules. Sources and licenses:",
                      "# https://github.com/yupaiLy/ProxyRules/tree/main/LICENSES"]
            files[Path("Dist") / client / (group + ".list")] = "\n".join(header + result) + "\n"
            counts[client][group] = len(result)
    return files, counts


if __name__ == "__main__":
    parsed = {n: parse(n, (ROOT / path_for(n)).read_text()) for n in SOURCES}
    files, counts = build(parsed)
    for path, body in files.items():
        if (ROOT / path).read_text() != body:
            raise SystemExit(f"Stale generated file: {path}")
    print(counts)
