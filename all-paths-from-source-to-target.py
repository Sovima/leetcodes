class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        # start at node 0 and end at node len(graph)
        start_node = 0
        nodes = len(graph)

        next_nodes = [0 for i in range(nodes)]
        next_nodes[nodes - 1] = -1

        paths = []

        def get_paths(curr_node):
            # print(curr_node)
            # if you're at the last node, record the full path
            # by going through the prev array
            if curr_node == nodes - 1:
                curr_path = []
                next_node = 0
                # print(next_nodes)
                while next_node != -1:
                    curr_path.append(next_node)
                    next_node = next_nodes[next_node]
                paths.append(curr_path)
                return
            else:
                # otherwise, mark node as visited and go through all neighbours
                # go through the neighbours
                for i in graph[curr_node]:
                    # go to unvisited nodes
                    # print("Checking which nodes are unvisited")
                    # print(next_nodes)
                    if next_nodes[i] == 0 or next_nodes[i] == -1: 
                        next_nodes[curr_node] = i
                        get_paths(i)
                # unmark the node as visited
                next_nodes[curr_node] = 0

        get_paths(start_node)

        return paths

        
