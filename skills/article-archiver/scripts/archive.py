import sys
import os
import json
import datetime
import re

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    return re.sub(r'[-\s]+', '-', text).strip('-')

def determine_category(content):
    content = content.lower()
    if any(k in content for k in ['llm', 'ai', 'agent', 'machine learning', 'gpt', 'claude']):
        return 'ai'
    if any(k in content for k in ['startup', 'founder', 'business', 'monetization', 'market']):
        return 'startup'
    if any(k in content for k in ['efficiency', 'tool', 'workflow', 'automation', 'productivity']):
        return 'tools'
    if any(k in content for k in ['thinking', 'cognition', 'philosophy', 'mental model', 'meta']):
        return 'thinking'
    return 'other'

def main():
    if len(sys.argv) < 5:
        print("Usage: python3 archive.py <url> <title> <author> <content> <value_info> <summary> <tags> <viewpoints> <sections>")
        sys.exit(1)

    url = sys.argv[1]
    title = sys.argv[2]
    author = sys.argv[3]
    raw_content = sys.argv[4]
    value_info = sys.argv[5]
    summary = sys.argv[6]
    tags = sys.argv[7]
    viewpoints = sys.argv[8] if len(sys.argv) > 8 else ""
    sections = sys.argv[9] if len(sys.argv) > 9 else ""

    date_str = datetime.datetime.now().strftime("%Y-%m-%d")
    category = determine_category(summary + " " + tags + " " + title)
    filename = f"{date_str}-{slugify(title[:50])}.md"
    
    base_dir = "_digital-twin/workspace/knowledge"
    target_dir = os.path.join(base_dir, category)
    os.makedirs(target_dir, exist_ok=True)
    
    filepath = os.path.join(target_dir, filename)
    
    md_content = f"""# {title}

- **Source**: {url}
- **Author**: {author}
- **Date**: {date_str}
- **Category**: {category}

---

## 💡 对 Winson 核心价值
{value_info}

---

## 📝 简介摘要
{summary}

---

## 🎯 作者核心观点
{viewpoints}

---

## 📖 逐段精华拆解 (具体动作 + 工具/方法 + 核心逻辑)
{sections}

---

## 🏷️ 智能标签
{tags}

---

## 📜 原文内容
{raw_content}
"""
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(md_content)
    
    print(f"ARCHIVED_PATH: {filepath}")

if __name__ == "__main__":
    main()
