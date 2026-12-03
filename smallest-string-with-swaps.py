class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        groups = [-1 for i in s]

        # convert to dict to set
        from collections import defaultdict
        from collections import deque
        pairs_by_start = defaultdict(set)
        for pair in pairs:
            a = pair[0]
            b = pair[1]
            pairs_by_start[a].add(b)
            pairs_by_start[b].add(a)
        
        group_count = 0
        for n in range(len(s)):
            start = n
            if groups[n] != -1: continue
            q = deque()
            q.append(start)
            group_count += 1
            while q:
                curr_node = q.pop()

                # if curr node is not -1, it's been visited, continue
                # mark curr node with the group number
                if groups[curr_node] != -1: continue 
                groups[curr_node] = group_count

                # add next nodes into the queue
                for i in pairs_by_start[curr_node]:
                    if groups[i] == -1: q.append(i)
                

        # now, collect the letters for each group and order them and assign back
        group_letters = {g:"" for g in range(1, group_count + 1)}
        for i in range(len(groups)):
            letter = s[i]
            g = groups[i]
            group_letters[g] += letter
        # sort the letters
        group_letters = {g: [sorted(group_letters[g]), 0] for g in group_letters}

        out = ""
        for i in range(len(groups)):
            g = groups[i]
            if g == -1: out += s[i]
            else: 
                group_i =  group_letters[g][1]
                out += group_letters[g][0][group_i]
                group_letters[g][1] += 1

        return out
        



                



            



        
