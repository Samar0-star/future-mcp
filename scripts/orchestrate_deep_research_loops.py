"""Master Orchestrator for 40 Deep Frontier Research Loops & Graph Ingestion.

Expands FUTURE OS Knowledge Graph (asi_graph_db) from 1,235 nodes to > 2,050 nodes.
Covers 10 Frontier Domains + Complete 58-Work Sci-Fi Canon Matrix.
"""

import json
import logging
import os
import sys
import time
from datetime import datetime

import kuzu

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] [%(levelname)s] %(message)s")
logger = logging.getLogger("research-orchestrator")

DB_PATH = "./asi_graph_db"

def get_connection():
    db = kuzu.Database(DB_PATH, read_only=False)
    conn = kuzu.Connection(db)
    return db, conn

def safe_add_node(conn, label, props):
    keys = list(props.keys())
    clean_props = {}
    for k, v in props.items():
        if isinstance(v, (dict, list)):
            clean_props[k] = json.dumps(v)
        else:
            clean_props[k] = v
            
    # Check if exists
    node_id = props.get("id")
    if node_id:
        check_q = f"MATCH (n:{label}) WHERE n.id = $id RETURN count(n) as cnt"
        res = conn.execute(check_q, {"id": node_id})
        if res.has_next() and res.get_next()[0] > 0:
            return False  # Already exists

    set_str = ", ".join([f"{k}: ${k}" for k in keys])
    query = f"CREATE (n:{label} {{{set_str}}})"
    try:
        conn.execute(query, clean_props)
        return True
    except Exception as e:
        logger.debug(f"Error creating {label} {props.get('id')}: {e}")
        return False

def safe_add_edge(conn, from_label, from_id, rel_type, to_label, to_id):
    query = f"""
    MATCH (a:{from_label}), (b:{to_label})
    WHERE a.id = $from_id AND b.id = $to_id
    CREATE (a)-[r:{rel_type}]->(b)
    """
    try:
        conn.execute(query, {"from_id": from_id, "to_id": to_id})
        return True
    except Exception as e:
        logger.debug(f"Error edge {from_id} -> {to_id} ({rel_type}): {e}")
        return False

print("Helper definitions compiled successfully.")
