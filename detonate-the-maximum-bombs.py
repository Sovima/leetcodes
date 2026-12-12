class Solution:
    def maximumDetonation(self, bombs: list[list[int]]) -> int:
        # define the graph by the bombs that can be reached from 
        # detonating a given bomb and 
        # then determine the size of the biggest cluster of connected
        # bombs. Note that this graph is directed because adjacent bombs 
        # can have different ranges
        from collections import defaultdict
        detonations = defaultdict(set)
        for i in range(len(bombs)):
            b = bombs[i]
            r = b[2]
            for j in range(len(bombs)): 
                if i == j: continue
                b2 = bombs[j]
                # see if the distance between the centers is smaller
                # than the radius of the current bomb
                d = math.sqrt((b[0] - b2[0]) ** 2 + (b[1] - b2[1]) ** 2)
                if d <= r:
                    detonations[i].add(j)
        # next, go through all nodes and calculate the size of the largest cluster
        
        largest_cluster = 0
        for j in range(len(bombs)):
            q = deque()
            q.append(j)
            cluster_size = 0  
            unvisited = [0 for i in range(len(bombs))]       
            while q:
                # mark as visited and add more to queue
                curr_node = q.pop()
                if unvisited[curr_node]: continue
                unvisited[curr_node] = 1
                cluster_size += 1
                # add adjacent unvisited nodes
                for n in detonations[curr_node]:
                    q.append(n)
            largest_cluster = max(largest_cluster, cluster_size)

        return largest_cluster

