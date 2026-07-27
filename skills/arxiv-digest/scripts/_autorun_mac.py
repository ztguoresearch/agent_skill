#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""macOS launchd 自动任务"""

import os
import subprocess

LABEL = "com.arxiv-digest.daily"
PLIST_PATH = os.path.expanduser(f"~/Library/LaunchAgents/{LABEL}.plist")
LOG_DIR = os.path.expanduser("~/arxiv-digest/logs")


def setup(field, hour, minute, python_bin, fetch_script):
    os.makedirs(LOG_DIR, exist_ok=True)
    plist = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>{LABEL}</string>
  <key>ProgramArguments</key>
  <array>
    <string>{python_bin}</string>
    <string>{fetch_script}</string>
    <string>--field</string><string>{field}</string>
    <string>--days</string><string>1</string>
    <string>--max</string><string>30</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>{hour}</integer>
    <key>Minute</key><integer>{minute}</integer>
  </dict>
  <key>StandardOutPath</key>
  <string>{LOG_DIR}/output.json</string>
  <key>StandardErrorPath</key>
  <string>{LOG_DIR}/error.log</string>
  <key>RunAtLoad</key><false/>
</dict>
</plist>"""

    os.makedirs(os.path.dirname(PLIST_PATH), exist_ok=True)

    # 如果已存在先卸载
    if os.path.exists(PLIST_PATH):
        subprocess.run(["launchctl", "unload", PLIST_PATH], capture_output=True)

    with open(PLIST_PATH, "w") as f:
        f.write(plist)

    result = subprocess.run(["launchctl", "load", PLIST_PATH],
                            capture_output=True, text=True)
    if result.returncode != 0:
        print(f"❌ launchctl load 失败：{result.stderr.strip()}")
        return

    print(f"✅ macOS 定时任务已配置")
    print(f"   触发时间：每天 {hour:02d}:{minute:02d}")
    print(f"   结果输出：{LOG_DIR}/output.json")
    print(f"   plist 位置：{PLIST_PATH}")
    print()
    print("⚠️  注意：Mac 睡眠期间不会触发。醒来后下次到点才会运行。")
    print("   若需要确保每天都跑，保持 Mac 开机或用 caffeinate -i 阻止睡眠。")


def remove():
    if not os.path.exists(PLIST_PATH):
        print("没有找到已有的定时任务。")
        return
    subprocess.run(["launchctl", "unload", PLIST_PATH], capture_output=True)
    os.remove(PLIST_PATH)
    print(f"✅ 已删除定时任务（{PLIST_PATH}）")
