import unittest

from app import app


class GraphPageTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_works_page_links_to_graph_tool(self):
        response = self.client.get('/works')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Graphs', response.data)
        self.assertIn(b'/works/graph', response.data)

    def test_graph_page_starts_empty_and_shows_representations(self):
        response = self.client.get('/works/graph')
        text = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('No vertices yet', text)
        self.assertIn('Adjacency matrix', text)
        self.assertIn('addEdge(from, to, weight=0)', text)

    def test_add_edge_creates_endpoints_and_matrix_entry(self):
        response = self.client.post('/works/graph', data={
            'action': 'add_edge',
            'graph_state': '{"vertices":[],"edges":[]}',
            'source': 'A',
            'destination': 'B',
            'weight': '7',
        })
        text = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('Added directed edge A → B.', text)
        self.assertIn('A → B', text)
        self.assertIn('weight 7', text)

    def test_bidirectional_edge_adds_both_directions(self):
        response = self.client.post('/works/graph', data={
            'action': 'add_edge',
            'graph_state': '{"vertices":["A","B"],"edges":[]}',
            'source': 'A',
            'destination': 'B',
            'weight': '3',
            'bidirectional': 'on',
        })
        text = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('Added connections between A and B.', text)
        self.assertEqual(text.count('weight 3'), 2)
        self.assertIn('A → B', text)
        self.assertIn('B → A', text)

    def test_inspect_shows_vertex_outgoing_connections(self):
        response = self.client.post('/works/graph', data={
            'action': 'inspect',
            'graph_state': '{"vertices":["A","B"],"edges":[["A","B",4]]}',
            'inspect_vertex': 'A',
        })
        text = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('Inspected vertex A.', text)
        self.assertIn('Vertex A', text)
        self.assertIn('weight 4', text)

    def test_example_button_loads_lecture_graph(self):
        response = self.client.post('/works/graph', data={'action': 'load_example'})
        text = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('Loaded the six-vertex weighted example', text)
        self.assertIn('Directed edges', text)
        self.assertIn('(0, 1)', text)

    def test_invalid_weight_is_reported_without_server_error(self):
        response = self.client.post('/works/graph', data={
            'action': 'add_edge',
            'graph_state': '{"vertices":[],"edges":[]}',
            'source': 'A',
            'destination': 'B',
            'weight': 'not-a-number',
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Enter a whole-number edge weight.', response.data)


if __name__ == '__main__':
    unittest.main()
