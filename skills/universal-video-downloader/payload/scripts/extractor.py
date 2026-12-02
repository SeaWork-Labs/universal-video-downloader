#!/usr/bin/env python3
"""
音视频提取模块
从已下载视频中提取音频、字幕、封面
"""

import argparse
import json
import os
import sys
import subprocess
from datetime import datetime


def extract_audio(video_path: str, output_path: str) -> str:
    """从视频中提取音频（MP3）"""
    print(f"🎵 提取音频: {os.path.basename(video_path)}")
    
    cmd = [
        "ffmpeg",
        "-i", video_path,
        "-q:a", "0",
        "-map", "a",
        output_path,
        "-y",
        "-loglevel", "error"
    ]
    subprocess.run(cmd, check=True)
    print(f"   ✅ 音频提取完成: {output_path}")
    return output_path


def extract_cover(video_path: str, output_path: str) -> str:
    """提取视频封面"""
    print(f"🖼️ 提取封面: {os.path.basename(video_path)}")
    
    cmd = [
        "ffmpeg",
        "-i", video_path,
        "-vframes", "1",
        "-q:v", "2",
        output_path,
        "-y",
        "-loglevel", "error"
    ]
    subprocess.run(cmd, check=True)
    print(f"   ✅ 封面提取完成: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(description="音视频提取")
    parser.add_argument("--video", help="视频文件路径")
    parser.add_argument("--url", help="视频链接（先下载再提取）")
    parser.add_argument("--audio", action="store_true", help="提取音频")
    parser.add_argument("--cover", action="store_true", help="提取封面")
    parser.add_argument("--output", default="./output/", help="输出目录")
    parser.add_argument("--config", default="config.yaml", help="配置文件")
    args = parser.parse_args()
    
    os.makedirs(args.output, exist_ok=True)
    
    if args.url and not args.video:
        # 先下载
        print(f"📥 先下载视频: {args.url}")
        cmd = [
            sys.executable,
            os.path.join(os.path.dirname(__file__), "downloader.py"),
            "--url", args.url,
            "--output", args.output
        ]
        subprocess.run(cmd, check=True)
        # 查找下载的视频文件（简化处理）
        # 实际应解析downloader的输出获取路径
        return
    
    if not args.video:
        print("❌ 请提供 --video 或 --url 参数")
        sys.exit(1)
    
    if not os.path.exists(args.video):
        print(f"❌ 视频文件不存在: {args.video}")
        sys.exit(1)
    
    basename = os.path.splitext(os.path.basename(args.video))[0]
    
    if args.audio:
        audio_path = os.path.join(args.output, f"{basename}.mp3")
        extract_audio(args.video, audio_path)
    
    if args.cover:
        cover_path = os.path.join(args.output, f"{basename}.jpg")
        extract_cover(args.video, cover_path)
    
    print("\n✅ 提取完成！")


if __name__ == "__main__":
    main()