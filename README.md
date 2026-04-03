# YouTube RSS Feed Generator | YouTube RSS 订阅源生成器

[English](#english) | [中文](#中文)

---

## English

### Introduction

A command-line tool that generates YouTube channel RSS feed URLs from channel names. No YouTube API key required — uses Innertube API (YouTube's internal API).

### Features

- **No API Key Required** — Uses YouTube's internal Innertube API
- **Multiple Input Modes** — Support single channel, file input, and comma-separated lists
- **Chinese Channel Support** — Fully supports Chinese channel names
- **Batch Processing** — Process multiple channels at once
- **Quiet Mode** — Output only RSS URLs for easy piping
- **Export to File** — Save results to text file

### Installation

```bash
pip install innertube
```

### Usage

#### Single Channel
```bash
python youtube_rss.py "MrBeast"
```

#### Multiple Channels from File
```bash
python youtube_rss.py --file channels.txt
```

#### Comma-Separated List
```bash
python youtube_rss.py --list "MrBeast,OpenAI,Fireship"
```

#### Save to File
```bash
python youtube_rss.py --list "MrBeast,OpenAI" --output feeds.txt
```

#### Quiet Mode (URLs Only)
```bash
python youtube_rss.py --file channels.txt -q
```

### Channel File Format

Create a file with one channel name per line:
```
MrBeast
OpenAI
Fireship
AI Explained
科技美学
老师好我叫何同学
```

### Application Scenarios

1. **RSS Reader Integration** — Add YouTube channels to RSS readers (e.g., NetNewsWire, Reeder, FreshRSS)
2. **Content Aggregation** — Collect favorite YouTube channels in one place without visiting YouTube
3. **Multi-language Learning** — Follow channels in different languages for language learning
4. **Automation Workflows** — Integrate with scripts for automated content monitoring
5. **Backup & Archive** — Maintain a list of subscribed channels for backup purposes

### Output Example

```
✓ MrBeast
✓ OpenAI
✓ Fireship

=== RSS Feed URLs ===

https://www.youtube.com/feeds/videos.xml?channel_id=UCJHCXh8Y9d6k5y4h5e8l3qw
https://www.youtube.com/feeds/videos.xml?channel_id=UCXzQjK3l0oS5N3q2q3l0oS5
https://www.youtube.com/feeds/videos.xml?channel_id=UCY5q2q3l0oS5N3q2q3l0oS5
```

---

## 中文

### 简介

一款命令行工具，可通过频道名称获取YouTube频道的RSS订阅源链接。无需YouTube API密钥 — 使用Innertube API（YouTube内部API）。

### 功能特点

- **无需API密钥** — 使用YouTube内部Innertube API
- **多种输入模式** — 支持单个频道、文件输入和逗号分隔列表
- **中文频道支持** — 完全支持中文频道名称
- **批量处理** — 支持一次性处理多个频道
- **静默模式** — 仅输出RSS URL，方便管道操作
- **导出文件** — 支持将结果保存为文本文件

### 安装

```bash
pip install innertube
```

### 使用方法

#### 单个频道
```bash
python youtube_rss.py "老师好我叫何同学"
```

#### 从文件批量获取
```bash
python youtube_rss.py --file channels.txt
```

#### 逗号分隔列表
```bash
python youtube_rss.py --list "老高与小茉,科技美学,老师好我叫何同学"
```

#### 保存到文件
```bash
python youtube_rss.py --list "老高与小茉,科技美学" --output feeds.txt
```

#### 静默模式（仅输出URL）
```bash
python youtube_rss.py --file channels.txt -q
```

### 频道文件格式

创建每行一个频道名称的文件：
```
老高与小茉
科技美学
老师好我叫何同学
AI Explained
MrBeast
```

### 应用场景

1. **RSS阅读器集成** — 将YouTube频道添加到RSS阅读器（如NetNewsWire、Reeder、FreshRSS）
2. **内容聚合** — 将喜欢的YouTube频道集中在一处，无需访问YouTube
3. **多语言学习** — 关注不同语言的频道进行语言学习
4. **自动化工作流** — 与脚本集成，实现自动化内容监控
5. **备份归档** — 维护订阅频道列表用于备份

### 输出示例

```
✓ 老师好我叫何同学
✓ 科技美学
✓ 老高与小茉

=== RSS Feed URLs ===

https://www.youtube.com/feeds/videos.xml?channel_id=UCXzQjK3l0oS5N3q2q3l0oS5
https://www.youtube.com/feeds/videos.xml?channel_id=UCY5q2q3l0oS5N3q2q3l0oS5
https://www.youtube.com/feeds/videos.xml?channel_id=UCZ5q2q3l0oS5N3q2q3l0oS5
```

---

## License | 许可证

MIT License
