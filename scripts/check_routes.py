"""Exercise the first matching domain rule in the published subscription order."""
from build import RECIPES, ROOT, SHARED

COMMON = {
    "api.telegram.org": "Telegram",
    "t.me": "Telegram",
    "www.youtube.com": "Streaming",
    "i.ytimg.com": "Streaming",
    "www.netflix.com": "Streaming",
    "www.google.com": "Proxy",
    "api.github.com": "Proxy",
    "raw.githubusercontent.com": "Proxy",
    "doubleclick.net": "Ads",
}
TESTS = {
    "Shared": {
        "www.spotify.com": "Streaming", "www.tiktok.com": "Streaming",
        "www.icloud.com": "Apple", "www.apple.com": "Apple",
        "login.live.com": "LocalServices", "www.microsoft.com": "LocalServices",
        "store.steampowered.com": "Services", "web.telegram.org": "Telegram",
        "copilot.microsoft.com": "OverseasAI", "api2.cursor.sh": "OverseasAI",
        "gemini.google.com": "GoogleAI", "api.openai.com": "OpenAI",
        "api.anthropic.com": "Anthropic", "chat.deepseek.com": "Direct",
    },
    "Surge": {
        "www.baidu.com": "China",
        "www.qq.com": "China",
        "dl.google.com": "China",
        "store.steampowered.com": "Services",
        "www.apple.com.cn": "China",
        "music.163.com": "LocalMedia",
    },
    "Loon": {
        "login.live.com": "LocalServices",
        "music.163.com": "LocalServices",
        "www.spotify.com": "Streaming",
        "www.facebook.com": "Proxy",
    },
}


def load_rules(files):
    rules = []
    for group, path in files:
        for line in path.read_text().splitlines():
            if line.startswith("DOMAIN"):
                kind, value = line.split(",")
                rules.append((kind, value, group))
    return rules


def match(rules, host):
    for kind, value, group in rules:
        if kind == "DOMAIN-KEYWORD" and value in host:
            return group
        if kind == "DOMAIN-SUFFIX" and host.endswith("." + value):
            return group
        if host == value:
            return group
    return None


for client, groups in RECIPES.items():
    custom = load_rules((p.stem, p) for p in sorted((ROOT / "Rules").glob("*.list")))
    generated = load_rules((g, ROOT / "Dist" / client / (g + ".list")) for g in groups)
    rules = custom + generated
    checks = {host: group for _, host, group in custom}
    checks.update(COMMON)
    checks.update(TESTS[client])
    for host, expected in checks.items():
        actual = match(rules, host)
        if actual != expected:
            raise SystemExit(f"{client}: {host} matched {actual}, expected {expected}")
    print(f"{client}: {len(checks)} domain checks passed")
    if client == "Shared":
        samples = (ROOT / "scripts/domestic.txt").read_text().splitlines()
        hosts = {row for row in samples if row and not row.startswith("#")}
        if len(hosts) < 240:
            raise SystemExit("Incomplete domestic checks")
        for host in hosts:
            group = match(rules, host)
            if group != "Direct" and (group not in SHARED or SHARED[group][0] != "DIRECT"):
                raise SystemExit(f"{host} matched {group}, expected DIRECT")
        print(f"Shared: {len(hosts)} domestic checks passed")
