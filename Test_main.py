import unittest
from main import GRAPH, bfs, dfs

class PathfindingTests(unittest.TestCase):
    def test_bfs_finds_route(self):
        route = bfs(GRAPH, "Catarman Municipal Hall", "University of Eastern Philippines")
        self.assertIsNotNone(route)
        self.assertEqual(route[0], "Catarman Municipal Hall")
        self.assertEqual(route[-1], "University of Eastern Philippines")

    def test_dfs_finds_route(self):
        route = dfs(GRAPH, "Catarman Public Market", "Catarman Airport")
        self.assertIsNotNone(route)
        self.assertEqual(route[0], "Catarman Public Market")
        self.assertEqual(route[-1], "Catarman Airport")

    def test_same_start_and_destination(self):
        route = bfs(GRAPH, "Catarman Municipal Hall", "Catarman Municipal Hall")
        self.assertEqual(route, ["Catarman Municipal Hall"])

    def test_no_route_on_disconnected_graph(self):
        disconnected = {"A": ["B"], "B": ["A"], "C": []}
        self.assertIsNone(bfs(disconnected, "A", "C"))
        self.assertIsNone(dfs(disconnected, "A", "C"))

if __name__ == "__main__":
    unittest.main()
