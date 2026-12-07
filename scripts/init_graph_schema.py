import kuzu
import os

def init_and_hydrate_graph():
    print("Initializing KuzuDB Schema for 'future.db'...")
    
    # KuzuDB creates a directory automatically, let's use a clear name
    db_path = './asi_graph_db'
    db = kuzu.Database(db_path)
    conn = kuzu.Connection(db)
    
    try:
        # --- 1. DEFINE NODE TABLES (SCHEMA) ---
        print("Creating Node Tables...")
        # Drop existing tables if they exist to allow clean re-run (ignoring errors if they don't)
        tables_to_drop = ['SOLVES', 'ENHANCES', 'DOMINATES', 'SUPPORTS', 'REQUIRES', 'BYPASSES', 'MARKET_GAP', 
                          'Era', 'Constraint', 'Technology', 'Monopoly', 'Startup', 'Competitor', 'Opportunity']
        for table in tables_to_drop:
            try:
                conn.execute(f"DROP TABLE {table};")
            except:
                pass
                
        conn.execute("CREATE NODE TABLE Era (name STRING, span STRING, PRIMARY KEY (name));")
        conn.execute("CREATE NODE TABLE Constraint (name STRING, domain STRING, PRIMARY KEY (name));")
        conn.execute("CREATE NODE TABLE Technology (name STRING, PRIMARY KEY (name));")
        conn.execute("CREATE NODE TABLE Monopoly (name STRING, PRIMARY KEY (name));")
        conn.execute("CREATE NODE TABLE Startup (name STRING, founder_age INT64, focus STRING, PRIMARY KEY (name));")
        conn.execute("CREATE NODE TABLE Competitor (name STRING, architecture STRING, flaw STRING, PRIMARY KEY (name));")
        conn.execute("CREATE NODE TABLE Opportunity (description STRING, PRIMARY KEY (description));")

        # --- 2. DEFINE RELATIONSHIP TABLES (SCHEMA) ---
        print("Creating Relationship Tables...")
        conn.execute("CREATE REL TABLE SOLVES (FROM Technology TO Constraint);")
        conn.execute("CREATE REL TABLE ENHANCES (FROM Technology TO Technology);")
        conn.execute("CREATE REL TABLE DOMINATES (FROM Monopoly TO Era);")
        conn.execute("CREATE REL TABLE SUPPORTS (FROM Monopoly TO Technology);")
        conn.execute("CREATE REL TABLE REQUIRES (FROM Monopoly TO Technology);")
        conn.execute("CREATE REL TABLE BYPASSES (FROM Monopoly TO Constraint);")
        conn.execute("CREATE REL TABLE MARKET_GAP (FROM Competitor TO Opportunity);")

        # --- 3. HYDRATE NODES (DATA INJECTION) ---
        print("Hydrating Nodes with ASI Report Data...")
        
        # Eras
        conn.execute("CREATE (e:Era {name: 'Trauma Transition', span: '2026-2030'})")
        conn.execute("CREATE (e:Era {name: 'Embodied Era', span: '2030-2035'})")
        conn.execute("CREATE (e:Era {name: 'ASI Equilibrium', span: '2035-2040'})")
        
        # Constraints
        conn.execute("CREATE (c:Constraint {name: '123 GW Energy Wall', domain: 'Thermodynamics'})")
        conn.execute("CREATE (c:Constraint {name: 'Von Neumann Bottleneck', domain: 'Hardware'})")
        conn.execute("CREATE (c:Constraint {name: 'Fitts Law', domain: 'Biology'})")
        conn.execute("CREATE (c:Constraint {name: 'Glial Barricade', domain: 'Biology'})")
        conn.execute("CREATE (c:Constraint {name: 'NdFeB Thermal Demagnetization', domain: 'Metallurgy'})")
        conn.execute("CREATE (c:Constraint {name: 'HALEU Shortage', domain: 'Nuclear'})")
        conn.execute("CREATE (c:Constraint {name: 'Stefan-Boltzmann Radiation', domain: 'Thermodynamics'})")
        conn.execute("CREATE (c:Constraint {name: 'Copper Structural Deficit', domain: 'Materials'})")
        conn.execute("CREATE (c:Constraint {name: 'Fiat Debt Collapse', domain: 'Economics'})")
        conn.execute("CREATE (c:Constraint {name: 'The Meaning Crisis', domain: 'Psychology'})")
        conn.execute("CREATE (c:Constraint {name: 'Geopolitical Export Controls', domain: 'Supply Chain'})")
        
        # Technologies
        conn.execute("CREATE (t:Technology {name: 'Photonic Compute'})")
        conn.execute("CREATE (t:Technology {name: 'Neuromorphic Chips'})")
        conn.execute("CREATE (t:Technology {name: 'Humanoid Robotics'})")
        conn.execute("CREATE (t:Technology {name: 'Sulfide Solid-State Batteries'})")
        conn.execute("CREATE (t:Technology {name: 'gSGFET Graphene BCI'})")
        conn.execute("CREATE (t:Technology {name: 'TRISO Fuel / FBCVD'})")
        conn.execute("CREATE (t:Technology {name: 'Liquid Metal MHD Pumps'})")
        conn.execute("CREATE (t:Technology {name: 'Co-Packaged Optics (CPO)'})")
        conn.execute("CREATE (t:Technology {name: 'Compute Standard / Botcoin'})")
        conn.execute("CREATE (t:Technology {name: 'Engineered Friction'})")
        conn.execute("CREATE (t:Technology {name: 'Sovereign Compute Airgaps'})")

        # Monopolies
        conn.execute("CREATE (m:Monopoly {name: 'Photonic Interconnects'})")
        conn.execute("CREATE (m:Monopoly {name: 'Robotic Core Exchange MRO'})")
        conn.execute("CREATE (m:Monopoly {name: 'Drive-Through Metrology'})")
        conn.execute("CREATE (m:Monopoly {name: 'FHE Neural Enclaves'})")
        conn.execute("CREATE (m:Monopoly {name: 'FBCVD Machinery for SiC'})")
        conn.execute("CREATE (m:Monopoly {name: 'MHD Pump Controllers for Gallium'})")
        conn.execute("CREATE (m:Monopoly {name: 'ELSFP High-Temp Lasers'})")
        conn.execute("CREATE (m:Monopoly {name: 'Synthetic Graphite Production'})")
        conn.execute("CREATE (m:Monopoly {name: 'Subterranean AML Data Centers'})")
        conn.execute("CREATE (m:Monopoly {name: 'Deep Sea Nodule Extraction'})")
        conn.execute("CREATE (m:Monopoly {name: 'Neocameral Corporate City-States'})")

        # --- 4. HYDRATE RELATIONSHIPS ---
        print("Hydrating Relationships...")
        
        # Matches and merges
        queries = [
            "MATCH (t:Technology {name: 'Photonic Compute'}), (c:Constraint {name: 'Von Neumann Bottleneck'}) CREATE (t)-[:SOLVES]->(c)",
            "MATCH (t:Technology {name: 'gSGFET Graphene BCI'}), (c:Constraint {name: 'Fitts Law'}) CREATE (t)-[:SOLVES]->(c)",
            "MATCH (t:Technology {name: 'gSGFET Graphene BCI'}), (c:Constraint {name: 'Glial Barricade'}) CREATE (t)-[:SOLVES]->(c)",
            "MATCH (t1:Technology {name: 'Sulfide Solid-State Batteries'}), (t2:Technology {name: 'Humanoid Robotics'}) CREATE (t1)-[:ENHANCES]->(t2)",
            
            "MATCH (m:Monopoly {name: 'Photonic Interconnects'}), (e:Era {name: 'Trauma Transition'}) CREATE (m)-[:DOMINATES]->(e)",
            "MATCH (m:Monopoly {name: 'Robotic Core Exchange MRO'}), (e:Era {name: 'Embodied Era'}) CREATE (m)-[:DOMINATES]->(e)",
            "MATCH (m:Monopoly {name: 'FHE Neural Enclaves'}), (e:Era {name: 'ASI Equilibrium'}) CREATE (m)-[:DOMINATES]->(e)",
            
            "MATCH (m:Monopoly {name: 'MHD Pump Controllers for Gallium'}), (t:Technology {name: 'Liquid Metal MHD Pumps'}) CREATE (m)-[:SUPPORTS]->(t)",
            "MATCH (t:Technology {name: 'Liquid Metal MHD Pumps'}), (c:Constraint {name: 'Stefan-Boltzmann Radiation'}) CREATE (t)-[:SOLVES]->(c)",
            
            "MATCH (m:Monopoly {name: 'Subterranean AML Data Centers'}), (c:Constraint {name: '123 GW Energy Wall'}) CREATE (m)-[:BYPASSES]->(c)",
            "MATCH (m:Monopoly {name: 'Synthetic Graphite Production'}), (c:Constraint {name: 'Geopolitical Export Controls'}) CREATE (m)-[:BYPASSES]->(c)",
            "MATCH (m:Monopoly {name: 'Deep Sea Nodule Extraction'}), (c:Constraint {name: 'Copper Structural Deficit'}) CREATE (m)-[:BYPASSES]->(c)",
            
            "MATCH (t:Technology {name: 'Compute Standard / Botcoin'}), (c:Constraint {name: 'Fiat Debt Collapse'}) CREATE (t)-[:SOLVES]->(c)",
            "MATCH (t:Technology {name: 'Engineered Friction'}), (c:Constraint {name: 'The Meaning Crisis'}) CREATE (t)-[:SOLVES]->(c)",
            "MATCH (m:Monopoly {name: 'Neocameral Corporate City-States'}), (e:Era {name: 'ASI Equilibrium'}) CREATE (m)-[:DOMINATES]->(e)"
        ]
        
        for q in queries:
            conn.execute(q)

        print("\nSUCCESS: KuzuDB Schema initialized and data completely hydrated!")
        
    except Exception as e:
        print(f"\nFATAL ERROR during schema creation: {e}")

if __name__ == "__main__":
    init_and_hydrate_graph()
