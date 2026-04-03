#!/usr/bin/env python3
"""
YouTube Channel ID Finder & RSS Feed URL Generator

Usage:
    python youtube_rss.py "Channel Name"
    python youtube_rss.py --file channels.txt
    python youtube_rss.py --list "Channel1,Channel2,Channel3"
"""

import argparse
import sys
import innertube


def extract_channel_id_from_search(data):
    """Extract channel ID from Innertube search results"""
    contents = data.get("contents", {})
    two_col = contents.get("twoColumnSearchResultsRenderer", {})
    primary = two_col.get("primaryContents", {})
    section = primary.get("sectionListRenderer", {})
    section_contents = section.get("contents", [])
    
    for sc in section_contents:
        item_section = sc.get("itemSectionRenderer", {})
        items = item_section.get("contents", [])
        
        for item in items:
            if "channelRenderer" in item:
                channel_r = item["channelRenderer"]
                return channel_r.get("channelId"), channel_r.get("title", {}).get("simpleText")
    return None, None


def find_channel_id(channel_name, yt):
    """Find YouTube channel ID by channel name"""
    try:
        data = yt.search(query=channel_name)
        channel_id, title = extract_channel_id_from_search(data)
        return channel_id, title
    except Exception as e:
        return None, None


def get_rss_url(channel_id):
    """Generate RSS feed URL from channel ID"""
    return f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"


def process_channels(channels, yt):
    """Process multiple channels and return results"""
    results = []
    failed = []
    
    for name in channels:
        name = name.strip()
        if not name:
            continue
            
        channel_id, title = find_channel_id(name, yt)
        if channel_id:
            rss_url = get_rss_url(channel_id)
            results.append({
                "input_name": name,
                "channel_name": title or name,
                "channel_id": channel_id,
                "rss_url": rss_url
            })
            print(f"✓ {name}")
        else:
            failed.append(name)
            print(f"✗ {name} -> not found")
    
    return results, failed


def print_rss_urls(results):
    """Print all RSS URLs"""
    print("\n=== RSS Feed URLs ===\n")
    for item in results:
        print(item["rss_url"])


def save_to_file(results, filename="rss_feeds.txt"):
    """Save results to file"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write("# YouTube RSS Feed URLs\n\n")
        for item in results:
            f.write(f"{item['rss_url']}\n")
    print(f"\nSaved to {filename}")


def main():
    parser = argparse.ArgumentParser(
        description="YouTube Channel ID Finder & RSS Feed URL Generator"
    )
    parser.add_argument("channel", nargs="?", help="Channel name to search")
    parser.add_argument("-f", "--file", help="File containing channel names (one per line)")
    parser.add_argument("-l", "--list", help="Comma-separated list of channel names")
    parser.add_argument("-o", "--output", help="Output file for RSS URLs")
    parser.add_argument("-q", "--quiet", action="store_true", help="Quiet mode (only output URLs)")
    
    args = parser.parse_args()
    
    yt = innertube.InnerTube("WEB")
    
    channels = []
    
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            channels = [line.strip() for line in f if line.strip()]
    elif args.list:
        channels = [c.strip() for c in args.list.split(",")]
    elif args.channel:
        channels = [args.channel]
    else:
        print(__doc__)
        sys.exit(1)
    
    if not args.quiet:
        print(f"Processing {len(channels)} channels...\n")
    
    results, failed = process_channels(channels, yt)
    
    if args.quiet:
        print_rss_urls(results)
    else:
        print_rss_urls(results)
        
        if failed:
            print(f"\n=== Failed ({len(failed)}) ===\n")
            for name in failed:
                print(f"✗ {name}")
    
    if args.output:
        save_to_file(results, args.output)


if __name__ == "__main__":
    main()
