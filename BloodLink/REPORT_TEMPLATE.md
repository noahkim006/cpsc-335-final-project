# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: BloodLink
- Student A (Parts 1, 2, 3, 7): Noah Kim
- Student B (Parts 4, 5, 6): Haroon Waqar
- Why we chose this project (2-3 sentences):
We chose this project because we believed that this project most closely resembles a real life situation that could be solved with the application of proper data strucures. 
## 2. Links
- Live app (Streamlit Community Cloud): ![Project Demo](https://cpsc-335-final-project-cx99h7wg3f3x4heg566jii.streamlit.app/)
- GitHub repository: ![GitHub Repo](https://github.com/noahkim006/cpsc-335-final-project)

## 3. Self-check result
Paste a screenshot of `python check_project.py` (the summary lines).
![Check Summary](../images/cpsc_final_project_check_summary.png)


## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | O(n) | Hash tables allow for item lookup by id, which removes the need to search through every item until we find our target. The `build_index()` function itself has a complexity of O(n) because we needed to loop through the list of records to create the dictionary. | 
| 2 | merge_sort | O(n log n) | The splitting of the original array into 2 separate halves creates log(n) levels of subarrays, and it takes O(n) steps to merge them all back together, leading to an O(n log n) |
| 2 | lower_bound | O(log n)| `lower_bound()` is implemented using binary search, an algorithm that repeatedly discards half of the sorted list until its target is found. Repeatedly splitting the sorted array into halves cuts the search space into halves at each iteration, which leads to O(log n) |
| 3 | MinHeap.push / pop | O(log n) | Due to the implementation nature of a min heap being a binary tree, we know that the height of the tree will be log(n). When pushing an element, it is placed at the bottom of the heap and might need to travel upwards to complete the minheap structure. The maximum can travel at most the height of the tree, leading to O(log n). When popping an element, we remove the root node and move the last element in the heap to the root node. Then, to complete the minheap structure, we need to swap the new root node with its smallest child repeatedly until the minheap structure is remade |
| 4 | greedy_select | O(n log n) | Sorting our list of items using merge sort takes O(n log n) complexity and looping through the sorted items to find the most valid item at each step takes O(n). O(n log n) dominates O(n). |
| 5 | dp_select | O(n * capacity) | The size of our dp table is n * capacity and we check every single cell to find the optimal answer to every subproblmem. This leads to the O(n * capacity) complexity. |
| 6 | bfs_reachable | O(V + E) | This implementation of BFS is done using an adjacency list. Since BFS is an algoritm that searches all possible neighbors to a node level by level using a queue, we visit each vertice and node once which leads to the O(V + E) complexity|
| 6 | dijkstra | O((V + E) log V) | This implementation of Djikstras uses our Minheap, which has O(log V) functions like push and pop. O(V + E) comes from the fact that we check every node and vertice once. |
| 6 | mst_kruskal | O(E log E) | We initially sort the edges by cost using our merge sort, which takes O(E log E). We then loop over the sorted list, which takes O(E). O(E log E) dominates O(E). |
| 7 | kmp_search | O(n + m) | Building the lps table takes O(m) complexity looping through the pattern text. The searching portion of this implementation takes O(n) complexity for looping through the text left to right. Combining the two creates O(n + m)|
| 8 | tour_brute_force | O(n × n!) | The brute force algorithm checks all n! possible orderings of the selected hospitals and takes O(n) time to calculate the total travel cost of each ordering. |
| 8 | tour_heuristic | O(n² + p × n³) | Nearest neighbor takes O(n²) to build the initial route, while each pass of 2-opt takes O(n³) to check segment reversals and calculate their travel costs, where p is the number of passes. |

## 5. Doubling test (Speed report tab)
Run the doubling test for TWO functions. For each, paste the table (or a screenshot) and answer:
![Merge Sort Doubling Test](../images/cpsc_final_project_merge_sort_doubling.png)
![DP Doubling Test](../images/cpsc_final_project_dp_doubling.png)
- What ratio do you see when n doubles?
The doubling test for `merge_sort()` shows a ratio floating around 2. Since ratio is calculated by dividing the time it takes for doubled input size over original input size, this confirms that merge sort runtime increases by around 2 with each doubling of input size. The doubling test for `dp_select()` shows the ratio also hovering around 2, which is consistent with our runtime also increasing by around 2 with each doubling.
- Does it match your Big-O? If not, why might that be?
The doubling test matches for both the expected Big-Os of `merge_sort()` and `dp_select()`. Both ratios show a value of around 2, which is consistent with both algorithms Big-O (O(n log n) and O(n * capacity) respectively) being slightly more than linear. 

## 6. Greedy vs dynamic programming
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.

Assuming we have a capacity of 10 and we have a list of items defined as the following [(A, 6, 13, 2.17), (B, 5, 10, 2), (C, 5, 10 ,2)] with each value representing item, weight, value, and value/weight ratio respectively. In our greedy implementation, it would prioritize the item with the highest value / weight ratio and use item A to fill out capacity first. Then only 4 capacity remains, which makes it impossible to fit any more than the 1 item. Using our dynamic programming approach, we would break the problem up into smaller subproblems and explore every possible combination of items to most optimally fill our capacity, which in this case would be to use items B and C to use all of our available capacity.

## 7. The NP-hard part

- Up to how many stops does brute force finish in under 5 seconds on your laptop?

Using simulated travel distances, the brute force algorithm was able to compute a route with 10 stops in 2.9306 seconds. Increasing the number of stops to 11 resulted in a computation time of 34.2562 seconds, demonstrating how quickly the computation time increases as more stops are added.

- In one example, how far was the heuristic from the exact answer?

Using 7 selected hospitals in our BloodLink project, both the brute force and heuristic algorithms found a total travel time of 98 minutes. The difference between the two results was 0 minutes, meaning the heuristic was able to find the optimal solution in this scenario.

- In 2-3 sentences: why can't we use brute force for 50 stops?

Due to the factorial time complexity of brute force, increasing the number of stops to 50 would result in approximately 3.04 × 10⁶⁴ possible orderings. Checking every possible ordering would require an unreasonable amount of computation time, making the heuristic algorithm a more practical approach for larger inputs.

## 8. Limitations
- Two limitations of your app or of the simulated data.
One limitation from the simulated data is the fact that the edge travel times do not accurately reflect real world driving times. It does not take into account traffic situations, blocked roads, etc. Another limitation is the scalability. Our simulated data holds around a couple hundred entries, while a real world blood system tracking patients across multiple hospitals would need account for many more data entries, which would need more computation. 

## 9. Contributions
Each student writes 2-3 sentences on what they built and tested.

Noah Kim: I implemented and tested the functions required for Student A as well as writing the report. I performed doubling tests on the `merge_sort()` and `dp_select()` functions to find their doubling ratios and compared them to their expected Big-O complexities.

Haroon Waqar: I implemented and tested the brute force and heuristic functions as well as contributing to the report. I performed computation time tests on the `tour_brute_force()` function and compared the results of both algorithms to evaluate their efficiency and accuracy.
