import unittest
from three_sum import Solution

class TestThreeSum(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()
    
    def test_basic_case(self):
        """Test basic case with multiple valid triplets"""
        nums = [-1, 0, 1, 2, -1, -4]
        expected = [[-1, -1, 2], [-1, 0, 1]]
        result = self.solution.threeSum(nums)
        # Sort both expected and result for comparison since order may vary
        expected.sort()
        result.sort()
        self.assertEqual(result, expected)
    
    def test_no_solution(self):
        """Test case where no triplets sum to zero"""
        nums = [0, 1, 1]
        expected = []
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)
    
    def test_all_zeros(self):
        """Test case with all zeros"""
        nums = [0, 0, 0]
        expected = [[0, 0, 0]]
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)
    
    def test_empty_array(self):
        """Test edge case with empty array"""
        nums = []
        expected = []
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)
    
    def test_less_than_three_elements(self):
        """Test edge case with less than 3 elements"""
        nums = [1, 2]
        expected = []
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)
    
    def test_single_element(self):
        """Test edge case with single element"""
        nums = [0]
        expected = []
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)
    
    def test_duplicates(self):
        """Test case with many duplicates"""
        nums = [-1, -1, -1, 0, 1, 1, 1]
        expected = [[-1, 0, 1]]
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)
    
    def test_all_positive(self):
        """Test case with all positive numbers"""
        nums = [1, 2, 3, 4, 5]
        expected = []
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)
    
    def test_all_negative(self):
        """Test case with all negative numbers"""
        nums = [-5, -4, -3, -2, -1]
        expected = []
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)
    
    def test_large_numbers(self):
        """Test case with large numbers"""
        nums = [-100000, 0, 100000]
        expected = [[-100000, 0, 100000]]
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)
    
    def test_multiple_zeros(self):
        """Test case with multiple zeros and other numbers"""
        nums = [0, 0, 0, 0, 1, -1]
        expected = [[-1, 0, 1], [0, 0, 0]]
        result = self.solution.threeSum(nums)
        expected.sort()
        result.sort()
        self.assertEqual(result, expected)
    
    def test_complex_case(self):
        """Test complex case with multiple valid combinations"""
        nums = [-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6]
        result = self.solution.threeSum(nums)
        # Verify no duplicates in result
        unique_triplets = set()
        for triplet in result:
            unique_triplets.add(tuple(sorted(triplet)))
        self.assertEqual(len(result), len(unique_triplets))
        
        # Verify all triplets sum to zero
        for triplet in result:
            self.assertEqual(sum(triplet), 0)
    
    def test_sorted_input(self):
        """Test with already sorted input"""
        nums = [-2, -1, 0, 1, 2]
        expected = [[-2, 0, 2], [-1, 0, 1]]
        result = self.solution.threeSum(nums)
        expected.sort()
        result.sort()
        self.assertEqual(result, expected)
    
    def test_reverse_sorted_input(self):
        """Test with reverse sorted input"""
        nums = [2, 1, 0, -1, -2]
        expected = [[-2, 0, 2], [-1, 0, 1]]
        result = self.solution.threeSum(nums)
        expected.sort()
        result.sort()
        self.assertEqual(result, expected)

if __name__ == '__main__':
    # Run specific test methods for demonstration
    suite = unittest.TestSuite()
    
    # Add all test methods
    test_methods = [
        'test_basic_case',
        'test_no_solution', 
        'test_all_zeros',
        'test_empty_array',
        'test_less_than_three_elements',
        'test_duplicates',
        'test_all_positive',
        'test_all_negative',
        'test_large_numbers',
        'test_multiple_zeros',
        'test_complex_case',
        'test_sorted_input',
        'test_reverse_sorted_input'
    ]
    
    for method in test_methods:
        suite.addTest(TestThreeSum(method))
    
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)