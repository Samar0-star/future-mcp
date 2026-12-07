import os
import sys
import json
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("migrate-memories")

# Add the project root to sys.path so we can import future modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    import psycopg2
    from psycopg2.extras import RealDictCursor
except ImportError:
    logger.error("Required library 'psycopg2' not found. Please install it using: pip install psycopg2-binary")
    sys.exit(1)

try:
    from future.graph.engine import GraphEngine
except ImportError as e:
    logger.error(f"Could not import GraphEngine: {e}. Make sure you are running the script from the project root.")
    sys.exit(1)

def get_postgres_connection():
    # Read Postgres connection details from environment or default to localhost settings
    host = os.environ.get("POSTGRES_HOST", "localhost")
    port = os.environ.get("POSTGRES_PORT", "5432")
    user = os.environ.get("POSTGRES_USER", "postgres")
    password = os.environ.get("POSTGRES_PASSWORD", "postgres")
    dbname = os.environ.get("POSTGRES_DB", "founder_brain")
    
    logger.info(f"Attempting to connect to PostgreSQL at {host}:{port}/{dbname} (User: {user})...")
    
    return psycopg2.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        dbname=dbname,
        cursor_factory=RealDictCursor
    )

async def migrate():
    # Initialize Kuzu GraphEngine
    engine = GraphEngine()
    
    # Ensure schema is created
    await engine.create_schema()
    
    conn = None
    try:
        conn = get_postgres_connection()
        cur = conn.cursor()
        
        logger.info("Connected successfully. Fetching memories...")
        cur.execute("""
            SELECT 
                id, memory_type, title, content, summary, source, source_type, 
                importance_score, confidence_score, project_name, tags, archived, created_at, embedding
            FROM memory
        """)
        memories = cur.fetchall()
        logger.info(f"Found {len(memories)} memories to migrate.")
        
        migrated_count = 0
        for m in memories:
            mid = f"mem_mig_{m['id']}"
            
            # Format datetime
            created_at = m['created_at']
            if isinstance(created_at, datetime):
                created_at = created_at.isoformat()
            else:
                created_at = str(created_at) if created_at else datetime.now().isoformat()
            
            # Format tags
            tags = m['tags']
            if isinstance(tags, list):
                tags_str = json.dumps(tags)
            elif isinstance(tags, str):
                tags_str = tags
            else:
                tags_str = "[]"
                
            # Format embedding
            embedding = m['embedding']
            if isinstance(embedding, list):
                embedding_str = json.dumps(embedding)
            elif embedding is not None:
                try:
                    # If it's a pgvector object/string representation
                    embedding_str = json.dumps(list(embedding))
                except Exception:
                    embedding_str = "[]"
            else:
                embedding_str = "[]"
                
            memory_node = {
                "id": mid,
                "memory_type": str(m['memory_type']),
                "title": str(m['title']),
                "content": str(m['content']),
                "summary": str(m['summary']) if m['summary'] else "",
                "source": str(m['source']) if m['source'] else "Migrated",
                "source_type": str(m['source_type']) if m['source_type'] else "manual",
                "importance_score": float(m['importance_score']) if m['importance_score'] is not None else 0.5,
                "confidence_score": float(m['confidence_score']) if m['confidence_score'] is not None else 0.8,
                "project_name": str(m['project_name']) if m['project_name'] else "",
                "tags": tags_str,
                "archived": bool(m['archived']),
                "created_at": created_at,
                "embedding": embedding_str
            }
            
            try:
                # Add node to Kuzu
                await engine.add_node("Memory", memory_node)
                migrated_count += 1
            except Exception as e:
                # If node already exists, print warning and continue
                if "already exists" in str(e).lower():
                    logger.warning(f"Memory node {mid} already exists in KùzuDB. Skipping.")
                else:
                    logger.error(f"Failed to migrate memory {mid}: {e}")
                    
        logger.info(f"Migration completed. Migrated {migrated_count}/{len(memories)} memories successfully.")
        
    except psycopg2.OperationalError as e:
        logger.error(
            "\n"
            "========================================================================\n"
            "⚠️ CONNECTION ERROR: Could not connect to PostgreSQL server.\n"
            "========================================================================\n"
            f"Error details: {e}\n\n"
            "If your founder-brain database is on a remote machine (e.g. sovereign compute workstation):\n"
            "1. Ensure Tailscale/network connection is active.\n"
            "2. Set the POSTGRES_HOST environment variable before running this script.\n"
            "   Example (PowerShell):\n"
            "     $env:POSTGRES_HOST='100.x.y.z'\n"
            "     python scripts/migrate_memories.py\n"
            "========================================================================\n"
        )
    except Exception as e:
        logger.error(f"Migration failed due to an unexpected error: {e}", exc_info=True)
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    import asyncio
    asyncio.run(migrate())
