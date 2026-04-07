"""
Regression tests for average.py

Test for bug fix: Incorrect average calculation (off by +1)
"""
import unittest
from average import find_average


class TestFindAverage(unittest.TestCase):
    """Test cases for find_average function"""

    def test_average_basic_case(self):
        """Test basic average calculation with simple numbers"""
        # This is the exact test case from the original bug report
        result = find_average([10, 20, 30, 40])
        expected = 25.0
        self.assertEqual(result, expected,
                        f"Expected {expected}, got {result}")

    def test_average_single_number(self):
        """Test average with a single number"""
        result = find_average([42])
        expected = 42.0
        self.assertEqual(result, expected)

    def test_average_two_numbers(self):
        """Test average with two numbers"""
        result = find_average([10, 20])
        expected = 15.0
        self.assertEqual(result, expected)

    def test_average_with_floats(self):
        """Test average calculation with floating point numbers"""
        result = find_average([1.5, 2.5, 3.5])
        expected = 2.5
        self.assertAlmostEqual(result, expected, places=10)

    def test_average_with_negative_numbers(self):
        """Test average with negative numbers"""
        result = find_average([-10, -20, -30])
        expected = -20.0
        self.assertEqual(result, expected)

    def test_average_mixed_positive_negative(self):
        """Test average with mix of positive and negative numbers"""
        result = find_average([-10, 0, 10])
        expected = 0.0
        self.assertEqual(result, expected)

    def test_average_large_list(self):
        """Test average with a larger list of numbers"""
        numbers = list(range(1, 101))  # 1 to 100
        result = find_average(numbers)
        expected = 50.5
        self.assertEqual(result, expected)


if __name__ == '__main__':
    unittest.main()
