#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
setup_autorun.py — 一键配置每日自动运行 arXiv 日报
====================================================

运行方式：
    python3 setup_autorun.py --field cv --hour 8 --minute 30

参数：
    --field   要追踪的领域（默认 cv）
    --hour    每天几点触发（24小时制，默认 8）
    --minute  几分触发（默认 0）
    --remove  传此参数则删除已有的定时任务

支持平台：macOS (launchd) / Linux (crontab) / Windows (Task Scheduler)
"""

import sys
import os
import argparse
import platform

# skill 脚本的绝对路径（setup 脚本和 fetch 脚本在同一目录）
SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
FETCH_SCRIPT = os.path.join(SCRIPT_DIR, "fetch_arxiv.py")
PYTHON_BIN  = sys.executable

def parse_args():
    p = argparse.ArgumentParser(description="配置 arXiv 日报每日自动任务")
    p.add_argument("--field",  default="cv",
                   help="追踪领域（cv/ml/nlp/ai/robotics/stats/image/bio/physics/math）")
    p.add_argument("--hour",   type=int, default=8,  help="触发小时（0-23，默认 8）")
    p.add_argument("--minute", type=int, default=0,  help="触发分钟（0-59，默认 0）")
    p.add_argument("--remove", action="store_true",  help="删除已有定时任务")
    return p.parse_args()


def main():
    args = parse_args()
    system = platform.system()  # 'Darwin' / 'Linux' / 'Windows'

    if system == "Darwin":
        from _autorun_mac import setup as setup_mac, remove as remove_mac
        if args.remove:
            remove_mac()
        else:
            setup_mac(args.field, args.hour, args.minute, PYTHON_BIN, FETCH_SCRIPT)

    elif system == "Linux":
        from _autorun_linux import setup as setup_linux, remove as remove_linux
        if args.remove:
            remove_linux()
        else:
            setup_linux(args.field, args.hour, args.minute, PYTHON_BIN, FETCH_SCRIPT)

    elif system == "Windows":
        from _autorun_windows import setup as setup_win, remove as remove_win
        if args.remove:
            remove_win()
        else:
            setup_win(args.field, args.hour, args.minute, PYTHON_BIN, FETCH_SCRIPT)

    else:
        print(f"❌ 不支持的平台：{system}")
        sys.exit(1)


if __name__ == "__main__":
    main()
