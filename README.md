# lucban_noel_b_2D_Municipality_Route_Finder
Municipality Route Finder: Graph Pathfinding Project
Municipality modeled: Catarman, Northern Samar, Philippines Language: Python 3 (standard library only — no external packages)
How to run
python route_finder.py
The program displays the list of locations, asks for a starting point (Point A), a destination (Point B), and one of the two algorithms (1 = BFS, 2 = Dijkstra), then prints the route in order, or a clear error message.
Files
    • route_finder.py — complete console application (graph data + both algorithms + UI)
    • README.md — this file
Graph model
The poblacion (town proper) and outskirts of Catarman, Northern Samar are modeled as an undirected weighted graph: landmarks, public buildings, schools, barangays, and junctions are nodes; roads are edges weighted by approximate distance in meters. An adjacency list (dict of dicts) is built from an edge list, so every road is automatically stored in both directions.
    • 15 locations (nodes), 22 roads (edges)
    • One node, Sitio Ilawod, is intentionally left with no road data so the program can demonstrate the required “no route exists” case.
Assumptions: distances are approximate and rounded; the map is simplified (minor streets are omitted); all roads are two-way and always open.
Algorithms
    1. BFS (Breadth-First Search) — treats the graph as unweighted and returns the route with the fewest roads. O(V + E).
    2. Dijkstra’s algorithm — min-heap priority queue; returns the route with the shortest total distance. O((V + E) log V).
Both are implemented from scratch (only collections.deque and heapq are used as data structures — no pathfinding library). Every printed route is valid: each pair of consecutive locations shares an edge in the graph.
Sample output
BFS — fewest roads
Starting point: Catarman Municipal Hall
Destination: Barangay 5 (Poblacion)
> 1

Route found (BFS, fewest roads):
  Catarman Municipal Hall -> Catarman Town Plaza -> Barangay 5 (Poblacion)
  Roads traveled: 2   Distance: 2,600 m
Dijkstra — shortest distance (same pair, different valid route)
> 2

Route found (Dijkstra, shortest distance):
  Catarman Municipal Hall -> Catarman Town Plaza -> Catarman Public Market -> Barangay 5 (Poblacion)
  Distance: 1,550 m   Roads traveled: 3
Unknown location
Destination: Eiffel Tower
Error: unknown location 'Eiffel Tower'.
Please choose a name from the list above.
No route exists
Starting point: Catarman National Airport
Destination: Sitio Ilawod (no road data)
> 1

No route exists between Catarman National Airport and Sitio Ilawod (no road data).
Testing
Automated checks (all passing) cover: - route validity (every consecutive pair shares an edge) - BFS returns a minimum-edge route; Dijkstra a minimum-distance route, and the two legitimately differ for Municipal Hall -> Barangay 5 (Poblacion) - unknown and case-mismatched names are handled gracefully - no-route case with the isolated sitio, for both algorithms - start == destination; undirected symmetry; positive weights; no self-loops - connectivity: every non-isolated node is reachable from the Municipal Hall
Team member contributions
Member	Role / contributions
(Member 1)	Graph & map design — node/edge selection and distances
(Member 2)	BFS algorithm implementation and testing
(Member 3)	Dijkstra algorithm implementation and testing
(Member 4)	User interface, input validation, README, sample output
(Each member commits their own work to the shared GitHub repository.)
