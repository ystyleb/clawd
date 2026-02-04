import sys
import json
import subprocess
import math
import re

def get_blogs():
    try:
        result = subprocess.run(["blogwatcher", "blogs"], capture_output=True, text=True)
        # 更加健壮的正则，匹配每段开头的非空行（去除标题行）
        lines = result.stdout.splitlines()
        blogs = []
        for i, line in enumerate(lines):
            if line.startswith("  ") and not line.startswith("    ") and "URL:" not in line:
                name = line.strip()
                if name:
                    blogs.append(name)
        return blogs
    except Exception as e:
        print(f"Error fetching blogs: {e}")
        return []

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-agents", type=int, default=8, help="Max number of sub-agents")
    parser.add_argument("--dry-run", action="store_true", help="Don't actually spawn")
    args = parser.parse_args()

    blogs = get_blogs()
    if not blogs:
        print("No blogs found.")
        return

    # Configuration
    max_concurrent = args.max_agents
    total_blogs = len(blogs)
    batch_size = math.ceil(total_blogs / max_concurrent)

    print(f"Total blogs: {total_blogs}. Target agents: {max_concurrent} (Batch size: {batch_size})...")

    for i in range(0, total_blogs, batch_size):
        batch = blogs[i:i + batch_size]
        batch_str = ",".join(batch)
        
        task_desc = f"1. Scan these blogs: {batch_str} using 'blogwatcher scan <name>'. 2. Then, list NEW articles using 'blogwatcher articles --blog <name>'. 3. Summarize only those matching Winson's interest (AI Agent, Engineering, Cognition) from USER.md."
        
        if args.dry_run:
            print(f"[DRY-RUN] Would spawn: {task_desc}")
        else:
            # Note: The dispatcher will print these, and the main agent should call sessions_spawn
            # Or the dispatcher could call them via mcporter/openclaw CLI if available.
            # For now, printing for main agent to execute is the safest "orchestrator" pattern.
            print(f"SPAWN_TASK: {task_desc}")

if __name__ == "__main__":
    main()
