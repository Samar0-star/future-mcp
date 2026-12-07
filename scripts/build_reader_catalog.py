#!/usr/bin/env python3
"""
scripts/build_reader_catalog.py
================================
High-performance indexing and cataloging engine for FUTURE OS.
Indexes:
  - 118 reports in docs/reports/*.md
  - 17 nightly digests in docs/nightly_digests/*.md
  - 18 core strategy docs in docs/*.md

Outputs:
  - portal/public/data/reports_catalog.json (Full dataset including raw markdown content)
  - portal/public/data/reports_metadata.json (Fast metadata without raw content for UI lists)
  - portal/public/data/search_index.json (Pre-tokenized lightweight search index)
  - portal/public/data/stats.json (Corpus-wide aggregate metrics)
"""

import os
import re
import json
import math
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple, Set

# Canonical categories matching FUTURE OS taxonomy
CATEGORIES = [
    "Mega Knowledge Synthesis",
    "Frontier AI & Autonomous Systems",
    "Terrestrial Energy & Power",
    "Space & Orbital Megastructures",
    "BCI & Longevity",
    "Semiconductors & Physics",
    "Quantum & Post-Quantum Crypto",
    "Robotics & Kinetic Systems",
    "Synthetic Biology & Food",
    "Post-AGI Economics & Governance",
    "Nightly Frontier Radar",
    "Core System Strategy",
]

# Curated high-signal tags for automatic extraction
HIGH_SIGNAL_KEYWORDS = {
    # AI & Compute
    "Ultron": "Ultron 2.0",
    "Aetherix": "Aetherix",
    "KùzuDB": "KùzuDB",
    "Lean 4": "Lean 4 Autoformalization",
    "Scholar-Prosecutor": "Scholar-Prosecutor Dialectic",
    "Test-Time Compute": "Test-Time Compute",
    "Inference Scaling": "Inference Scaling",
    "Recursive Self-Improvement": "Recursive Self-Improvement (RSI)",
    "Autonomous AI Scientists": "Autonomous AI Scientists",
    "Multi-Agent Swarm": "Multi-Agent Swarms",
    "Open-Weight": "Open-Weight Models",
    "Distillation": "Distillation Economics",
    "JEPA": "JEPA World Models",
    "CIRL": "CIRL Alignment",
    "Synthetic Media": "Synthetic Media & Deepfakes",
    
    # Energy & Power
    "SMR": "Small Modular Reactors (SMRs)",
    "Nuclear": "Advanced Nuclear",
    "Supercritical EGS": "Supercritical EGS",
    "Geothermal": "Deep Geothermal",
    "Commercial Fusion": "Commercial Fusion",
    "HTS Magnets": "HTS REBCO Magnets",
    "Energy Wall": "Terrestrial Energy Wall",
    "PJM": "Grid Interconnection Queues",
    "ERCOT": "ERCOT Grid",
    "HALEU": "HALEU Fuel",
    "Hydrocarbons": "Hydrocarbon Baseload",
    
    # Space & Orbital
    "Dyson Swarm": "Dyson Swarms",
    "Asteroid Mining": "Asteroid Mining",
    "Mass Driver": "Mass Drivers",
    "Starship": "Starship Heavy Lift",
    "Orbital Compute": "Orbital Compute Clusters",
    "In-Orbit Refueling": "In-Orbit Cryogenic Refueling",
    "Hypersonic": "Hypersonic Propulsion",
    "Scramjet": "Scramjets",
    "Subsea Datacenter": "Subsea Datacenters",
    "Oceanic Megastructure": "Oceanic Megastructures",
    "ISRU": "Space Resources & ISRU",
    
    # BCI & Longevity
    "BCI": "Brain-Computer Interfaces",
    "gSGFET": "gSGFET Nanomeshes",
    "Glial Barricade": "Glial Barricade Collapse",
    "Neural Synthetics": "Bio-Neural Synthetics",
    "Epigenetic": "Epigenetic Reprogramming",
    "Cryonics": "Cryonics & Vitrification",
    "Connectome": "Whole-Brain Connectome",
    "Precision Oncology": "Precision Oncology",
    "Longevity": "Longevity Therapeutics",
    
    # Semiconductors & Physics
    "Angstrom Silicon": "Angstrom Silicon",
    "High-NA EUV": "High-NA EUV Lithography",
    "Co-Packaged Optics": "Co-Packaged Optics (CPO)",
    "Backside Power": "Backside Power Delivery (BSPDN)",
    "2D Materials": "Sub-1nm 2D Materials",
    "Neuromorphic": "Neuromorphic Analog Compute",
    "Memristor": "Memristor Crossbars",
    "Galinstan": "Liquid Galinstan Thermal Loops",
    "MHD": "Magnetohydrodynamic (MHD) Pumps",
    "Metamaterials": "Metamaterials Science",
    "Room-Temperature Superconductor": "Room-Temperature Superconductors",
    "Mechanosynthesis": "Molecular Mechanosynthesis",
    "Atomically Precise": "Atomically Precise Manufacturing (APM)",
    "Gyrotron": "Gyrotron Millimeter-Wave Drilling",
    "Simulation Hypothesis": "Matrioshka Computational Physics",
    
    # Quantum & Post-Quantum Crypto
    "Quantum Error Correction": "Quantum Error Correction (QEC)",
    "Logical Qubit": "Logical Qubits",
    "Neutral Atom": "Neutral Atom Qubits",
    "Post-Quantum Cryptography": "Post-Quantum Cryptography (PQC)",
    "zkVM": "zkVM Hardware Acceleration",
    "Zero-Knowledge": "Zero-Knowledge Verifiable OS",
    "Proof-of-Humanity": "Cryptographic Proof-of-Humanity",
    "ZK-CPoW": "ZK-CPoW",
    
    # Robotics & Defense
    "Humanoid": "Embodied Humanoid Robotics",
    "Actuator": "Strain Wave Actuators",
    "Kinetic Swarm": "Autonomous Kinetic Swarms",
    "Defense Primes": "Algorithmic Defense Primes",
    "Counter-UAS": "Counter-UAS Compute Fortresses",
    
    # Synthetic Biology & Food
    "Synthetic Minimal Cells": "Synthetic Minimal Cells",
    "Cellular Agriculture": "Cellular Agriculture",
    "Precision Fermentation": "Precision Fermentation",
    "Artificial Biospheres": "Closed-Loop Biospheres",
    
    # Economics & Strategy
    "Universal High Income": "Universal High Income (UHI)",
    "Thermodynamic Currency": "Thermodynamic Currencies",
    "Post-Money": "Post-Money Abundance Thesis",
    "Software-to-Hardware Capital Bridge": "Software-to-Hardware Capital Bridge",
    "Agentic Commerce": "Agentic Financial Rails",
    "Sovereign Capital": "Sovereign AI Capital",
    "Solo Unicorn": "Solo Unicorn Architecture",
    "Da Vinci Protocol": "Da Vinci Polymath Protocol",
    "Founder Canon": "Apex Founder Strategy",
    "solo Baseline": "Operator Canonical Baseline",
}


