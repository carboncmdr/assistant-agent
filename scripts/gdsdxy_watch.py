#!/usr/bin/env python3
"""盯招聘公告栏目有没有新公告（递补 / 面试名单），发现就推飞书。

为什么：某次招聘笔试排名刚好在入围线外一名，递补只能靠学校官网发公告——
公告一出就要知道，晚一步可能错过复审 / 面试。人工每天刷不现实，交给定时任务。

用法：
  python3 scripts/gdsdxy_watch.py poll            # 巡检一次（launchd 每 30 分钟调）
  python3 scripts/gdsdxy_watch.py poll --dry-run  # 只打印，不发飞书、不写状态
  python3 scripts/gdsdxy_watch.py status          # 看当前窗口、已见条目数

配置（本机私有，不进 git）：docs/apply/jobs/gdsdxy-watch.json
  {
    "column_url": "https://www.gdsdxy.edu.cn/html/964/",
    "feishu_open_id": "ou_xxx",
    "window_start": "2026-12-30 09:00",
    "window_end": "2027-01-09 23:59",
    "keywords": ["面试", "递补", "资格复审", "成绩"],
    "first_remind_at": "2026-12-31 12:00",
    "first_remind_text": "资格复审今天上午已结束，去看面试名单 / 有没有空缺需要递补",
    "state_file": "docs/apply/jobs/gdsdxy-watch-state.json"
  }

窗口外直接退出（不联网、不发消息）；到期不会自己卸载，停在窗口外空转。
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG = ROOT / "docs" / "apply" / "jobs" / "gdsdxy-watch.json"
LOG_FILE = ROOT / "docs" / "apply" / "jobs" / "gdsdxy-watch.log"

FEISHU_ENV = {
    "NO_PROXY": "feishu.cn,.feishu.cn,larksuite.com,.larksuite.com",
    "no_proxy": "feishu.cn,.feishu.cn,larksuite.com,.larksuite.com",
}


def log(msg: str) -> None:
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    print(line)
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def find_lark_cli() -> str:
    for cand in (
        os.environ.get("LARK_CLI"),
        str(Path.home() / ".local" / "bin" / "lark-cli"),
        "/opt/homebrew/bin/lark-cli",
        "/usr/local/bin/lark-cli",
    ):
        if cand and Path(cand).is_file():
            return cand
    return "lark-cli"


def send_feishu(open_id: str, text: str, idem: str | None = None) -> bool:
    cmd = [find_lark_cli(), "im", "+messages-send", "--as", "bot", "--user-id", open_id, "--text", text]
    if idem:
        cmd += ["--idempotency-key", idem[:50]]
    env = {**os.environ, **FEISHU_ENV}
    env["PATH"] = f"{Path.home() / '.local' / 'bin'}:/opt/homebrew/bin:" + env.get("PATH", "")
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=45, env=env)
    except (subprocess.TimeoutExpired, OSError) as e:
        log(f"飞书发送异常：{e}")
        return False
    if r.returncode != 0:
        log(f"飞书发送失败 rc={r.returncode} {r.stderr.strip()[:300]}")
        return False
    log(f"飞书已发送：{text[:60]}")
    return True


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (watch)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
    for enc in ("utf-8", "gbk", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="ignore")


LINK_RE = re.compile(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', re.S | re.I)


def parse_items(page: str) -> list[dict]:
    out, seen = [], set()
    for href, inner in LINK_RE.findall(page):
        title = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        if len(title) < 8 or not re.search(r"/content-\d+\.html$", href):
            continue
        url = href if href.startswith("http") else f"https://www.gdsdxy.edu.cn{href}"
        if url in seen:
            continue
        seen.add(url)
        out.append({"url": url, "title": title})
    return out


def parse_time(s: str) -> float:
    return time.mktime(time.strptime(s, "%Y-%m-%d %H:%M"))


def load_state(path: Path, now: float) -> dict:
    if path.is_file():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass
    return {"seen": [], "created": now, "first_remind_sent": False}


def save_state(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def _state_path(cfg: dict) -> Path:
    p = Path(cfg.get("state_file") or "docs/apply/jobs/gdsdxy-watch-state.json")
    return p if p.is_absolute() else ROOT / p


def cmd_poll(args) -> int:
    cfg_path = Path(args.config).expanduser()
    if not cfg_path.is_file():
        log(f"缺配置文件 {cfg_path}")
        return 2
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    state_path = _state_path(cfg)

    now = time.time()
    start, end = parse_time(cfg["window_start"]), parse_time(cfg["window_end"])
    if now < start or now > end:
        return 0  # 窗口外：不联网、不发消息

    state = load_state(state_path, now)
    seen = set(state.get("seen", []))
    sent_any = False

    # ① 定点「去看一眼」提醒（资格复审结束后发一次）
    remind_at = cfg.get("first_remind_at")
    if remind_at and not state.get("first_remind_sent") and now >= parse_time(remind_at):
        text = cfg.get("first_remind_text") or "该去看公告了"
        if args.dry_run:
            log(f"[dry-run] 定点提醒：{text}")
        elif send_feishu(cfg["feishu_open_id"], text, "gdsdxy-first-remind"):
            state["first_remind_sent"] = True
            sent_any = True

    # ② 抓栏目页，找新公告
    try:
        page = fetch(cfg["column_url"])
    except Exception as e:  # noqa: BLE001
        log(f"抓取失败：{e}")
        return 1
    items = parse_items(page)
    keywords = cfg.get("keywords") or ["面试", "递补", "资格复审"]
    baseline = not state.get("seen")

    for it in items:
        if it["url"] in seen:
            continue
        hit = any(k in it["title"] for k in keywords)
        if baseline:
            # 首次运行只认「面试 / 递补」两类关键公告（成绩 / 复审公告是已知的，不重复推），
            # 且只看窗口期之后公布的（url 里带日期），避免把历史公告一次推爆
            hit = ("面试" in it["title"] or "递补" in it["title"]) and (
                "/2026-12-3" in it["url"] or "/2027-01" in it["url"]
            )
        if hit:
            text = f"招聘公告更新：{it['title']}\n{it['url']}"
            if args.dry_run:
                log(f"[dry-run] 推送：{text}")
            else:
                idem = "gdsdxy-" + hashlib.sha1(it["url"].encode()).hexdigest()[:16]
                if send_feishu(cfg["feishu_open_id"], text, idem):
                    sent_any = True
        seen.add(it["url"])

    state["seen"] = sorted(seen)
    state["last_poll"] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now))
    if not args.dry_run:
        save_state(state_path, state)
    log(f"巡检完成：栏目 {len(items)} 条，累计已见 {len(state['seen'])} 条，{'已推送' if sent_any else '无新消息'}")
    return 0


def cmd_status(args) -> int:
    cfg_path = Path(args.config).expanduser()
    if not cfg_path.is_file():
        print(f"缺配置文件 {cfg_path}")
        return 2
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    state_path = _state_path(cfg)
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.is_file() else {}
    now = time.time()
    in_win = parse_time(cfg["window_start"]) <= now <= parse_time(cfg["window_end"])
    print(f"窗口：{cfg['window_start']} → {cfg['window_end']}（当前{'在窗口内' if in_win else '在窗口外'}）")
    print(f"定点提醒：{cfg.get('first_remind_at')}，已发={state.get('first_remind_sent', False)}")
    print(f"上次巡检：{state.get('last_poll', '（还没跑过）')}")
    print(f"已见条目：{len(state.get('seen', []))} 条")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default=str(DEFAULT_CONFIG))
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("poll", help="巡检一次")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(fn=cmd_poll)
    s = sub.add_parser("status", help="查看状态")
    s.set_defaults(fn=cmd_status)
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
