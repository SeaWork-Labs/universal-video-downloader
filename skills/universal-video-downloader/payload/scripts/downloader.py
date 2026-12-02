#!/usr/bin/env python3
"""
核心下载引擎 - 基于 yt-dlp + 平台专用解析器
"""

import argparse
import json
import os
import sys
import subprocess
from datetime import datetime


def sanitize_filename(name: str) -> str:
    """清理文件名"""
    for char in ['/', ':', '*', '?', '"', '<', '>', '|']:
        name = name.replace(char, '_')
    return name[:80]


def download_with_ytdlp(url: str, quality: str, output_dir: str) -> dict:
    """使用 yt-dlp 下载"""
    quality_map = {
        "360p": "bestvideo[height<=360][ext=mp4]+bestaudio[ext=m4a]/best[height<=360][ext=mp4]",
        "720p": "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]",
        "1080p": "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]",
        "4K": "bestvideo[height<=2160][ext=mp4]+bestaudio[ext=m4a]/best[height<=2160][ext=mp4]",
        "best": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]"
    }
    
    format_str = quality_map.get(quality, quality_map["1080p"])
    
    # 获取视频标题
    title_cmd = ["yt-dlp", "--print", "%(title)s", url]
    result = subprocess.run(title_cmd, capture_output=True, text=True)
    title = sanitize_filename(result.stdout.strip() if result.stdout else "video")
    
    video_dir = os.path.join(output_dir, title)
    os.makedirs(video_dir, exist_ok=True)
    
    # 下载
    cmd = [
        "yt-dlp",
        "-f", format_str,
        "--merge-output-format", "mp4",
        "-o", os.path.join(video_dir, "video.%(ext)s"),
        "--no-playlist",
        "--ignore-errors",
        url
    ]
    
    print(f"   📥 下载中: {title}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    return {
        "title": title,
        "output_dir": video_dir,
        "success": result.returncode == 0,
        "url": url,
        "quality": quality
    }


def main():
    parser = argparse.ArgumentParser(description="视频下载器")
    parser.add_argument("--url", help="视频链接")
    parser.add_argument("--batch", help="批量文件")
    parser.add_argument("--quality", default="1080p")
    parser.add_argument("--output", default="./downloads/")
    parser.add_argument("--config", default="config.yaml")
    args = parser.parse_args()
    
    os.makedirs(args.output, exist_ok=True)
    
    urls = []
    if args.url:
        urls = [args.url]
    elif args.batch:
        with open(args.batch, 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip()]
    
    results = []
    for url in urls:
        try:
            result = download_with_ytdlp(url, args.quality, args.output)
            results.append(result)
            if result["success"]:
                print(f"   ✅ 下载成功: {result['title']}")
            else:
                print(f"   ❌ 下载失败: {url}")
        except Exception as e:
            print(f"   ❌ 异常: {e}")
    
    report_path = os.path.join(args.output, "download_report.json")
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump({
            "timestamp": datetime.now().isoformat(),
            "total": len(urls),
            "success": sum(1 for r in results if r["success"]),
            "results": results
        }, f, indent=2, ensure_ascii=False)
    
    print(f"\n📁 报告: {report_path}")


if __name__ == "__main__":
    main()