def sanitize_markdown_text(text: str) -> str:
    """
    Removes markdown formatting artifacts while preserving underscores in numbers,
    identifiers, and snake_case tokens.
    """
    if not text:
        return ""
    # Remove heading markers
    text = re.sub(r"^#{1,6}\s+", "", text, flags=re.MULTILINE)
    # Remove code blocks
    text = re.sub(r"```[\s\S]*?```", "", text)
    # Remove inline code ticks
    text = re.sub(r"`([^`]+)`", r"\1", text)
    # Remove tables
    text = re.sub(r"\|[^\n]+\|", "", text)
    # Remove bullet markers
    text = re.sub(r"^\s*[-*+]\s+", "", text, flags=re.MULTILINE)
    # Remove markdown links [text](url) -> text
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Remove bold markers
    text = re.sub(r"\*{2,3}(.*?)\*{2,3}", r"\1", text)
    # Remove italic markers ONLY when not part of word/digit identifiers
    text = re.sub(r"(?<![a-zA-Z0-9])_([^_]+)_(?![a-zA-Z0-9])", r"\1", text)
    text = re.sub(r"(?<![a-zA-Z0-9])\*([^*]+)\*(?![a-zA-Z0-9])", r"\1", text)
    # Remove images
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    # Collapse multiple whitespaces
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_sections(content: str) -> List[Dict[str, Any]]:
    """Extracts Table of Contents headings (H2 to H4) with clean anchor slugs."""
    sections = []
    seen_slugs: Set[str] = set()

    for line in content.split("\n"):
        match = re.match(r"^(#{2,4})\s+(.+)$", line.strip())
        if match:
            level = len(match.group(1))
            raw_title = match.group(2).strip()
            clean_title = sanitize_markdown_text(raw_title)
            if not clean_title:
                continue

            base_slug = re.sub(r"[^a-z0-9]+", "-", clean_title.lower()).strip("-")
            if not base_slug:
                base_slug = f"section-{len(sections) + 1}"

            slug = base_slug
            counter = 1
            while slug in seen_slugs:
                counter += 1
                slug = f"{base_slug}-{counter}"
            seen_slugs.add(slug)

            sections.append({
                "id": slug,
                "title": clean_title,
                "level": level
            })
    return sections


