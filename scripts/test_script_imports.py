import sys
sys.path.insert(0, ".")

from scripts.seed_loops_1_to_10 import get_loop_data as g1
from scripts.seed_loops_11_to_20 import get_loop_data as g2
from scripts.seed_loops_21_to_30 import get_loop_data as g3
from scripts.seed_loops_31_to_40 import get_loop_data as g4

total_loops = 0
total_nodes = 0
total_edges = 0

for i in range(1, 41):
    if i <= 10:
        data = g1(i)
    elif i <= 20:
        data = g2(i)
    elif i <= 30:
        data = g3(i)
    else:
        data = g4(i)
    
    if data:
        total_loops += 1
        n_cnt = len(data.get("nodes", []))
        e_cnt = len(data.get("edges", []))
        total_nodes += n_cnt
        total_edges += e_cnt
        print(f"Loop {i:2d} [{data['name'][:35]:35}]: {n_cnt:2d} nodes, {e_cnt:2d} edges")
    else:
        print(f"Loop {i:2d}: MISSING DATA")

print(f"\nTotal loops verified: {total_loops}/40")
print(f"Total nodes across 40 loops: {total_nodes}")
print(f"Total edges across 40 loops: {total_edges}")
