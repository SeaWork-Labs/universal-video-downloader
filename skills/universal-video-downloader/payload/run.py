#!/usr/bin/env python3
"""
全网视频下载神器 - 统一入口
"""

import argparse
import os
import sys
import subprocess
import json
import yaml
from datetime import datetime


def load_config():
    config_path = os.path.join(os.path.dirname(__file__), "config.yaml")
    if os.path.exists(config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    return {}


def download_video(url: str, quality: str, output_dir: str, config: dict):
    """下载单个视频"""
    print(f"📥 下载: {url}")
    cmd = [
        sys.executable,
        "scripts/downloader.py",
        "--url", url,
        "--quality", quality,
        "--output", output_dir,
        "--config", "config.yaml"
    ]
    subprocess.run(cmd, check=True)


def batch_download(file_path: str, quality: str, output_dir: str, config: dict):
    """批量下载"""
    print(f"📦 批量下载: {file_path}")
    cmd = [
        sys.executable,
        "scripts/downloader.py",
        "--batch", file_path,
        "--quality", quality,
        "--output", output_dir,
        "--config", "config.yaml"
    ]
    subprocess.run(cmd, check=True)


def extract_audio(url: str, output_dir: str, config: dict):
    """仅提取音频"""
    print(f"🎵 提取音频: {url}")
    cmd = [
        sys.executable,
        "scripts/extractor.py",
        "--url", url,
        "--audio",
        "--output", output_dir,
        "--config", "config.yaml"
    ]
    subprocess.run(cmd, check=True)


def check_environment(output_dir: str):
    """检查环境"""
    print("🔍 环境检查...")
    cmd = [
        sys.executable,
        "scripts/doctor.py",
        "--output", output_dir
    ]
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(description="全网视频下载神器")
    parser.add_argument("url", nargs="?", help="视频链接")
    parser.add_argument("--batch", help="批量链接文件")
    parser.add_argument("--audio", action="store_true", help="仅提取音频")
    parser.add_argument("--quality", default="1080p", help="画质: 360p/720p/1080p/4K/best")
    parser.add_argument("--output", default="./downloads/", help="输出目录")
    parser.add_argument("--check", action="store_true", help="检查环境")
    args = parser.parse_args()

    config = load_config()
    os.makedirs(args.output, exist_ok=True)
    
    print("=" * 60)
    print("📥 全网视频下载神器 v1.0")
    print("=" * 60)
    
    try:
        if args.check:
            check_environment(args.output)
            return
        
        if args.batch:
            batch_download(args.batch, args.quality, args.output, config)
        elif args.url and args.audio:
            extract_audio(args.url, args.output, config)
        elif args.url:
            download_video(args.url, args.quality, args.output, config)
        else:
            print("❌ 请提供视频链接或批量文件")
            print("   示例: python run.py https://www.douyin.com/video/xxxxx")
            sys.exit(1)
        
        print(f"\n✅ 完成！输出目录: {args.output}")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ 执行失败: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n⚠️ 用户中断")
        sys.exit(0)


if __name__ == "__main__":
    main()