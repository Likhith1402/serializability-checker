def build_graph(conflicts):
    graph = {}
    for op1, op2 in conflicts:
        t1 = "T" + op1["txn"]
        t2 = "T" + op2["txn"]

        if t1 not in graph:
            graph[t1] = []

        if t2 not in graph[t1]:
            graph[t1].append(t2)

    return graph