def extract_summary(content: str) -> str:
    """Extracts a clean 3-4 sentence summary or executive summary excerpt."""
    # Pattern 1: Look for Executive Summary / Abstract header
    summary_match = re.search(
        r"(?:^|\n)#{2,4}\s*(?:Executive\s+Summary|Executive\s+Abstract|Summary|System\s+Thesis|Overview|Abstract)[^\n]*\n+([\s\S]+?)(?=\n+#{2,4}\s+|\Z)",
        content,
        re.IGNORECASE
    )
    if summary_match:
        section_text = summary_match.group(1).strip()
        paragraphs = [p.strip() for p in section_text.split("\n\n") if p.strip()]
        for p in paragraphs:
            if p.startswith(("|", "```", "---", "===", "┌", "│", "└", "•")):
                continue
            clean = sanitize_markdown_text(p)
            words = clean.split()
            if len(words) >= 15:
                sentences = re.split(r"(?<=[.!?])\s+", clean)
                summary = " ".join(sentences[:4]).strip()
                if len(summary) > 420:
                    summary = summary[:417] + "..."
                return summary

    # Pattern 2: Fallback to opening body paragraph
    lines = content.split("\n")
    paragraph_lines = []
    past_headers = False

    for line in lines:
        stripped = line.strip()
        if not past_headers:
            if stripped.startswith("#"):
                past_headers = True
            continue
        if stripped.startswith(("**Document ID", "**Classification", "**Target", "**Hardware", "**Author", "**Date", "---", "*Source:", "===", "┌", "│")):
            continue
        if stripped and not stripped.startswith(("*", "-", "#", "|", "```", ">")):
            paragraph_lines.append(stripped)
        elif paragraph_lines:
            break

    if paragraph_lines:
        clean = sanitize_markdown_text(" ".join(paragraph_lines))
        sentences = re.split(r"(?<=[.!?])\s+", clean)
        summary = " ".join(sentences[:4]).strip()
        if len(summary) > 420:
            summary = summary[:417] + "..."
        if len(summary.split()) >= 10:
            return summary

    return "High-signal strategic intelligence monograph compiled for FUTURE OS research and execution."


def extract_tags(content: str, title: str, category: str) -> List[str]:
    """Identifies and extracts the most relevant topical tags."""
    matched_tags: Set[str] = set()
    combined_text = f"{title} {content[:8000]}"

    for kw, tag in HIGH_SIGNAL_KEYWORDS.items():
        if re.search(r"\b" + re.escape(kw) + r"\b", combined_text, re.IGNORECASE):
            matched_tags.add(tag)

    if category == "Nightly Frontier Radar":
        matched_tags.add("Nightly Radar")
        matched_tags.add("arXiv Ingestion")
    elif category == "Core System Strategy":
        matched_tags.add("Founder Masterplan")
        matched_tags.add("Executive Strategy")
    elif category == "Mega Knowledge Synthesis":
        matched_tags.add("Mega Synthesis")
        matched_tags.add("Master Monograph")
        matched_tags.add("Cross-Domain Integration")

    if len(matched_tags) < 3:
        h2s = re.findall(r"^##\s+([^#\n]+)", content, re.MULTILINE)
        for h in h2s[:3]:
            cleaned_h = sanitize_markdown_text(h)
            if cleaned_h and len(cleaned_h) < 35:
                matched_tags.add(cleaned_h)

    sorted_tags = sorted(list(matched_tags))
    return sorted_tags[:8] if sorted_tags else ["Deep-Tech Intelligence", "FUTURE OS"]


