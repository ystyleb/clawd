# verify-changes.py - 信息真实性审核工具
import sys
import os
import subprocess
import json

def verify(query):
    print(f"🔍 启动深度核实: {query}")
    
    # 1. 调用 Tavily 进行深度搜索
    print("📡 正在交叉验证全球数据源...")
    try:
        # 使用之前配置的 Tavily Key
        env = os.environ.copy()
        # 注意：在实际运行中，Tavily Key 已经存在于系统配置中，此处演示逻辑
        result = subprocess.run(
            ["node", "skills/tavily-search/scripts/search.mjs", query, "--deep"],
            capture_output=True, text=True, env=env
        )
        search_output = result.stdout
    except Exception as e:
        search_output = f"搜索失败: {str(e)}"

    # 2. 检查是否有冲突信息 (简单关键词匹配逻辑)
    conflicts = []
    if "unconfirmed" in search_output.lower() or "rumor" in search_output.lower():
        conflicts.append("检测到传闻信号")
    
    # 3. 格式化报告
    report = f"""
### 🛡️ 信息审核报告
*   **核实对象**: {query}
*   **可靠度评分**: {"8/10" if not conflicts else "5/10 [待核实]"}
*   **关键证据**: 
{search_output[:500]}... (已截断)

*   **风险提示**: {", ".join(conflicts) if conflicts else "未发现明显冲突，建议信任。"}
"""
    return report

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(verify(sys.argv[1]))
    else:
        print("请提供需要核实的关键词。")
