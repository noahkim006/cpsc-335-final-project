# CPSC 335 Final Project — BloodLink

## Project Overview

Bloodlink is a project that explores the different algorithms we explored in our class lectures and assignments. These different algothms were applied to a real life scenario through this BloodLink project, a website that explores algorithm efficiency in terms of a hospitals blood unit management system. 

---

## Project Demo

**Project Link:** [https://github.com/noahkim006/cpsc-335-final-project]

---

## Algorithm Implementations

### 1. Hash Table — `build_index()`

![Hash Table Demo](images/cpsc_final_project_part_1.png)
Uses hash table to record blood information. Due to the use of a hash table, we have access to duplicate checking and specific blood unit look ups with an expected computation time of O(1). The `build_index()` function itself has a computation time of O(n) since we need to loop over every record in the given dataset and add each to the resulting dictionary.


---

### 2. Divide and Conquer — `merge_sort()` & `lower_bound()`

![Divide and Conquer Demo](images/cpsc_final_project_part_2.png)
Merge sort efficiently sorts a given list of items by breaking the original list into smaller halves until we have 2 sorted halves, then merging them back together to have a sorted list. The lower bound function is implemented through binary search, an algorithm that finds a certain target by continuously splitting a sorted list in half until they reach their desired target. Merge sort has an estimated computation time of O(n log n). Lower bound using binary search has an estimated computation time of O(log n)

---

### 3. Priority Queue — `MinHeap`
![MinHeap](images/cpsc_final_project_part_3.png)
Minheap data structure used to prioritize blood units that are to expire the soonest. Minheap is preferred in this case since we can always access the most prioritized blood unit with the soonest expiry time using the peek or pop functions, peek having an expected computation time of O(n) and pop having a time of O(log n). Minheap preserved priority order with the soonest expiry always at top.

---

### 4 & 5. Greedy Algorithm / Dynamic Programming — `greedy_select()` - `dp_select()`
![Greedy Algorithms](images/cpsc_final_project_part_4_5.png)

Greedy algorithm implemented to choose the best value per unit of weight first without having the ability to backtrack on choices. Implemented using our previously defined merge sort, it orders the blood units in descending order accorgind to the ratio of value and weight, and uses the most optimal blood unit at each local step to fill its capacity. Greedy algorithm has an expected computation time of O(n log n). Dynamic programming is a technique that breaks the given problem into subproblems and builds the optimal solution using the optimal solutions to the subproblems. This leads to the globally optimal solution, but with an expected computation time of O(number of items * capacity)

---


### 6. Graph Algorithms

![Graph Algorithms](images/cpsc_final_project_part_6.png)

#### Breadth-First Search (BFS) — `bfs_reachable()`
Starting from a given node, BFS explores the graph by repeatedly looking at nodes level by level before moving onto the next depth of nodes. The `bfs_reachable()` function has an expected computation time of O(V + E), where V is the number of vertices (nodes) and E is the number of edges (connections between nodes).

#### Dijkstra's Algorithm — `dijkstra()`
Djiktra's Algorithm finds the shortest paths from a starting node to all reachable nodes using a min-heap priority queue. Djikstra's Algorithm has an expected computation time of O((V + E) log V), where V is number of vertices and E is number of edges.


#### Kruskal's Algorithm — `mst_kruskal()`
Kruskal's Algorithm builds a minimum spanning tree by selecting the lowest-cost edges while avoiding cycles using Union-Find. Using our merge sort implementation from before, the estimated computation time for Kruskal's Algorithm to build a min. spanning tree of all the blood samples provided would be O(E log E)

---

### 7. String Matching — `kmp_search()`
Implements the Knuth-Morris-Pratt algorithm to search for occurrences of a pattern within a string. Uses an LPS (Longest Proper Prefix that is also a Suffix) table to avoid repeat or unneccessary comparisons that would increase computation time. Using an LPS table, the expected computation time of the KMP algorithm is O(n + m) where n is the number of characters in the text and m is the pattern length. 

---

### 8. Traveling Salesman Problem (TSP)

![Traveling Salesman Problem Demo](images/cpsc_final_project_part_8.png)

#### Brute Force — `tour_brute_force()`

Brute force algorithm implemented to find the shortest possible route for delivering blood units to each selected hospital before returning to the Regional Blood Center. The algorithm checks every possible ordering of the selected hospitals and keeps track of the route with the lowest total travel cost. This guarantees the globally optimal solution, but with an expected computation time of O(n × n!) where n is the number of hospital stops.

#### Heuristic — `tour_heuristic()`

The heuristic algorithm uses nearest neighbor to build an initial route by repeatedly selecting the closest unvisited hospital. After the initial route is built, 2-opt optimization is used to reverse different segments of the route until no further improvements can be made to the total travel cost. Nearest neighbor has an estimated computation time of O(n²), while each pass of 2-opt has a computation time of O(n³) in our implementation. Unlike brute force, the heuristic does not guarantee the globally optimal solution.

Using 7 selected hospitals, the brute force algorithm checks all 5,040 possible orderings and finds an optimal travel time of 98 minutes. The heuristic algorithm also finds a travel time of 98 minutes without having to check every possible ordering, resulting in a 0% difference between the two algorithms.

---
- **Purpose:** Find a good route efficiently.
- **Trade-off:** Faster than brute force, but does not guarantee the optimal solution.
---

## Testing

The algorithm implementations can be tested using:

```bash
python check_project.py
```

This script checks the correctness of the implemented algorithms.