def detect_related_reports(content: str, current_id: str) -> List[str]:
    """
    Detects cross-references to other REPORT_X numbers.
    Strictly validates report number range (1 <= X <= 113) to avoid false matches with years.
    """
    refs: Set[str] = set()

    for match in re.finditer(r"\b(?:REPORT[ _-]?(\d+))\b", content, re.IGNORECASE):
        num_int = int(match.group(1))
        # Valid report numbers in this corpus are 1 to 113
        if 1 <= num_int <= 113:
            ref_id = f"REPORT_{num_int}"
            if ref_id != current_id:
                refs.add(ref_id)

    # Notable non-numbered reports
    notable_reports = [
        "REPORT_DA_VINCI_PREDICTIONS_2026",
        "REPORT_AI_FUTURE_2027_2032_VERIFIED",
        "FOUNDER_SUMMARY_Deep_Tech_Reality",
        "APEX_FOUNDER_MASTERPLAN",
    ]
    for nr in notable_reports:
        if nr != current_id and nr.lower() in content.lower():
            refs.add(nr)

    def sort_key(item: str):
        m = re.match(r"REPORT_(\d+)", item)
        if m:
            return (0, int(m.group(1)))
        return (1, item)

    return sorted(list(refs), key=sort_key)


def classify_category(rel_path: str, filename: str, title: str, content: str) -> str:
    """Classifies a document into one of the canonical taxonomy categories."""
    if "mega_synthesis" in rel_path or filename.startswith("01_COMPUTE") or filename.startswith("02_AI_AGENTS") or filename.startswith("03_BIOLOGY") or filename.startswith("04_SPACE") or filename.startswith("05_CROSS_DOMAIN"):
        return "Mega Knowledge Synthesis"

    if "nightly_digests" in rel_path or filename.startswith("FRONTIER_RADAR_"):
        return "Nightly Frontier Radar"

    if rel_path.startswith("docs/") and not (rel_path.startswith("docs/reports/") or rel_path.startswith("docs/nightly_digests/") or rel_path.startswith("docs/mega_synthesis/")):
        return "Core System Strategy"

    name_and_title = f"{filename} {title}".lower()

    if any(k in name_and_title for k in [
        "quantum_error", "qec", "logical_qubits", "post_quantum", "post-quantum",
        "zkvm", "proof_of_humanity", "zk_cpow", "zk-cpow", "quantum_computing",
        "fault_tolerant_quantum"
    ]):
        return "Quantum & Post-Quantum Crypto"

    if any(k in name_and_title for k in [
        "glial_barricade", "gsgfet", "bci", "brain_computer", "brain-computer",
        "neural_synthetics", "longevity", "cryonics", "vitrification", "connectome",
        "cortical_synthesis", "neuroprosthetics", "cellular_rejuvenation"
    ]):
        return "BCI & Longevity"

    if any(k in name_and_title for k in [
        "synthetic_minimal_cells", "epigenetic_editing", "cellular_agriculture",
        "precision_fermentation", "precision_food", "future_of_food",
        "drug_discovery", "artificial_biospheres"
    ]):
        return "Synthetic Biology & Food"

    if any(k in name_and_title for k in [
        "dyson_swarm", "asteroid", "orbital", "massdrivers", "space_resources",
        "space_industrialization", "starship", "suborbital", "hypersonic_propulsion",
        "subsea_datacenters", "oceanic_megastructures", "space_environment", "1_tw_orbital"
    ]):
        return "Space & Orbital Megastructures"

    if any(k in name_and_title for k in [
        "humanoid", "actuator", "kinetic_swarms", "autonomous_warfare", "defense_ai",
        "defense_tech", "embodied_physical", "dexterous_manipulation", "sextech"
    ]):
        return "Robotics & Kinetic Systems"

    if any(k in name_and_title for k in [
        "supercritical_egs", "smr", "nuclear", "fusion", "hts_magnets",
        "terrestrial_energy_wall", "energy_wall", "hyperscaler_power",
        "geothermal", "grid_war", "fossil_fuel", "hydrocarbons", "megastructure_grids"
    ]):
        return "Terrestrial Energy & Power"

    if any(k in name_and_title for k in [
        "semiconductor", "foundry", "angstrom_silicon", "neuromorphic",
        "sub_1nm", "2d_materials", "highna", "high-na", "galinstan",
        "mechanosynthesis", "nanotechnology", "exotic_physics", "room_temperature_materials",
        "room_temperature_superconductors", "simulation_hypothesis", "gyrotron",
        "atmospheric_physics", "solar_radiation_management"
    ]):
        return "Semiconductors & Physics"

    if any(k in name_and_title for k in [
        "universal_high_income", "thermodynamic_currencies", "capital_bridge",
        "macro_abundance", "abundance_economics", "agentic_commerce", "financial_rails",
        "sovereign_ai_capital", "regulation", "post_money", "musk_2036",
        "founder_playbooks", "entrepreneurship", "poverty", "education_sector",
        "scifi_canon", "sci-fi_canon", "ambient_sensor", "hardware_funding_ladder",
        "asset_hardening", "resource_wars", "macro_structural_evolution", "sovereign_microstates",
        "gaming", "da_vinci", "founder_summary"
    ]):
        return "Post-AGI Economics & Governance"

    return "Frontier AI & Autonomous Systems"


