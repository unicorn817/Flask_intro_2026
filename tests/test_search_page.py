import unittest

from app import app


class SearchPageTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_works_page_links_to_search_algorithms(self):
        response = self.client.get('/works')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Search Algorithms', response.data)
        self.assertIn(b'/works/search', response.data)

    def test_linear_search_displays_result_and_trace_for_unsorted_values(self):
        response = self.client.post('/works/search', data={
            'values': '9, 1, 4',
            'target': '4',
            'algorithm': 'linear',
        })
        text = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('found 4 at index 2', text)
        self.assertIn('Search steps', text)

    def test_binary_search_explains_sorted_input_requirement(self):
        response = self.client.post('/works/search', data={
            'values': '9, 1, 4',
            'target': '4',
            'algorithm': 'binary',
        })
        text = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('needs numbers in ascending order', text)


if __name__ == '__main__':
    unittest.main()
