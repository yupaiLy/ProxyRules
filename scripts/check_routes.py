"""Exercise the first matching domain rule in the published subscription order."""
from build import RECIPES, ROOT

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
    rules = custom + load_rules((g, ROOT / "Dist" / client / (g + ".list")) for g in groups)
    checks = {host: group for _, host, group in custom}
    checks.update(COMMON)
    checks.update(TESTS[client])
    for host, expected in checks.items():
        actual = match(rules, host)
        if actual != expected:
            raise SystemExit(f"{client}: {host} matched {actual}, expected {expected}")
    print(f"{client}: {len(checks)} domain checks passed")
