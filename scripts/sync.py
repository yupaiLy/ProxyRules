"""Refresh the entire reviewed source set. Publish only a fully validated batch."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import subprocess

from build import ROOT, SOURCES, LICENSES, build, parse, path_for, provider
from validate import SENSITIVE, check_files

PREFIX = {
    "ACL4SSR": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/",
    "V2Fly": "https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/",
    "Sukka": "https://ruleset.skk.moe/List/",
    "Loyalsoldier": "https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/ruleset/",
    "ASN-China": "https://raw.githubusercontent.com/missuo/ASN-China/main/",
}
LIMIT = 4 * 1024 * 1024


def fetch(name):
    url = SOURCES[name]
    prefix = PREFIX[provider(name)]
    if not url.startswith(prefix) or ".." in url or not re.fullmatch(r"[\w./-]+", url[len(prefix):]):
        raise ValueError(f"{name}: unexpected URL")
    data = subprocess.check_output([
        "curl", "-q", "--fail", "--silent", "--show-error", "--proto", "=https",
        "--retry", "2", "--retry-all-errors", "--connect-timeout", "10",
        "--max-time", "30", "--max-filesize", str(LIMIT), url,
    ], timeout=105)
    text = data.decode("utf-8-sig").replace("\r\n", "\n").rstrip() + "\n"
    if SENSITIVE.search(text) or "\x00" in text:
        raise ValueError(f"{name}: rejected file content")
    if provider(name) == "Sukka" and "# License: AGPL 3.0" not in text:
        raise ValueError(f"{name}: check upstream license")
    return name, text


def check_delta(name, before, after):
    if len(after) < len(before) * 0.8 or len(after) > len(before) * 1.5:
        raise ValueError(f"{name}: suspicious count {len(before)} -> {len(after)}")
    if len(set(before) - set(after)) > max(4, len(before) * 0.3):
        raise ValueError(f"{name}: too many replaced entries")


def content_timestamp(previous):
    match = re.search(r"最近一次内容更新为 ([^，\\n]+)，", previous)
    if not match:
        raise ValueError("missing content update timestamp")
    return match.group(1)


def update_readme(previous, counts, checked_timestamp, updated_timestamp):
    title = "<!-- sync:start -->"
    end = "<!-- sync:end -->"
    if previous.count(title) != 1 or previous.count(end) != 1:
        raise ValueError("missing README markers")
    lines = [title, f"最近一次检查为 {checked_timestamp}。",
             f"最近一次内容更新为 {updated_timestamp}，共跟踪 {len(SOURCES)} 个源文件。",
             "", "| 客户端 | 订阅 | 规则数 |", "| --- | --- | ---: |"]
    for group, count in counts["Shared"].items():
        lines.append(f"| Loon 和 Surge | [{group}](Dist/Shared/{group}.list) | {count} |")
    lines.extend(["", "| 上游文件 | 许可 |", "| --- | --- |"])
    for name, url in SOURCES.items():
        origin = provider(name)
        lines.append(f"| [{origin} / {name}]({url}) | [{LICENSES[origin]}](LICENSES/{origin}.txt) |")
    return previous.split(title)[0] + "\n".join(lines) + "\n" + end + previous.split(end)[1]


def sync(offline):
    check_files()
    if offline:
        incoming = {n: (ROOT / path_for(n)).read_text() for n in SOURCES}
    else:
        with ThreadPoolExecutor(max_workers=5) as pool:
            incoming = dict(pool.map(fetch, SOURCES))

    pending = {}
    parsed = {}
    for name, text in incoming.items():
        path = ROOT / path_for(name)
        rows = parse(name, text)
        if path.exists():
            old = parse(name, path.read_text())
            check_delta(name, old, rows)
            if rows == old:
                parsed[name] = old
                continue
        parsed[name] = rows
        pending[path] = text

    outputs, counts = build(parsed)
    for relative, body in outputs.items():
        path = ROOT / relative
        if path.exists():
            if path.read_text() == body:
                continue
            old = [x for x in path.read_text().splitlines() if not x.startswith("#")]
            check_delta(str(relative), old, [x for x in body.splitlines() if not x.startswith("#")])
        pending[path] = body
    print(json.dumps(counts, indent=2))
    beijing = timezone(timedelta(hours=8), name="北京时间")
    timestamp = datetime.now(beijing).strftime("%Y-%m-%d %H:%M 北京时间")
    readme = ROOT / "README.md"
    previous_readme = readme.read_text()
    updated_timestamp = timestamp if pending else content_timestamp(previous_readme)
    pending[readme] = update_readme(previous_readme, counts, timestamp, updated_timestamp)
    for path, text in pending.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        temp = path.with_suffix(".tmp")
        temp.write_text(text, encoding="utf-8")
        os.replace(temp, path)
    check_files()
    print(f"Updated {len(pending)} files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="Build using checked-in snapshots")
    sync(parser.parse_args().offline)
