class Solution(object):
    def supersequences(self, words):
        # 1) Collect letters
        letters_set = set()
        for w in words:
            letters_set.update(w)
        letters_list = sorted(letters_set)
        letter_to_idx = {c: i for i, c in enumerate(letters_list)}
        k = len(letters_list)

        # 2) Build adjacency, detect self-loops
        adj = [[] for _ in range(k)]
        same = [False]*k
        edge_set = set()
        for w in words:
            x = letter_to_idx[w[0]]
            y = letter_to_idx[w[1]]
            if x == y:
                same[x] = True
            else:
                adj[x].append(y)
                edge_set.add((x,y))

        # 3) Tarjan for “big SCC” checks
        sccs = self.tarjan_SCC(adj)

        # 4) Precompute 2-cycles
        two_cycles = []
        for (x,y) in edge_set:
            if (y,x) in edge_set and x < y:
                two_cycles.append((x,y))

        # 5) Precompute direct 3-cycles x->y, y->z, z->x
        three_cycles = []
        for x in range(k):
            for y in range(k):
                if (x,y) in edge_set:
                    for z in range(k):
                        if (y,z) in edge_set and (z,x) in edge_set:
                            if x != y and y != z and z != x:
                                cyc = tuple(sorted([x,y,z]))
                                three_cycles.append(cyc)
        three_cycles = list(set(three_cycles))
        
        # 5.5) Build in_edges for topological ordering check.
        # For every edge x->y, add x to in_edges[y]
        in_edges = [set() for _ in range(k)]
        for (x, y) in edge_set:
            in_edges[y].add(x)

        # 6) Backtrack over frequency assignments in {1,2} for each letter.
        min_sum = [float('inf')]
        solutions = []

        # The new helper: given candidate frequency assignment f (a list of length k),
        # check if there is an ordering (i.e. a permutation of the multiset)
        # so that for every edge x->y the FIRST occurrence of x comes before the LAST occurrence of y.
        # Equivalently, when we choose to place an occurrence of letter i that is the last one (i.e. when remaining[i]==1),
        # we require that every letter x with an edge x->i has already been placed.
        def valid_order(candidate):
            # candidate is the total frequency vector for the k letters.
            # Our DFS state is a tuple "remaining" of length k.
            from functools import lru_cache
            initial = tuple(candidate)
            
            @lru_cache(maxsize=None)
            def dfs(remaining):
                if sum(remaining) == 0:
                    return True
                # Compute "placed" = initial - remaining
                placed = [initial[i] - remaining[i] for i in range(k)]
                # Try to choose a letter to place next.
                for i in range(k):
                    if remaining[i] > 0:
                        # if this is the last occurrence of letter i,
                        # then for each letter x with an edge x->i, we must have placed[x] > 0.
                        if remaining[i] == 1:
                            skip = False
                            for x in in_edges[i]:
                                if placed[x] == 0:
                                    skip = True
                                    break
                            if skip:
                                continue
                        # Try choosing letter i.
                        new_remaining = list(remaining)
                        new_remaining[i] -= 1
                        if dfs(tuple(new_remaining)):
                            return True
                return False

            return dfs(initial)

        # 6) Backtracking over frequency choices.
        def backtrack(i, freq, cur_sum):
            if cur_sum > min_sum[0]:
                return
            if i == k:
                # (a) check big SCC rule
                if not self.check_scc_rule(freq, same, sccs):
                    return
                # (b) check 2-cycle rule
                for (x,y) in two_cycles:
                    if freq[x] + freq[y] < 3:
                        return
                # (c) check direct 3-cycle rule
                for cyc in three_cycles:
                    x,y,z = cyc
                    if freq[x] + freq[y] + freq[z] < 4:
                        return
                # **NEW**: check that a valid ordering of the multiset exists.
                if not valid_order(freq):
                    return

                # Record solution
                if cur_sum < min_sum[0]:
                    min_sum[0] = cur_sum
                    solutions[:] = []
                if cur_sum == min_sum[0]:
                    solutions.append(freq[:])
                return

            # For letters with a self-loop we only have one possibility.
            if same[i]:
                freq[i] = 2
                backtrack(i+1, freq, cur_sum+2)
                freq[i] = 0
            else:
                freq[i] = 1
                backtrack(i+1, freq, cur_sum+1)
                freq[i] = 0
                freq[i] = 2
                backtrack(i+1, freq, cur_sum+2)
                freq[i] = 0

        freq_arr = [0]*k
        backtrack(0, freq_arr, 0)

        # 7) Convert each solution to a 26-length frequency vector.
        ans = []
        for sol in solutions:
            row = [0]*26
            for idx, val in enumerate(sol):
                row[ord(letters_list[idx]) - ord('a')] = val
            ans.append(row)
        return ans

    def tarjan_SCC(self, adj):
        n = len(adj)
        stack = []
        in_stack = [False]*n
        low = [0]*n
        dfn = [-1]*n
        sccs = []
        time = [0]
        def dfs(u):
            dfn[u] = time[0]
            low[u] = time[0]
            time[0] += 1
            stack.append(u)
            in_stack[u] = True
            for v in adj[u]:
                if dfn[v] < 0:
                    dfs(v)
                    low[u] = min(low[u], low[v])
                elif in_stack[v]:
                    low[u] = min(low[u], dfn[v])
            if low[u] == dfn[u]:
                comp = []
                while True:
                    w = stack.pop()
                    in_stack[w] = False
                    comp.append(w)
                    if w == u:
                        break
                sccs.append(comp)
        for i in range(n):
            if dfn[i] < 0:
                dfs(i)
        return sccs

    def check_scc_rule(self, freq, same, sccs):
        # For a single letter:
        #    if there is a self-loop, frequency must be >= 2;
        #    otherwise at least 1.
        # For a multi–letter SCC, the sum of frequencies must be at least size+1.
        for comp in sccs:
            size = len(comp)
            ssum = sum(freq[v] for v in comp)
            if size == 1:
                v = comp[0]
                if same[v] and freq[v] < 2:
                    return False
                if not same[v] and freq[v] < 1:
                    return False
            else:
                if ssum < size + 1:
                    return False
        return True

