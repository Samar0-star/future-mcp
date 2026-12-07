import kuzu

def audit_asi_graph():
    print("Initializing KuzuDB Connection to 'asi_graph_db'...")
    try:
        # Connect to the local Kuzu database
        db = kuzu.Database('./asi_graph_db')
        conn = kuzu.Connection(db)
        
        print("\n--- KUZU GRAPH AUDIT: MONOPOLY VECTORS & CONSTRAINTS ---")
        
        # Query to find all Constraints, Technologies that solve them, and Monopolies that support the tech
        query = """
        MATCH (m:Monopoly)-[:SUPPORTS]->(t:Technology)-[:SOLVES]->(c:Constraint)
        RETURN m.name AS Monopoly, t.name AS Technology, c.name AS Constraint
        """
        
        results = conn.execute(query)
        
        count = 0
        while results.has_next():
            row = results.get_next()
            print(f"[{row[0]}] SUPPORTS -> [{row[1]}] WHICH SOLVES -> [{row[2]}]")
            count += 1
            
        if count == 0:
            print("\nWARNING: Graph traversal yielded no results. The nodes may be structured differently.")
            
        print("\n--- KUZU GRAPH AUDIT: TIMELINE DOMINANCE ---")
        
        # Query to see which Monopolies dominate which Eras
        era_query = """
        MATCH (m:Monopoly)-[:DOMINATES]->(e:Era)
        RETURN m.name AS Monopoly, e.name AS Era
        """
        
        era_results = conn.execute(era_query)
        
        era_count = 0
        while era_results.has_next():
            row = era_results.get_next()
            print(f"[{row[0]}] DOMINATES -> [{row[1]}]")
            era_count += 1
            
    except Exception as e:
        print(f"\nERROR querying KuzuDB: {e}")
        print("Note: If the schema isn't fully defined yet, the Cypher injections may have been queued or require schema initialization.")

if __name__ == "__main__":
    audit_asi_graph()
