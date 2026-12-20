import unittest

from graph_structures import Graph, addEdge, generate_edges


class GraphStructureTests(unittest.TestCase):
    def test_graph_adt_creates_vertices_and_directed_weighted_edges(self):
        graph = Graph()
        graph.addEdge('A', 'B', 5)

        self.assertEqual(list(graph.getVertices()), ['A', 'B'])
        self.assertIn('A', graph)
        self.assertNotIn('C', graph)
        self.assertEqual(graph.getVertex('A').getWeight(graph.getVertex('B')), 5)
        self.assertEqual(graph.getVertex('B').connectedTo, {})

    def test_duplicate_vertex_does_not_increment_vertex_count(self):
        graph = Graph()
        first = graph.addVertex('A')

        self.assertIs(graph.addVertex('A'), first)
        self.assertEqual(graph.numVertices, 1)

    def test_matrix_keeps_zero_weight_distinct_from_missing_edge(self):
        graph = Graph()
        graph.addVertex('A')
        graph.addVertex('B')
        graph.addEdge('A', 'B', 0)

        vertices, matrix = graph.to_adjacency_matrix()
        self.assertEqual(vertices, ['A', 'B'])
        self.assertEqual(matrix, [[None, 0], [None, None]])

    def test_weighted_edge_list_and_iteration(self):
        graph = Graph()
        graph.addEdge('A', 'B', 4)

        self.assertEqual(graph.generate_edges(), [('A', 'B', 4)])
        self.assertEqual([vertex.getId() for vertex in graph], ['A', 'B'])
        self.assertEqual(str(graph.getVertex('A')), "A connectedTo: ['B']")

    def test_dictionary_edge_functions_preserve_direction_and_isolates(self):
        graph = {'a': ['c'], 'b': [], 'c': ['a']}
        addEdge(graph, 'b', 'c')
        self.assertEqual(generate_edges(graph), [('a', 'c'), ('b', 'c'), ('c', 'a')])
        self.assertEqual(graph['c'], ['a'])


if __name__ == '__main__':
    unittest.main()
