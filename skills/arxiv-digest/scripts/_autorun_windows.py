#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Windows Task Scheduler 自动任务（需要管理员权限或当前用户权限）"""

import subprocess
import os

TASK_NAME = "arxiv-digest-daily"
LOG_DIR = os.path.join(os.path.expanduser("~"), "arxiv-digest", "logs")


def setup(field, hour, minute, python_bin, fetch_script):
    os.makedirs(LOG_DIR, exist_ok=True)
    log_file = os.path.join(LOG_DIR, "output.json")
    err_file = os.path.join(LOG_DIR, "error.log")

    # 先删除已有同名任务（忽略错误）
    subprocess.run(
        ["schtasks", "/delete", "/tn", TASK_NAME, "/f"],
        capture_output=True
    )

    # 用 PowerShell 包装：捕获 stdout 到 log_file
    ps_cmd = (
        f"& '{python_bin}' '{fetch_script}' --field {field} --days 1 --max 30 "
        f"| Out-File -FilePath '{log_file}' -Encoding utf8"
    )
    trigger = f"{hour:02d}:{minute:02d}"

    result = subprocess.run([
        "schtasks", "/create",
        "/tn", TASK_NAME,
        "/tr", f"powershell -NonInteractive -Command \"{ps_cmd}\"",
        "/sc", "DAILY",
        "/st", trigger,
        "/f",           # 强制覆盖
        "/rl", "HIGHEST",  # 用当前用户最高权限运行
    ], capture_output=True, text=True)

    if result.returncode != 0:
        print(f"❌ 创建任务失败：{result.stderr.strip()}")
        print("   提示：Windows 上可能需要以管理员身份运行此脚本。")
        return

    print(f"✅ Windows 定时任务已创建：{TASK_NAME}")
    print(f"   触发时间：每天 {trigger}")
    print(f"   结果输出：{log_file}")
    print()
    print("   查看任务：在任务计划程序中找 arxiv-digest-daily")
    print("   或命令行：schtasks /query /tn arxiv-digest-daily")


def remove():
    result = subprocess.run(
        ["schtasks", "/delete", "/tn", TASK_NAME, "/f"],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        print(f"✅ 已删除定时任务：{TASK_NAME}")
    else:
        print(f"没有找到任务 {TASK_NAME}，或删除失败：{result.stderr.strip()}")
