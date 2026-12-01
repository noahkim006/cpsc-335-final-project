"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    index = {}
    duplicates = []
    for r in records:                   # loop through records
        data = r[key]                   # extract data record
        if data in index:               # check if data is already in the return value index and if already in duplicates
            if data not in duplicates:
                duplicates.append(data)
        else:
            index[data] = r
            
    return index, duplicates


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    if len(items) <= 1:        # handle base case of 0 and 1 items
        return items.copy()                 # return NEW list

    mid = len(items) // 2                   # find mid point of items 
    left = items[:mid]                      # get left half of items
    right = items[mid:]                     # get right half of items 

    left = merge_sort(left, key=key)        # recursively break down each side of items into smaller pieces
    right = merge_sort(right, key=key)      # until base case where they are sorted and built back up into 2 sorted lists for each half

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right): # go through each half and add to 
        if key(left[i]) <= key(right[j]):   
            result.append(left[i])      
            i += 1
        else:
            result.append(right[j])
            j += 1


    result.extend(left[i:])                 # add any left over elements
    result.extend(right[j:])

    return result
    


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    low = 0                                 # get lower and upper indicies of sorted items
    high = len(sorted_items)    

    while low < high:
        mid = (low + high) // 2             # find midpoint 
        if key(sorted_items[mid]) < target: # if the target value is greater than middle value, discard lower half of list 
            low = mid + 1
        else:
            high = mid                      # else if target is smaller than middle, discard upper half

    return low

# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        new_entry = (priority, self._count, item)   # create new_entry from given parameters
                                                    # and push to end of heap
        self._count += 1
        self._a.append(new_entry)

        index = len(self._a) - 1                    # index of new_entry
        while index > 0:
            parent_node_index = (index - 1) // 2
            priority_index, counter_index, item_index = self._a[index]
            priority_parent, counter_parent, item_parent = self._a[parent_node_index]

            # compare pushed node and parent node - if parent node is greater than current
            # swap the current and parent to keep structure of min heap
            if (priority_index, counter_index) < (priority_parent, counter_parent):
                self._a[index], self._a[parent_node_index] = self._a[parent_node_index], self._a[index]
                index = parent_node_index
            else:
                break

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        if len(self._a) == 0:
            raise IndexError
        
        priority, counter, item = self._a[0]
        return priority, item

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        if len(self._a) == 0:
            raise IndexError

        priority, counter, item = self._a[0]

        last_node = self._a.pop()

        if len(self._a) > 0:    # check if popping removed the last element in the heap
            self._a[0] = last_node

            index = 0
            while True:
                left_index = index * 2 + 1       # get left and right node index of current 
                right_index = index * 2  + 2     
                current = index

                # Comapare current index with its left and right child nodes
                # if current is greater than left than switch with left
                # if current is greter than right then switch with right
                # repeat this process until min heap structure is preserved 
                priority_current, counter_current, item_current = self._a[current]
                
                if left_index < len(self._a):
                    priority_left, counter_left, item_left = self._a[left_index]
                    if (priority_left, counter_left) < (priority_current, counter_current):
                        current = left_index
                        priority_current, counter_current = priority_left, counter_left

                if right_index < len(self._a):
                    priority_right, counter_right, item_right = self._a[right_index]
                    if (priority_right, counter_right) < (priority_current, counter_current):
                        current = right_index
                        priority_current, counter_current = priority_right, counter_right
                 
                # if current is the smallest node then minheap structure is preserved and can break otu of loop
                if current == index:
                    break

                # swap parent node iwth smallest child so it can keep bubbling down to keep minheap structure 
                self._a[index], self._a[current] = self._a[current], self._a[index]
                index = current

        return priority, item

# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_idsc, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    sorted_items = merge_sort(items, key=lambda x: -(x["value"] / x["weight"]))

    chosen_ids = []
    total_value = 0
    total_weight = 0
    remaining_cap = capacity

    for i in sorted_items:
        if i["weight"] <= remaining_cap:
            chosen_ids.append(i["id"])
            total_value += i["value"]
            total_weight += i["weight"]
            remaining_cap -= i["weight"]

    return chosen_ids, total_value, total_weight



# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    n = len(items)

    # initialize dp table with 0s
    dp_table = [[0] * (capacity + 1) for _ in range(n + 1)]

    # fill dp table with optimal solutions to all possible subproblems
    for i in range(1, n + 1):
        current_item = items[i - 1]
        current_weight = current_item["weight"]
        current_value = current_item["value"]

        for c in range(capacity + 1):
            dp_table[i][c] = dp_table[i - 1][c]

            if current_weight <= c:
                dp_table[i][c] = max(dp_table[i][c], current_value + dp_table[i - 1][c - current_weight])


    chosen_ids = []
    total_weight = 0
    c=  capacity

    # backtrack through the constructed dp table to find the best combination of items
    # to fill capacity optimally
    for i in range(n, 0, -1):
        if dp_table[i][c]  != dp_table[i - 1][c]:
            current_item = items[i - 1]

            chosen_ids.append(current_item["id"])
            total_weight += current_item["weight"]
            c -= current_item["weight"]

    chosen_ids.reverse()

    # constructing the dp table already tells us the maximum value possible with the 
    # bottom right cell of the table 
    total_value = dp_table[n][capacity]

    return chosen_ids, total_value, total_weight



# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    distances_from_start = {start:0}
    queue = deque([start])
    
    while queue:
        current = queue.popleft()

        # bfs checks all neighbors first before moving to next depth of nodes
        for neighbor, weight in graph[current]:

            # skip the blocked edge if there is one 
            if blocked_edge is not None:
                if (current, neighbor) == blocked_edge or (neighbor, current) == blocked_edge:
                    continue

            # calculate the distance from start node and append neighbor nods to find their distance from start
            if neighbor not in distances_from_start:
                distances_from_start[neighbor] = distances_from_start[current] + 1
                queue.append(neighbor)

    return distances_from_start


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    dist = {start: 0}                   # shortest known distances to each node in the graph
    prev = {start: None}                # stores previous node in shortest path
    heap = MinHeap()                    # what node to process next
    heap.push(0, start)


    while heap:                         # while there are still nodes to process
        current_distance, current_node = heap.pop()

        # if we already have a shorter path found compared to the current path we are looking at then we can skip
        # since there is a more optimal route already found
        if current_distance > dist[current_node]:
            continue

        # look at neighbor nodes of the current node and update the distance from starting node to each neighbor
        for neighbor, weight in graph[current_node]:
            new_distance = current_distance + weight

            # if we have not found neighbor node yet OR we  have found more optimal route
            # add / update the shortest known distance and add the updated node so we can explore its neighbors as well
            if neighbor not in dist or new_distance < dist[neighbor]:
                dist[neighbor] = new_distance
                prev[neighbor] = current_node

                heap.push(new_distance, neighbor)

    return dist, prev



def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """

    """
    RECALL: MST connect every node in graph while
             1) using smallest total edge weight
             2) never create cycle
             3) always v - 1 edges in graph where v is number of vertices 
    """

    # sort by edge value (ascending order)
    sorted_edges = merge_sort(edges, key= lambda e: e[2])

    parent_node = {node: node for node in nodes}

    # define union find functions to keep track of what nodes are already connected
    # this prevents kruskals from accidently creating a cycle (which makes the result not a MST)
    def find(node):
        if parent_node[node] != node:
            parent_node[node] = find(parent_node[node])
        
        return parent_node[node]

    # if two roots are NOT the same then they would belong to 2 different components in the graph
    # combingin 2 separate components is fine since it wont create a cycle
    def union(u, v):
        root_u = find(u)
        root_v = find(v)

        if root_u != root_v:
            parent_node[root_v] = root_u
            return True
        
        return False

    valid_edges = []
    total_cost = 0

    # loop through sorted edges and look for smallest edges that dont connect into a cycle
    for u, v, cost in sorted_edges:

        if union(u, v):
            valid_edges.append((u, v, cost))
            total_cost += cost

        if len(valid_edges) == len(nodes) - 1:
            break
    
    return valid_edges, total_cost

# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    pattern_length = len(pattern)
    if pattern_length == 0 or pattern_length > len(text):   # if pattern is empty of pattern longer than text - no possible matches
        return []

    lps = build_lps(pattern)
    j = 0                                                   # current pattern index
    matches = []                                            # store starting index of every match found

    for i, ch in enumerate(text):                           # loop through every index / character in the text
        while j > 0 and ch != pattern[j]:                   # handle mismaatch - use lps to avoid rechecking chars
            j = lps[j - 1]
        if ch == pattern[j]:                                # if current character matches increase j
            j += 1
        if j == pattern_length:                             # if entire pattern has been matched save starting index of match and use lps to find more overlapping matches
            matches.append(i - pattern_length + 1)
            j = lps[j - 1]

    return matches


def build_lps(pattern):
    lps = [0] * len(pattern)
    k = 0                                           # length of current matching prefix

    for i in range(1, len(pattern)):                # loop through the pattern
        while k > 0 and pattern[i] != pattern[k]:   # handle character mismatches
            k = lps[k - 1]                          # use previous lps value to find shorter prefix that could match

        if pattern[i] == pattern[k]:                # if matching then increase current matching prefix length
            k += 1

        lps[i]= k                                   # update lps table at cell of current character

    return lps


        


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    if len(stops) == 0:
        return [start], 0 

    best_order = []
    best_cost = float("inf")

    # Try every possible ordering of the stops
    for perm in permutations(stops):
        order = [start] + list(perm)
        cost = tour_cost(order, dist)

        # Update the best route if a cheaper one is found
        if cost < best_cost:
            best_order = order
            best_cost = cost

    return best_order, best_cost


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    if len(stops) == 0:
        return [start], 0
    
    order = [start]
    unvisited = list(stops)
    current = start

    # Nearest neighbor: choose the closest unvisited stop
    while unvisited:
        nearest = min(unvisited, key=lambda node: dist[current][node])

        order.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    best_cost = tour_cost(order, dist)

    # 2-opt: resverse segments to improve route
    improved = True

    while improved:
        improved = False

        for i in range(1, len(order)):
            for j in range(i + 1, len(order)):
                new_order = (
                    order[:i] +
                    order[i:j + 1][::-1] +
                    order[j + 1:] 
                )

                new_cost = tour_cost(new_order, dist)

                # Keep the reversal if it reduces the cost
                if new_cost < best_cost:
                    order = new_order
                    best_cost = new_cost
                    improved = True

    return order, best_cost


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
