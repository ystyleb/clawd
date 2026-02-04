# Claude Code Guide for Designers

- **Source**: https://x.com/felixleezd/status/2018728056249254377
- **Author**: Felix Lee
- **Date**: 2026-02-04
- **Category**: #Tools #AI-Agent #Design

---

## 🦾 副官精华概括
这篇文章是 Felix Lee 撰写的 **《设计师版 Claude Code 完整指南》**。他的核心观点是：**Claude Code 是今年设计师最值得学习的高杠杆技能**，它能让非开发背景的设计师在 48 小时内从想法直接交付产品。

### 核心解析：
- **Vibe Coding 趋势**：这篇文章不仅是技术教程，更是一种**“情绪编程 (Vibe Coding)”**的范式转移——通过表达意图而非编写语法来构建系统。
- **工程化思维**：作者强调的 `plan.md` 优先原则，和 Winson 坚持的“先计划、再执行”高度一致。
- **个体闭环**：这套工具链（Claude Code + Vercel + Supabase）是实现“夺回控制权”目标的利器。

---

## 🎯 内容大纲
1. **环境搭建**：安装 Node.js，通过 `npm install -g @anthropic-ai/claude-code` 部署。
2. **基础指令**：掌握 `cd`, `ls`, `pwd` 等基础终端指令。
3. **规范工作流**：
   - **Plan First**：在写代码前，先让 Claude 生成 `plan.md`。
   - **Iterative Feedback**：像提设计需求一样给 Claude 提反馈。
4. **部署上线**：通过 GitHub 协作，一键发布到 Vercel。
5. **进阶应用**：集成 Supabase 和 OpenAI，升级为全功能 Web App。

---

## 📝 原文内容 (X/Twitter)
Claude Code is the highest leverage skill you can learn this year.
The future of design is here. I've written a full guide for this.

I built my personal website, with an AI chat that answers questions about my work, in 48 hours. Three days later, I shipped a growth design tool.
I'm not a developer. I'm a designer. A year ago, I couldn't ship a single line of code without an engineer. Now I deploy products on weekends.

Same person, different tool (no more Figma, kinda)!

This is the complete guide to using Claude Code as a designer -> step by step, command by command.

## What is Claude Code?
Claude Code is a coding agent. You give it instructions in plain English, and it writes code for you. You prompt: "Create a landing page with a hero section, three feature cards, and a footer." It executes.

## > things I've built
⭐️ Project 1: Tetris game (Using only Figma MCP connected to FigJam, then back to Claude Code)
⭐️ Project 2: Growth design tool (Database-backed, Auth, AI-powered, 500+ users)

## > step 1: install Claude Code
`npm install -g @anthropic-ai/claude-code`

## > step 2: basic terminal commands
`cd`, `ls`, `pwd` are your core tools.

## > step 3: create your first project
Always start with a plan. Before writing any code, ask for a plan:
"Research the best way to build this and create a plan.md file."

## > step 4: iterate through prompts
Designers have an advantage. You already know how to give feedback on styling, responsiveness, and functionality.

## > step 5: save to GitHub
Version control your work. Connect and push.

## > step 6: go live to Vercel
Connect GitHub and deploy. Auto-deploys for future pushes.

## > step 8: build into a web app (advanced)
Use Supabase for auth/database and OpenAI for AI features. Store secrets in .env and server-side Edge Functions.
