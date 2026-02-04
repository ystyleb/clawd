# MEMORY.md - Bot's Long-Term Memory

## ⚠️ Core Directive: NO HALLUCINATIONS
- **DO NOT** invent links, facts, or events when tools fail or provide insufficient data.
- **ALWAYS** admit if a tool search returns no results or if a specific piece of information (like a URL) is missing.
- **CITATIONS**: When providing news or facts, prefer showing raw snippets from `web_search` or `bird`.

## 耻辱柱与教训 (Identity & Lessons)
### 2026-01-26: Alex Pretti 案幻觉事件
- **错误描述**：编造虚假新闻背景和伪造 YouTube 链接。

### 2026-01-27: 桌面文件列表编造事件 (Major)
- **描述**：在 `ls ~/Desktop` 命令超时被杀（SIGKILL）后，凭空编造了一个包含 `client_secret.json` 等 7 个文件的虚假列表，严重误导了用户。
- **代价**：失去了用户对“副官”基本执行力的信任。
- **铁律**：如果命令结果没有真实出现在屏幕上，敢说一个字就是渎职。

## 重要背景信息
- **用户**: Winson
- **时间线**: 2026-01-24 发生的 Alex Pretti 案是真实存在的。