def parse_document(file_path: Path, repo_root: Path) -> Dict[str, Any]:
    """Parses a markdown document into a complete structured record."""
    relative_path = str(file_path.relative_to(repo_root))
    filename = file_path.name

    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()

    lines = content.split("\n")

    # Determine reportNumber and canonical ID
    report_num_match = re.match(r"^REPORT_(\d+)", filename)
    if report_num_match:
        report_number = int(report_num_match.group(1))
        doc_id = f"REPORT_{report_number}"
    else:
        report_number = None
        doc_id = file_path.stem

    # Extract H1 Title
    h1_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
    if h1_match:
        raw_h1 = h1_match.group(1).strip()
        clean_title = sanitize_markdown_text(raw_h1)
        clean_title = re.sub(r"^REPORT\s+\d+\s*[:\-–—]\s*", "", clean_title, flags=re.IGNORECASE).strip()
        if not clean_title:
            clean_title = sanitize_markdown_text(raw_h1)
    else:
        clean_title = filename.replace("_", " ").replace(".md", "").title()

    # Extract Subtitle strictly from lines 1..12 immediately following H1
    subtitle = None
    h1_seen = False
    for line in lines[:15]:
        stripped = line.strip()
        if stripped.startswith("# "):
            h1_seen = True
            continue
        if h1_seen and not subtitle:
            if stripped.startswith("## "):
                candidate = sanitize_markdown_text(stripped[3:].strip())
                if candidate and not re.search(r"^(executive|summary|abstract|introduction|overview|1\.|vector|phase)", candidate, re.IGNORECASE):
                    subtitle = candidate
                    break
            elif stripped.startswith("*") and stripped.endswith("*") and len(stripped) > 5:
                if not stripped.startswith(("* ", "*-")):
                    candidate = sanitize_markdown_text(stripped.strip("*").strip())
                    if candidate and not candidate.startswith("Source:"):
                        subtitle = candidate
                        break
            elif stripped.startswith("---"):
                break
            elif len(stripped) > 0 and not stripped.startswith(("**", "*", "#", "<", "`")):
                break

    # Extract Document ID from metadata if present
    doc_id_match = re.search(r"\*\*(?:Document ID|Report ID)\s*:\*\*\s*`?([^`\n]+)`?", content, re.IGNORECASE)
    document_id = doc_id_match.group(1).strip() if doc_id_match else doc_id

    # Extract Classification
    class_match = re.search(r"\*\*Classification\s*:\*\*\s*([^\n]+)", content, re.IGNORECASE)
    if class_match:
        classification = sanitize_markdown_text(class_match.group(1).strip())
    elif "nightly_digests" in relative_path:
        classification = "Nightly Frontier Autonomous Intelligence Scan"
    elif relative_path.startswith("docs/") and not relative_path.startswith("docs/reports/"):
        classification = "Core Founder & Architectural Strategy"
    else:
        classification = "Sovereign Frontier Deep-Tech Engineering Architecture"

    # Extract Date
    date_match = re.search(
        r"\*\*(?:Date of Record|Assessment Date|Historical Anchor|Date|Compiled|Generated)\s*:\*\*\s*([^\n]+)",
        content,
        re.IGNORECASE
    )
    if date_match:
        date_str = sanitize_markdown_text(date_match.group(1).strip())
    elif re.search(r"202\d[_\-]\d{2}[_\-]\d{2}", filename):
        date_str = re.search(r"202\d[_\-]\d{2}[_\-]\d{2}", filename).group(0).replace("_", "-")
    elif "Late2026" in filename or "Late 2026" in content[:1000]:
        date_str = "Late 2026"
    elif "Sep2026" in filename or "September 2026" in content[:1000]:
        date_str = "September 2026"
    elif "October 2026" in content[:1000]:
        date_str = "October 2026"
    else:
        date_str = "2026"

    # Extract Author
    author_match = re.search(r"\*\*(?:Author(?:\s*/\s*Ingestion Authority)?|Prepared by)\s*:\*\*\s*([^\n]+)", content, re.IGNORECASE)
    if author_match:
        author = sanitize_markdown_text(author_match.group(1).strip())
    else:
        author = "Apex Research & Ingestion Directorate (FUTURE OS)"

    # Extract Platform
    plat_match = re.search(
        r"\*\*(?:Target Platform|Hardware Execution Envelope|Hardware Baseline|Target Ingestion Database)\s*:\*\*\s*([^\n]+)",
        content,
        re.IGNORECASE
    )
    if plat_match:
        platform = sanitize_markdown_text(plat_match.group(1).strip())
    else:
        platform = "Sovereign Workstation (local developer workstation Unified Memory, Apple Silicon)"

    category = classify_category(relative_path, filename, clean_title, content)

    words = content.split()
    word_count = len(words)
    reading_time = max(1, math.ceil(word_count / 200))

    summary = extract_summary(content)
    sections = extract_sections(content)
    tags = extract_tags(content, clean_title, category)
    related_reports = detect_related_reports(content, doc_id)

    doc_type = (
        "mega" if relative_path.startswith("docs/mega_synthesis/")
        else "digest" if relative_path.startswith("docs/nightly_digests/")
        else "core_doc" if not relative_path.startswith("docs/reports/")
        else "report"
    )

    return {
        "id": doc_id,
        "reportNumber": report_number,
        "title": clean_title,
        "subtitle": subtitle,
        "documentId": document_id,
        "classification": classification,
        "date": date_str,
        "author": author,
        "platform": platform,
        "category": category,
        "tags": tags,
        "wordCount": word_count,
        "readingTimeMinutes": reading_time,
        "summary": summary,
        "sections": sections,
        "relatedReportIds": related_reports,
        "relativePath": relative_path,
        "content": content,
        "type": doc_type
    }


