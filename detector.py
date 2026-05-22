from collections import defaultdict


class UndirectedGraph:

    def __init__(self, vertices: int):
        self.vertices = vertices
        self.adj: dict[int, list[int]] = defaultdict(list)

    def add_edge(self, u: int, v: int) -> None:
        self.adj[u].append(v)
        self.adj[v].append(u)

    def has_cycle(self) -> bool:
        visited = [False] * self.vertices

        for node in range(self.vertices):
            if not visited[node]:
                if self._dfs(node, parent=-1, visited=visited):
                    return True
        return False

    def _dfs(self, node: int, parent: int, visited: list[bool]) -> bool:
        visited[node] = True

        for neighbour in self.adj[node]:
            if not visited[neighbour]:
                if self._dfs(neighbour, parent=node, visited=visited):
                    return True
            elif neighbour != parent:
                return True
        return False


class DirectedGraph:

    def __init__(self, vertices: int):
        self.vertices = vertices
        self.adj: dict[int, list[int]] = defaultdict(list)

    def add_edge(self, u: int, v: int) -> None:
        self.adj[u].append(v)

    def has_cycle(self) -> bool:
        visited = [False] * self.vertices
        in_stack = [False] * self.vertices

        for node in range(self.vertices):
            if not visited[node]:
                if self._dfs(node, visited, in_stack):
                    return True
        return False

    def _dfs(self, node: int, visited: list[bool], in_stack: list[bool]) -> bool:
        visited[node] = True
        in_stack[node] = True

        for neighbour in self.adj[node]:
            if not visited[neighbour]:
                if self._dfs(neighbour, visited, in_stack):
                    return True
            elif in_stack[neighbour]:
                return True

        in_stack[node] = False
        return False


if __name__ == "__main__":

    g1 = UndirectedGraph(4)
    g1.add_edge(0, 1)
    g1.add_edge(1, 2)
    g1.add_edge(2, 0)
    g1.add_edge(2, 3)
    print("Graph 1 (0-1-2-0 triangle):")
    print(f"  has_cycle() -> {g1.has_cycle()}")

    g2 = UndirectedGraph(4)
    g2.add_edge(0, 1)
    g2.add_edge(1, 2)
    g2.add_edge(2, 3)
    print("\nGraph 2 (linear chain 0-1-2-3):")
    print(f"  has_cycle() -> {g2.has_cycle()}")

    g3 = UndirectedGraph(6)
    g3.add_edge(0, 1)
    g3.add_edge(3, 4)
    g3.add_edge(4, 5)
    g3.add_edge(5, 3)
    print("\nGraph 3 (disconnected; cycle in component B):")
    print(f"  has_cycle() -> {g3.has_cycle()}")

    g4 = DirectedGraph(4)
    g4.add_edge(0, 1)
    g4.add_edge(1, 2)
    g4.add_edge(2, 0)
    g4.add_edge(2, 3)
    print("\nGraph 4 (directed 0->1->2->0 cycle):")
    print(f"  has_cycle() -> {g4.has_cycle()}")

    g5 = DirectedGraph(4)
    g5.add_edge(0, 1)
    g5.add_edge(0, 2)
    g5.add_edge(1, 3)
    g5.add_edge(2, 3)
    print("\nGraph 5 (DAG - no cycle):")
    print(f"  has_cycle() -> {g5.has_cycle()}")

    g6 = DirectedGraph(3)
    g6.add_edge(0, 2)
    g6.add_edge(1, 2)
    print("\nGraph 6 (two paths to same node, no cycle):")
    print(f"  has_cycle() -> {g6.has_cycle()}")

    g7 = DirectedGraph(3)
    g7.add_edge(0, 1)
    g7.add_edge(1, 1)
    print("\nGraph 7 (self-loop on node 1):")
    print(f"  has_cycle() -> {g7.has_cycle()}")