# Kruskal Algorithm
# ===============================

# Hàm tìm đại diện của một đỉnh (Disjoint Set)
def find(x, parent):
    while x != parent[x]:
        x = parent[x]
    return x

# Hàm hợp nhất 2 tập con
def union(x, y, parent):
    parent[find(x, parent)] = find(y, parent)

# Hàm Kruskal tìm MST
def kruskal(edges, num_vertices):
    edges.sort()  # sắp xếp theo trọng số
    parent = list(range(num_vertices))
    mst = []

    for w, u, v in edges:
        if find(u, parent) != find(v, parent):  # tránh chu trình
            union(u, v, parent)
            mst.append((u, v, w))

    return mst


# ===============================
# A. Đồ thị ban đầu + thêm cạnh (1,3,6)
print("=== A. Đồ thị ban đầu + cạnh (1,3,6) ===")
edges_A = [(1,0,1), (3,0,2), (4,1,2), (2,1,3), (5,2,3), (6,1,3)]
mst_A = kruskal(edges_A, 4)
print("Cây khung nhỏ nhất:", mst_A)
print("Tổng trọng số:", sum(w for _,_,w in mst_A))
print()

# ===============================
# B. Đồ thị lớn hơn (6 đỉnh)
print("=== B. Đồ thị có 6 đỉnh ===")
edges_B = [
    (4,0,1), (2,0,2), (5,1,2), (10,1,3),
    (3,2,3), (7,2,4), (8,3,4), (6,3,5), (1,4,5)
]
mst_B = kruskal(edges_B, 6)
print("Cây khung nhỏ nhất:", mst_B)
print("Tổng trọng số:", sum(w for _,_,w in mst_B))
print()

# ===============================
# C. Thay đổi trọng số (0,1): 1 → 3
print("=== C. Thay đổi trọng số (0,1) từ 1 → 3 ===")
edges_C = [(3,0,1), (3,0,2), (4,1,2), (2,1,3), (5,2,3)]
mst_C = kruskal(edges_C, 4)
print("Cây khung nhỏ nhất:", mst_C)
print("Tổng trọng số:", sum(w for _,_,w in mst_C))
