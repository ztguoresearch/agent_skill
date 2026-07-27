#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Linux crontab 自动任务"""

import subprocess
import os

MARKER = "# arxiv-digest-daily"
LOG_DIR = os.path.expanduser("~/arxiv-digest/logs")


def _get_crontab():
    result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    # returncode=1 且 stderr 含 "no crontab" 表示空，不是报错
    if result.returncode != 0 and "no crontab" not in result.stderr:
        raise RuntimeError(result.stderr.strip())
    return result.stdout


def _set_crontab(content):
    proc = subprocess.run(["crontab", "-"], input=content, text=True,
                          capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip())


def setup(field, hour, minute, python_bin, fetch_script):
    os.makedirs(LOG_DIR, exist_ok=True)
    log_file = f"{LOG_DIR}/output.json"

    existing = _get_crontab()
    # 移除旧条目
    lines = [l for l in existing.splitlines() if MARKER not in l]

    new_line = (f"{minute} {hour} * * * "
                f"{python_bin} {fetch_script} --field {field} --days 1 --max 30 "
                f"> {log_file} 2>> {LOG_DIR}/error.log {MARKER}")
    lines.append(new_line)
    _set_crontab("\n".join(lines) + "\n")

    print(f"✅ Linux crontab 定时任务已配置")
    print(f"   触发时间：每天 {hour:02d}:{minute:02d}（本机时区）")
    print(f"   结果输出：{log_file}")
    print()
    print("   查看当前 crontab：crontab -l")


def remove():
    existing = _get_crontab()
    lines = [l for l in existing.splitlines() if MARKER not in l]
    _set_crontab("\n".join(lines) + "\n")
    print("✅ 已删除 arxiv-digest 定时任务")