def build_search_index(documents: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Builds an ultra-fast, pre-tokenized inverted and search index.
    Optimized for instant sub-millisecond client and server queries.
    """
    search_records = []
    category_counts: Dict[str, int] = {}
    tag_counts: Dict[str, int] = {}

    for doc in documents:
        cat = doc["category"]
        category_counts[cat] = category_counts.get(cat, 0) + 1

        for tag in doc["tags"]:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1

        section_titles = [s["title"] for s in doc["sections"]]
        searchable_text = f"{doc['title']} {doc.get('subtitle') or ''} {doc['summary']} {' '.join(doc['tags'])} {' '.join(section_titles[:15])}"

        search_records.append({
            "id": doc["id"],
            "reportNumber": doc["reportNumber"],
            "title": doc["title"],
            "subtitle": doc["subtitle"],
            "category": doc["category"],
            "tags": doc["tags"],
            "date": doc["date"],
            "readingTimeMinutes": doc["readingTimeMinutes"],
            "wordCount": doc["wordCount"],
            "summary": doc["summary"],
            "relativePath": doc["relativePath"],
            "sectionCount": len(doc["sections"]),
            "relatedCount": len(doc["relatedReportIds"]),
            "searchableText": searchable_text.lower()
        })

    return {
        "totalDocuments": len(documents),
        "categories": category_counts,
        "topTags": sorted([{"tag": k, "count": v} for k, v in tag_counts.items()], key=lambda x: x["count"], reverse=True)[:30],
        "records": search_records
    }


def build_corpus_statistics(documents: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Aggregates high-signal corpus metrics."""
    total_words = sum(d["wordCount"] for d in documents)
    total_sections = sum(len(d["sections"]) for d in documents)
    total_cross_refs = sum(len(d["relatedReportIds"]) for d in documents)

    reports_count = sum(1 for d in documents if d["relativePath"].startswith("docs/reports/"))
    digests_count = sum(1 for d in documents if d["relativePath"].startswith("docs/nightly_digests/"))
    mega_count = sum(1 for d in documents if d["relativePath"].startswith("docs/mega_synthesis/"))
    core_docs_count = sum(1 for d in documents if d["relativePath"].startswith("docs/") and not (d["relativePath"].startswith("docs/reports/") or d["relativePath"].startswith("docs/nightly_digests/") or d["relativePath"].startswith("docs/mega_synthesis/")))

    categories: Dict[str, int] = {}
    for d in documents:
        categories[d["category"]] = categories.get(d["category"], 0) + 1

    return {
        "totalDocuments": len(documents),
        "reportsCount": reports_count,
        "nightlyDigestsCount": digests_count,
        "megaCount": mega_count,
        "coreDocsCount": core_docs_count,
        "totalWords": total_words,
        "averageWordsPerDocument": round(total_words / max(1, len(documents))),
        "totalSections": total_sections,
        "totalCrossReferences": total_cross_refs,
        "categoriesDistribution": categories
    }


def run_catalog_build(repo_root_str: str = ".", output_dir_str: str = "portal/public/data") -> Tuple[int, int]:
    """Executes the full indexing and catalog generation pipeline."""
    repo_root = Path(repo_root_str).resolve()
    output_dir = Path(output_dir_str).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Verify OWASP path boundary
    try:
        output_dir.relative_to(repo_root)
    except ValueError:
        raise PermissionError(f"Security violation: Output directory {output_dir} is outside repository root {repo_root}")

    mega_files = sorted([f for f in repo_root.glob("docs/mega_synthesis/*.md") if not f.name.startswith("_")])
    report_files = sorted(list(repo_root.glob("docs/reports/*.md")))
    digest_files = sorted(list(repo_root.glob("docs/nightly_digests/*.md")))
    core_doc_files = sorted(list(repo_root.glob("docs/*.md")))

    all_files = mega_files + report_files + digest_files + core_doc_files
    print(f"[indexer] Discovered {len(all_files)} total documents:")
    print(f"  - Mega Synthesis: {len(mega_files)}")
    print(f"  - Reports: {len(report_files)}")
    print(f"  - Nightly Digests: {len(digest_files)}")
    print(f"  - Core Strategy Docs: {len(core_doc_files)}")

    documents: List[Dict[str, Any]] = []

    for file_path in all_files:
        doc = parse_document(file_path, repo_root)
        documents.append(doc)

    def sort_documents(d: Dict[str, Any]):
        if d["relativePath"].startswith("docs/mega_synthesis/"):
            return (0, 0, d["id"])
        if d["reportNumber"] is not None:
            return (1, d["reportNumber"], "")
        if d["relativePath"].startswith("docs/reports/"):
            return (2, 0, d["id"])
        if d["relativePath"].startswith("docs/nightly_digests/"):
            return (3, 0, d["id"])
        return (4, 0, d["id"])

    documents.sort(key=sort_documents)

    # 1. Full reports catalog (with full content)
    catalog_path = output_dir / "reports_catalog.json"
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(documents, f, indent=2, ensure_ascii=False)
    print(f"[indexer] Wrote full catalog to {catalog_path} ({catalog_path.stat().st_size:,} bytes)")

    # 2. Metadata catalog (without full content for instant web loading)
    metadata_docs = []
    for d in documents:
        doc_copy = dict(d)
        del doc_copy["content"]
        metadata_docs.append(doc_copy)

    metadata_path = output_dir / "reports_metadata.json"
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(metadata_docs, f, indent=2, ensure_ascii=False)
    print(f"[indexer] Wrote metadata catalog to {metadata_path} ({metadata_path.stat().st_size:,} bytes)")

    # 3. Search index
    search_index = build_search_index(documents)
    search_path = output_dir / "search_index.json"
    with open(search_path, "w", encoding="utf-8") as f:
        json.dump(search_index, f, indent=2, ensure_ascii=False)
    print(f"[indexer] Wrote search index to {search_path} ({search_path.stat().st_size:,} bytes)")

    # 4. Corpus Statistics
    stats = build_corpus_statistics(documents)
    stats_path = output_dir / "stats.json"
    with open(stats_path, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)
    print(f"[indexer] Wrote statistics to {stats_path} ({stats_path.stat().st_size:,} bytes)")

    return len(documents), catalog_path.stat().st_size


if __name__ == "__main__":
    docs_count, total_bytes = run_catalog_build()
    print(f"[indexer] Successfully indexed {docs_count} documents ({total_bytes:,} bytes).")
