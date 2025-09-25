import heapq
from collections import defaultdict

# Danh sách các cạnh dưới dạng (u, v, trọng số)
edges = [
    (0, 1, 1),
    (0, 2, 3),
    (1, 2, 1),
    (1, 3, 4),
    (2, 3, 2),
    (2, 4, 5),
    (3, 4, 3),
    (3, 5, 6),
    (4, 5, 1),
]

# Tạo đồ thị dưới dạng danh sách kề
G = defaultdict(list)
for u, v, w in edges:
    G[u].append((v, w))  # cạnh từ u -> v
    G[v].append((u, w))  # vì đồ thị vô hướng nên thêm cả cạnh v -> u

# Bắt đầu thuật toán Prim từ đỉnh 0
start_node = 0
visited = set()
heap = [(0, start_node, -1)]  # (trọng số, đỉnh hiện tại, đỉnh cha)
total_weight = 0
mst_edges = []

print("➤ Quá trình chọn các cạnh của cây khung nhỏ nhất:")

while heap:
    weight, u, parent = heapq.heappop(heap)
    if u in visited:
        continue
    visited.add(u)
    total_weight += weight
    if parent != -1:
        print(f"-> Chọn cạnh ({parent}, {u}) với trọng số {weight}")
        mst_edges.append((parent, u, weight))
    
    for v, w in G[u]:
        if v not in visited:
            heapq.heappush(heap, (w, v, u))

print(f"\n✅ Tổng trọng số của cây khung nhỏ nhất: {total_weight}")