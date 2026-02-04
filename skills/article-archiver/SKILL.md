# Skill: Article Archiver

Expert in extracting, summarizing, and archiving web articles into Winson's knowledge base with a "Value-First" approach.

## Core Logic
1. **Fetch**: Retrieve content using `web_fetch` or `bird read`.
2. **Analyze**: 
   - Extract core values relative to Winson's interests (AI, Startup, Efficiency).
   - Generate a concise summary and tags.
   - **New**: Identify author's core viewpoints and provide a section-by-section breakdown.
3. **Archive**: Save as a Markdown file in `_digital-twin/workspace/knowledge/{category}/`.
4. **Report**: Reply with the detailed analysis.

## File Structure
- `_digital-twin/workspace/knowledge/`
  - `ai/`
  - `startup/`
  - `tools/`
  - `thinking/`
  - `other/`

## Usage
- "存一下这篇 [URL]"
- "归档这篇文章 [URL]"
