import unittest

from search_algorithms import SEARCH_ALGORITHMS, run_search


class SearchAlgorithmTests(unittest.TestCase):
    def test_all_algorithms_find_values_in_sorted_data(self):
        values = [-8, -2, 0, 4, 9, 15, 22]

        for algorithm in SEARCH_ALGORITHMS:
            with self.subTest(algorithm=algorithm):
                index, trace = run_search(values, 9, algorithm)
                self.assertEqual(values[index], 9)
                self.assertTrue(trace)

    def test_all_algorithms_find_first_and_last_values(self):
        values = [-8, -2, 0, 4, 9, 15, 22]

        for algorithm in SEARCH_ALGORITHMS:
            for target in (values[0], values[-1]):
                with self.subTest(algorithm=algorithm, target=target):
                    index, _ = run_search(values, target, algorithm)
                    self.assertGreaterEqual(index, 0)
                    self.assertEqual(values[index], target)

    def test_all_algorithms_report_missing_values(self):
        values = [1, 3, 5, 7, 9, 11]

        for algorithm in SEARCH_ALGORITHMS:
            with self.subTest(algorithm=algorithm):
                index, _ = run_search(values, 8, algorithm)
                self.assertEqual(index, -1)

    def test_all_algorithms_handle_empty_data(self):
        for algorithm in SEARCH_ALGORITHMS:
            with self.subTest(algorithm=algorithm):
                index, trace = run_search([], 8, algorithm)
                self.assertEqual(index, -1)
                self.assertEqual(trace, [])

    def test_interpolation_search_handles_equal_values(self):
        index, _ = run_search([4, 4, 4, 4], 4, 'interpolation')
        self.assertEqual(index, 0)

    def test_linear_search_accepts_unsorted_data(self):
        index, _ = run_search([9, 2, 7, 4], 7, 'linear')
        self.assertEqual(index, 2)

    def test_ordered_searches_reject_unsorted_data(self):
        for algorithm, details in SEARCH_ALGORITHMS.items():
            if details['requires_sorted']:
                with self.subTest(algorithm=algorithm):
                    with self.assertRaisesRegex(ValueError, 'ascending order'):
                        run_search([9, 2, 7, 4], 7, algorithm)

    def test_unknown_algorithm_raises_value_error(self):
        with self.assertRaises(ValueError):
            run_search([1, 2, 3], 2, 'unknown')


if __name__ == '__main__':
    unittest.main()
