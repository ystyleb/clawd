# Skill: Parallel Collector

Expert in distributed information collection using parallel sub-agents. Use this skill when the user asks to "collect information", "scan blogs", or "run daily collection" for a large number of sources.

## Core Logic
1. **Dispatch**: Split the list of sources (RSS feeds, Twitter accounts, newsletters) into multiple batches.
2. **Parallel Execution**: Spawn multiple sub-agents using `sessions_spawn` to process each batch concurrently.
3. **Synthesis**: Collect findings from all sub-agents, filter for relevance based on `USER.md`, and generate a structured brief.

## Files
- `scripts/dispatch.py`: Main entry point to split tasks and spawn agents.
- `scripts/worker.py`: Script run by sub-agents to scan and filter specific sources.

## Usage
- Run `python3 skills/parallel-collector/scripts/dispatch.py --source <type>`
