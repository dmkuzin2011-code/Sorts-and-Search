def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]

def union(parent, rank, x, y):
    rx, ry = find(parent, x), find(parent, y)
    if rank[rx] < rank[ry]:
        parent[rx] = ry
    elif rank[rx] > rank[ry]:
        parent[ry] = rx
    else:
        parent[ry] = rx
        rank[rx] += 1

def kruskal(vertices, edges):
    edges.sort(key=lambda e: e[2])
    parent = {v: v for v in vertices}
    rank = {v: 0 for v in vertices}
    mst = []

    for u, v, w in edges:
        if find(parent, u) != find(parent, v):
            union(parent, rank, u, v)
            mst.append((u, v, w))

    return mst
    #O(E log E)
    #O(V + E)
