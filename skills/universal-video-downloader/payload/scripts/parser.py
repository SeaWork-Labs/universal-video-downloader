#!/usr/bin/env python3
"""
平台解析与路由模块
自动识别视频链接来自哪个平台，路由到对应的解析器
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime


class PlatformParser:
    """平台解析器"""
    
    # 平台域名映射
    PLATFORMS = {
        "douyin": {
            "domains": ["douyin.com", "iesdouyin.com"],
            "name": "抖音",
            "icon": "🎵"
        },
        "bilibili": {
            "domains": ["bilibili.com", "b23.tv"],
            "name": "B站",
            "icon": "📺"
        },
        "xiaohongshu": {
            "domains": ["xiaohongshu.com", "xhscdn.com"],
            "name": "小红书",
            "icon": "📕"
        },
        "wechat_channel": {
            "domains": ["weixin.qq.com", "wechat.com"],
            "name": "视频号",
            "icon": "💬"
        },
        "kuaishou": {
            "domains": ["kuaishou.com", "gifshow.com"],
            "name": "快手",
            "icon": "🎬"
        },
        "youtube": {
            "domains": ["youtube.com", "youtu.be"],
            "name": "YouTube",
            "icon": "▶️"
        },
        "tiktok": {
            "domains": ["tiktok.com", "vm.tiktok.com"],
            "name": "TikTok",
            "icon": "🎶"
        },
        "instagram": {
            "domains": ["instagram.com", "instagr.am"],
            "name": "Instagram",
            "icon": "📷"
        },
        "twitter": {
            "domains": ["twitter.com", "x.com"],
            "name": "Twitter/X",
            "icon": "🐦"
        },
        "vimeo": {
            "domains": ["vimeo.com"],
            "name": "Vimeo",
            "icon": "🎥"
        },
        "facebook": {
            "domains": ["facebook.com", "fb.com"],
            "name": "Facebook",
            "icon": "📘"
        }
    }
    
    def __init__(self):
        self.supported_domains = []
        for platform, info in self.PLATFORMS.items():
            self.supported_domains.extend(info["domains"])
    
    def parse(self, url: str) -> dict:
        """
        解析URL，识别平台
        返回: {"platform": "douyin", "platform_name": "抖音", "icon": "🎵", "is_supported": True}
        """
        url_lower = url.lower()
        
        for platform, info in self.PLATFORMS.items():
            for domain in info["domains"]:
                if domain in url_lower:
                    return {
                        "platform": platform,
                        "platform_name": info["name"],
                        "icon": info["icon"],
                        "is_supported": True
                    }
        
        return {
            "platform": "unknown",
            "platform_name": "未知平台",
            "icon": "❓",
            "is_supported": False
        }
    
    def get_supported_list(self) -> list:
        """获取支持平台列表"""
        return [
            {"id": k, "name": v["name"], "icon": v["icon"]}
            for k, v in self.PLATFORMS.items()
        ]


def main():
    parser = argparse.ArgumentParser(description="平台解析")
    parser.add_argument("--url", help="视频链接")
    parser.add_argument("--list", action="store_true", help="列出支持平台")
    parser.add_argument("--output", default="./output/", help="输出目录")
    args = parser.parse_args()
    
    os.makedirs(args.output, exist_ok=True)
    
    parser_obj = PlatformParser()
    
    if args.list:
        print("\n📋 支持平台列表:")
        for p in parser_obj.get_supported_list():
            print(f"   {p['icon']} {p['name']} ({p['id']})")
        sys.exit(0)
    
    if not args.url:
        print("❌ 请提供 --url 参数")
        sys.exit(1)
    
    result = parser_obj.parse(args.url)
    
    if result["is_supported"]:
        print(f"✅ 识别成功: {result['icon']} {result['platform_name']}")
        print(f"   🔗 平台ID: {result['platform']}")
    else:
        print(f"❌ 不支持该平台: {args.url}")
        print("   💡 支持平台列表: 抖音、B站、小红书、视频号、快手、YouTube、TikTok等")
    
    output_path = os.path.join(args.output, "platform_result.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"\n📁 结果: {output_path}")


if __name__ == "__main__":
    main()