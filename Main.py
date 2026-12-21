"""
Municipality Route Finder: Catarman, Northern Samar
A console graph-pathfinding project using BFS and DFS.

This is an educational, simplified road/walkway network. Edges represent
assumed direct connections for the project model, not verified turn-by-turn
navigation or official road data.
"""

from collections import deque

# Each key is a modeled location (node). Each value lists directly connected
# locations (undirected edges). The 18 locations are based on recognizable
# public places/areas in Catarman; connections are simplified assumptions.
GRAPH = {
    "Catarman Municipal Hall": [
        "Catarman Public Market",
        "Catarman Church (Our Lady of the Annunciation)",
        "Catarman National High School",
        "University of Eastern Philippines",
    ],
    "Catarman Public Market": [
        "Catarman Municipal Hall",
        "Catarman Church (Our Lady of the Annunciation)",
        "Catarman Bus Terminal",
        "Catarman Port Area",
    ],
    "Catarman Church (Our Lady of the Annunciation)": [
        "Catarman Municipal Hall",
        "Catarman Public Market",
        "Catarman Plaza",
    ],
    "Catarman Plaza": [
        "Catarman Church (Our Lady of the Annunciation)",
        "Catarman Provincial Capitol",
        "Catarman National High School",
    ],
    "Catarman Provincial Capitol": [
        "Catarman Plaza",
        "Northern Samar Provincial Hospital",
        "Catarman Airport",
    ],
    "Northern Samar Provincial Hospital": [
        "Catarman Provincial Capitol",
        "University of Eastern Philippines",
        "Catarman National High School",
    ],
    "University of Eastern Philippines": [
        "Catarman Municipal Hall",
        "Northern Samar Provincial Hospital",
        "UEP Main Gate",
        "Catarman Airport",
    ],
    "UEP Main Gate": [
        "University of Eastern Philippines",
        "Catarman National High School",
        "Catarman Bus Terminal",
    ],
    "Catarman National High School": [
        "Catarman Municipal Hall",
        "Catarman Plaza",
        "Northern Samar Provincial Hospital",
        "UEP Main Gate",
        "Catarman Bus Terminal",
    ],
    "Catarman Bus Terminal": [
        "Catarman Public Market",
        "UEP Main Gate",
        "Catarman National High School",
        "Catarman Airport",
    ],
    "Catarman Airport": [
        "Catarman Provincial Capitol",
        "University of Eastern Philippines",
        "Catarman Bus Terminal",
        "Catarman Port Area",
    ],
    "Catarman Port Area": [
        "Catarman Public Market",
        "Catarman Airport",
        "Catarman Coastal Road Junction",
    ],
    "Catarman Coastal Road Junction": [
        "Catarman Port Area",
        "Catarman Barangay I (Poblacion)",
        "Catarman Barangay II (Poblacion)",
    ],
    "Catarman Barangay I (Poblacion)": [
        "Catarman Coastal Road Junction",
        "Catarman Barangay II (Poblacion)",
        "Catarman Municipal Hall",
    ],
    "Catarman Barangay II (Poblacion)": [
        "Catarman Coastal Road Junction",
        "Catarman Barangay I (Poblacion)",
        "Catarman Public Market",
    ],
    "Catarman Rural Health Unit": [
        "Catarman Municipal Hall",
        "Northern Samar Provincial Hospital",
    ],
    "Catarman Fire Station": [
        "Catarman Municipal Hall",
        "Catarman Public Market",
    ],
    "Catarman Police Station": [
        "Catarman Municipal Hall",
        "Catarman Plaza",
    ],
}

# Make every modeled connection two-way (an undirected graph).
for location, neighbors in list(GRAPH.items()):
    for neighbor in neighbors:
        if location not in GRAPH[neighbor]:
            GRAPH[neighbor].append(location)


def bfs(graph, start, destination):
    """Return a path with the fewest edges, or None if unreachable."""
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]
        if current == destination:
            return path

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])
    return None


def dfs(graph, start, destination):
    """Return the first path found by depth-first search, or None."""
    stack = [[start]]
    visited = set()

    while stack:
        path = stack.pop()
        current = path[-1]
        if current == destination:
            return path
        if current in visited:
            continue
        visited.add(current)

        # Reverse so that the first listed neighbor is explored first.
        for neighbor in reversed(graph[current]):
            if neighbor not in visited:
                stack.append(path + [neighbor])
    return None


def display_locations(graph):
    print("\nAVAILABLE LOCATIONS IN THE CATARMAN MODEL")
    print("-" * 48)
    for number, location in enumerate(graph, start=1):
        print(f"{number:>2}. {location}")


def choose_location(prompt, graph):
    """Accept a location by its displayed number or exact name."""
    while True:
        answer = input(prompt).strip()
        if answer.isdigit():
            index = int(answer) - 1
            locations = list(graph.keys())
            if 0 <= index < len(locations):
                return locations[index]
        else:
            for location in graph:
                if answer.casefold() == location.casefold():
                    return location
        print("Invalid location. Enter a listed number or the exact location name.")


def main():
    print("=" * 58)
    print(" MUNICIPALITY ROUTE FINDER: CATARMAN, NORTHERN SAMAR")
    print("=" * 58)
    print("This project uses a simplified, assumed connection network.")
    display_locations(GRAPH)

    start = choose_location("\nEnter the START location (number or name): ", GRAPH)
    destination = choose_location("Enter the DESTINATION (number or name): ", GRAPH)

    print("\nChoose a pathfinding algorithm:")
    print("1. BFS (Breadth-First Search) - fewest edges in this unweighted graph")
    print("2. DFS (Depth-First Search) - first valid path found")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        algorithm = "BFS"
        route = bfs(GRAPH, start, destination)
    elif choice == "2":
        algorithm = "DFS"
        route = dfs(GRAPH, start, destination)
    else:
        print("\nInvalid algorithm choice. Please run the program again.")
        return

    print(f"\nAlgorithm selected: {algorithm}")
    if route:
        print("Route found:")
        print(" -> ".join(route))
        print(f"Number of road/connection segments: {len(route) - 1}")
    else:
        print("No route exists between the selected locations in this graph.")

    print("\nNote: This is a classroom graph model, not a live navigation system.")


if __name__ == "__main__":
    main()
