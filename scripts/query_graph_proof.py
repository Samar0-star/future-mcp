import time
import kuzu
import sys
import json

db_path = "./asi_graph_db"
success = False
attempts = 0

while not success and attempts < 1000:
    try:
        db = kuzu.Database(db_path)
        conn = kuzu.Connection(db)
        
        print("================ KÙZUDB LIVE AUDIT PROOF ================\n")
        
        # 1. Founder Node
        print("1. [FOUNDER NODE]")
        res = conn.execute("MATCH (f:Founder) RETURN f.name, f.age, f.location, f.vision, f.ultimate_goal, f.daily_system, f.operating_principles")
        while res.has_next():
            row = res.get_next()
            print(f"Name: {row[0]}")
            print(f"Age: {row[1]}")
            print(f"Location: {row[2]}")
            print(f"Vision: {row[3]}")
            print(f"Ultimate Goal: {row[4]}")
            print(f"Daily System: {row[5]}")
            print(f"Operating Principles: {row[6]}")
        print("\n" + "-"*60 + "\n")

        # 2. Mental Models
        print("2. [RECENT MENTAL MODELS INJECTED]")
        res_mm = conn.execute("MATCH (m:MentalModel) RETURN m.name, m.origin_thinker, m.description LIMIT 6")
        while res_mm.has_next():
            row = res_mm.get_next()
            print(f"• Model: {row[0]}")
            print(f"  Origin: {row[1]}")
            print(f"  Description: {row[2][:120]}...\n")
        print("-" * 60 + "\n")

        # 3. Decisions
        print("3. [STRATEGIC DECISIONS INJECTED]")
        res_d = conn.execute("MATCH (d:Decision) RETURN d.date, d.description, d.reasoning, d.lesson")
        while res_d.has_next():
            row = res_d.get_next()
            print(f"• Date: {row[0]}")
            print(f"  Decision: {row[1]}")
            print(f"  Reasoning: {row[2][:120]}...")
            print(f"  Lesson: {row[3]}\n")
        print("-" * 60 + "\n")

        # 4. Predictions
        print("4. [STRATEGIC PREDICTIONS INJECTED]")
        res_p = conn.execute("MATCH (p:Prediction) RETURN p.claim, p.confidence, p.timeframe, p.domain LIMIT 4")
        while res_p.has_next():
            row = res_p.get_next()
            print(f"• Claim: {row[0]}")
            print(f"  Confidence: {row[1]}% | Timeframe: {row[2]} | Domain: {row[3]}\n")
        print("-" * 60 + "\n")

        # 5. Table Counts Census
        print("5. [TOTAL DATABASE CENSUS]")
        tables = ["Founder", "MentalModel", "Decision", "Prediction", "Company", "Technology", "Constraint", "Era", "Monopoly"]
        for t in tables:
            try:
                cnt = conn.execute(f"MATCH (n:{t}) RETURN count(n)").get_next()[0]
                print(f"  {t.ljust(15)} : {cnt} nodes")
            except Exception as e:
                print(f"  {t.ljust(15)} : Table not found / error ({e})")

        print("\n================ END OF KÙZUDB PROOF ================")
        success = True
    except RuntimeError as e:
        if "lock" in str(e).lower():
            attempts += 1
            time.sleep(0.01)
        else:
            print("Fatal Database Error:", e)
            sys.exit(1)

if not success:
    print("Failed to acquire lock.")
    sys.exit(1)
