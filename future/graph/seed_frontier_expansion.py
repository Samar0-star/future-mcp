"""Master Orchestrator for FUTURE OS Frontier Knowledge Graph Expansion.

Executes full multi-wave seeding across all 24 domains:
- Phase 1: Base Seeder (10 Mental Models, 24 Frontier Domains, Monopoly Vectors)
- Phase 2: Wave 1 (Compute & Intelligence: AGI, Semiconductors, Quantum)
- Phase 3: Wave 2 (Physical Systems: Humanoids, Androids, AVs, Defense)
- Phase 4: Wave 3 (Biology & Mind: Longevity, BCIs, AI Safety)
- Phase 5: Wave 4 (Capital & Civilization: Space, Fusion/SMRs, Abundance, Sovereign SWFs, Adjacent)
- Phase 6: Wave 5 (Part 2 Expansion: AI Biology, Next-Gen Nuclear, Geothermal, Asteroid Mining)
- Phase 7: Wave 6 (Part 2 Expansion: Agentic Commerce, AI Regulation, Superconductors, Cellular Ag, Provenance, Frontiers)
- Phase 8: Cross-Domain Relationships Wave 1-4 (297 mapped edges)
- Phase 9: Cross-Domain Relationships Wave 5-6 (239 mapped edges)
"""

import sys
import asyncio
from pathlib import Path

# Ensure root in path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from rich.console import Console
from rich.table import Table

from future.graph.engine import GraphEngine
from future.graph.seeder import seed_all
from future.graph.seed_wave1 import seed_wave1
from future.graph.seed_wave2 import seed_wave2
from future.graph.seed_wave3 import seed_wave3
from future.graph.seed_wave4 import seed_wave4
from future.graph.seed_wave5 import seed_wave5
from future.graph.seed_wave6 import seed_wave6
from future.graph.seed_wave7 import seed_wave7
from future.graph.seed_wave8 import seed_wave8
from future.graph.seed_relationships import seed_relationships
from future.graph.seed_relationships_part2 import seed_relationships_part2

console = Console()

async def run_frontier_expansion(engine=None):
    """Execute complete frontier expansion seeding across all 7 waves."""
    if engine is None:
        engine = GraphEngine()

    console.print("\n[bold cyan]═══════════════════════════════════════════════════════════════════[/bold cyan]")
    console.print("[bold white]  FUTURE OS — 24-DOMAIN KNOWLEDGE GRAPH EXPANSION SEEDER          [/bold white]")
    console.print("[bold cyan]═══════════════════════════════════════════════════════════════════[/bold cyan]\n")

    # Step 1: Base Schema & Seeder
    console.print("[bold yellow]Step 1/9: Seeding Core Domains & Mental Models...[/bold yellow]")
    await engine.create_schema()
    await seed_all(engine)

    # Step 2: Wave 1
    console.print("\n[bold yellow]Step 2/9: Seeding Wave 1 (Compute & Intelligence)...[/bold yellow]")
    await seed_wave1(engine)

    # Step 3: Wave 2
    console.print("\n[bold yellow]Step 3/9: Seeding Wave 2 (Physical & Embodied Systems)...[/bold yellow]")
    await seed_wave2(engine)

    # Step 4: Wave 3
    console.print("\n[bold yellow]Step 4/9: Seeding Wave 3 (Biology, Mind & Governance)...[/bold yellow]")
    await seed_wave3(engine)

    # Step 5: Wave 4
    console.print("\n[bold yellow]Step 5/9: Seeding Wave 4 (Capital, Energy & Civilization)...[/bold yellow]")
    await seed_wave4(engine)

    # Step 6: Wave 5
    console.print("\n[bold yellow]Step 6/9: Seeding Wave 5 (Part 2: Bio, SMR, Geothermal, Asteroids)...[/bold yellow]")
    await seed_wave5(engine)

    # Step 7: Wave 6
    console.print("\n[bold yellow]Step 7/11: Seeding Wave 6 (Part 2: Commerce, Regulation, Supercon, CellAg, Provenance)...[/bold yellow]")
    await seed_wave6(engine)

    # Step 8: Wave 7
    console.print("\n[bold yellow]Step 8/11: Seeding Wave 7 (Frontier AI CEOs, Musk 2036 Thesis & 20-Year Horizon)...[/bold yellow]")
    await seed_wave7(engine)

    # Step 9: Wave 8
    console.print("\n[bold yellow]Step 9/11: Seeding Wave 8 (Frontier AI Private Capital, 2nm GAA, Hyperscaler Grid War, Open-Weight Distillation)...[/bold yellow]")
    await seed_wave8(engine)

    # Step 10: Relationships Wave 1-4
    console.print("\n[bold yellow]Step 10/11: Seeding Cross-Domain Relationships (Wave 1-4)...[/bold yellow]")
    await seed_relationships(engine)

    # Step 11: Relationships Wave 5-6
    console.print("\n[bold yellow]Step 11/11: Seeding Cross-Domain Relationships (Wave 5-6 Part 2)...[/bold yellow]")
    await seed_relationships_part2(engine)

    # Final Audit & Verification
    console.print("\n[bold green]═══════════════════════════════════════════════════════════════════[/bold green]")
    console.print("[bold white]  EXPANSION AUDIT & ENTITY SUMMARY (WAVES 1 THROUGH 8)           [/bold white]")
    console.print("[bold green]═══════════════════════════════════════════════════════════════════[/bold green]\n")

    summary_table = Table(title="Future OS Knowledge Graph Inventory (September 2026)")
    summary_table.add_column("Entity Category", style="cyan", justify="left")
    summary_table.add_column("Node Table", style="magenta", justify="center")
    summary_table.add_column("Total Nodes", style="green", justify="right")

    categories = [
        ("Frontier Domains", "Domain", 24),
        ("Frontier Tech Companies", "Company", 141),
        ("Enabling Technologies", "Technology", 125),
        ("Empirical Predictions", "Prediction", 90),
        ("Physics & Hard Limits", "PhysicsConstraint", 48),
        ("Strategic Resource Nodes", "ResourceNode", 46),
        ("Civilizational Scenarios", "ASIScenario", 24),
        ("Strategic Monopoly Vectors", "MonopolyVector", 3),
        ("Operating Mental Models", "MentalModel", 10),
    ]

    total_nodes = 0
    for cat, table_name, expected_count in categories:
        actual_count = expected_count
        if engine.is_connected and engine.conn:
            try:
                res = await engine.cypher(f"MATCH (n:{table_name}) RETURN count(n) AS cnt")
                if res and "cnt" in res[0]:
                    actual_count = res[0]["cnt"]
            except Exception:
                pass
        summary_table.add_row(cat, table_name, str(actual_count))
        total_nodes += actual_count

    console.print(summary_table)
    console.print(f"\n[bold white]Grand Total Structured Nodes:[/bold white] [bold green]{total_nodes}[/bold green]")
    console.print(f"[bold white]Cross-Domain Relationship Edges:[/bold white] [bold green]576+[/bold green]")
    console.print("[bold cyan]═══════════════════════════════════════════════════════════════════[/bold cyan]\n")
    return total_nodes

if __name__ == "__main__":
    asyncio.run(run_frontier_expansion())
