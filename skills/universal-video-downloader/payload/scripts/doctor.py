#!/usr/bin/env python3
"""
环境检查模块
"""

import argparse
import json
import os
import subprocess
from datetime import datetime


def check_ffmpeg() -> dict:
    try:
        result = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True)
        return {"installed": result.returncode == 0}
    except:
        return {"installed": False}


def check_ytdlp() -> dict:
    try:
        result = subprocess.run(["yt-dlp", "--version"], capture_output=True, text=True)
        return {"installed": result.returncode == 0, "version": result.stdout.strip() if result.stdout else "unknown"}
    except:
        return {"installed": False}


def check_python() -> dict:
    return {"version": f"{sys.version_info.major}.{sys.version_info.minor}"}


def main():
    parser = argparse.ArgumentParser(description="环境检查")
    parser.add_argument("--output", default="./downloads/", help="输出目录")
    args = parser.parse_args()
    
    os.makedirs(args.output, exist_ok=True)
    
    print("🔍 环境检查...")
    
    results = {
        "timestamp": datetime.now().isoformat(),
        "python": check_python(),
        "ffmpeg": check_ffmpeg(),
        "yt-dlp": check_ytdlp(),
        "ready": False
    }
    
    print(f"\n🐍 Python: {results['python']['version']}")
    print(f"🎬 FFmpeg: {'✅ 已安装' if results['ffmpeg']['installed'] else '❌ 未安装'}")
    print(f"📥 yt-dlp: {'✅ 已安装' + ' (' + results['yt-dlp'].get('version', '') + ')' if results['yt-dlp']['installed'] else '❌ 未安装'}")
    
    results["ready"] = all([results['ffmpeg']['installed'], results['yt-dlp']['installed']])
    
    if not results["ready"]:
        print("\n💡 安装缺失依赖:")
        if not results['ffmpeg']['installed']:
            print("   1. 安装 FFmpeg: https://ffmpeg.org/download.html")
        if not results['yt-dlp']['installed']:
            print("   2. 安装 yt-dlp: pip install yt-dlp")
    
    output_path = os.path.join(args.output, "doctor_report.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n📁 报告: {output_path}")


if __name__ == "__main__":
    main()