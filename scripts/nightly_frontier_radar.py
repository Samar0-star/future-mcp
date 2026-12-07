#!/usr/bin/env python3
"""Nightly Frontier Radar Cron Executable.

Triggers every night at 03:00 AM.
Ingests cutting-edge arXiv research and Hugging Face daily models,
evaluates how each breakthrough changes previous technological paradigms,
updates KùzuDB knowledge graph nodes and edges, and publishes a daily digest.

Usage:
  ./.venv313/bin/python ./scripts/nightly_frontier_radar.py
"""

import asyncio
import os
import sys
from pathlib import Path

# Ensure root directory in sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from future.systems.operator import get_safe_engine
from future.systems.frontier_radar import run_frontier_radar_ingest

async def main():
    print("=" * 70)
    print("  FUTURE OS — 03:00 AM AUTONOMOUS FRONTIER RESEARCH RADAR")
    print("=" * 70)
    print("Personal browser/streaming ingestion: DISABLED")
    print("Pure cutting-edge deep-tech & AI breakthroughs: ACTIVE\n")

    # Connect to database in write mode for cron update
    engine = get_safe_engine(read_only=False)

    try:
        res = await run_frontier_radar_ingest(engine=engine, limit=7, dry_run=False)
        print("\nRadar Execution Complete:")
        print(f"- Date: {res.get('date')}")
        print(f"- Status: {res.get('status')}")
        print(f"- Breakthroughs Evaluated: {res.get('papers_evaluated')}")
        print(f"- Graph Episodes & Tech Ingested: {res.get('papers_ingested')}")
        print(f"- Daily Digest: {res.get('digest_path')}")
        print("\nKùzuDB knowledge graph updated and checkpointed successfully.")
    except Exception as e:
        print(f"Error during nightly frontier radar scan: {e}")
        import traceback
        traceback.print_exc()
    finally:
        try:
            if engine:
                engine.close()
        except Exception:
            pass

if __name__ == "__main__":
    asyncio.run(main())
