"""Typer CLI for FUTURE OS."""

import asyncio
import json
from pathlib import Path
import typer
from rich.console import Console
from rich.panel import Panel

from future.systems.oracle import OracleSystem
from future.systems.sentinel import SentinelSystem
from future.graph.engine import GraphEngine
from future.graph.seeder import seed_all

app = typer.Typer(help="FUTURE OS Command Line Interface")
console = Console()

def run_async(coro):
    return asyncio.run(coro)

@app.command()
def advise(question: str):
    """Ask ORACLE for strategic advice."""
    oracle = OracleSystem()
    with console.status("[cyan]ORACLE is computing physical constraints...[/cyan]"):
        res = run_async(oracle.advise(question))
    console.print(Panel(json.dumps(res, indent=2), border_style="cyan", title="ORACLE"))

@app.command()
def ingest(file: Path, domain: str = typer.Option(..., "--domain", "-d")):
    """Ingest knowledge into CHRONICLE/ATLAS."""
    content = file.read_text() if file.exists() else "File not found."
    from future.systems.chronicle import ChronicleSystem
    chronicle = ChronicleSystem()
    # Mocking ingest for CLI
    with console.status(f"[blue]Ingesting {file.name} into {domain}...[/blue]"):
        # We don't have an ingest method in the mandated classes, so we use GraphEngine directly or ask llm
        from future.reasoning.llm_client import ask_llm
        summary = run_async(ask_llm("You are CHRONICLE. Summarize this for graph ingestion.", content))
        res = run_async(chronicle.engine.add_node("KnowledgeEpisode", {
            "id": f"know_{file.name}", "source": file.name, "content_summary": summary,
            "domain": domain, "key_entities": "[]", "key_insights": "[]",
            "contradicts": "[]", "supports": "[]", "ingested_at": "now"
        }))
    console.print(Panel(f"Ingested ID: {res}\nSummary: {summary}", border_style="blue", title="CHRONICLE"))

@app.command()
def search(query: str):
    """Search the Kùzu Graph Engine."""
    engine = GraphEngine()
    with console.status("[white]Searching graph...[/white]"):
        res = run_async(engine.search(query))
    console.print(Panel(json.dumps(res, indent=2), border_style="white", title="GRAPH ENGINE"))

@app.command()
def scenario(plan: str):
    """Run SENTINEL scenarios on a plan."""
    sentinel = SentinelSystem()
    with console.status("[yellow]SENTINEL is simulating ASI worlds...[/yellow]"):
        res = run_async(sentinel.run_scenarios(plan))
    console.print(Panel(json.dumps(res, indent=2), border_style="yellow", title="SENTINEL"))

@app.command()
def status():
    """Get ASI tracking status from SENTINEL."""
    sentinel = SentinelSystem()
    with console.status("[yellow]Checking ASI status...[/yellow]"):
        res = run_async(sentinel.asi_status())
    console.print(Panel(json.dumps(res, indent=2), border_style="yellow", title="SENTINEL"))

@app.command()
def seed():
    """Seed the graph database."""
    with console.status("[green]Seeding KùzuDB...[/green]"):
        run_async(seed_all())
    console.print(Panel("Seeding complete.", border_style="green", title="SYSTEM"))

@app.command()
def export(format: str = typer.Option("markdown", "--format", "-f")):
    """Export the knowledge graph."""
    engine = GraphEngine()
    with console.status("[magenta]Exporting graph...[/magenta]"):
        res = run_async(engine.export_all())
    console.print(Panel(json.dumps(res, indent=2), border_style="magenta", title="EXPORT"))

@app.command()
def radar(
    limit: int = typer.Option(5, "--limit", "-l", help="Number of primary papers to fetch per category"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Evaluate papers without writing to KùzuDB graph"),
):
    """Run the autonomous Frontier Research Radar (arXiv + Hugging Face)."""
    from future.systems.frontier_radar import run_frontier_radar_ingest
    with console.status("[bold green]Executing Frontier Research Radar (arXiv + Hugging Face)...[/bold green]"):
        res = run_async(run_frontier_radar_ingest(limit=limit, dry_run=dry_run))
    console.print(Panel(json.dumps(res, indent=2), border_style="green", title="FRONTIER RADAR"))

if __name__ == "__main__":
    app()

