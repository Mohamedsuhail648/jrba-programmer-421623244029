# Time and Space Complexity

| Function | Time Complexity | Space Complexity | Reason |
|---|---|---|---|
| binary_search | O(log n) | O(1) | The search range is divided into half during every iteration. |
| merge_sort | O(n log n) | O(n) | The list is divided recursively and merged into a sorted list. |
| find_duplicates | O(n + d log d) | O(n) | A set finds duplicates efficiently, and the duplicate results are sorted. |
| top_k_heaviest | O(n log n) | O(n) | The parcels are sorted by weight before selecting the first k. |
| shortest_route | O((V + E) log V) | O(V) | Dijkstra's algorithm uses a priority queue to find the shortest route. |

## Notation

- n = Number of items.
- V = Number of towns (vertices).
- E = Number of roads (edges).
- d = Number of unique duplicate IDs.