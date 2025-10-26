def has_good_subarray(nums, k):
    """
    Determine if a given array contains a subarray of at least two elements 
    whose sum is a multiple of k.
    
    Args:
        nums: List of integers
        k: The target number to check divisibility against
    
    Returns:
        bool: True if there exists a good subarray, False otherwise
    
    Approach:
        - Use prefix sum with modulo k
        - If two prefix sums have the same modulo k and are at least 2 positions apart,
          the subarray between them sums to a multiple of k
        - Handle the special case where a prefix sum itself is 0 (meaning starting
          from index 0 works)
    """
    n = len(nums)
    if n < 2:
        return False
    
    # Map to store the first occurrence of each modulo value
    mod_map = {}
    
    # Initialize with 0 at position -1 (for subarrays starting at index 0)
    mod_map[0] = -1
    
    prefix_sum = 0
    
    for i in range(n):
        prefix_sum = (prefix_sum + nums[i]) % k
        
        if prefix_sum in mod_map:
            # Found a prefix with same modulo
            # Check if they are at least 2 positions apart
            prev_index = mod_map[prefix_sum]
            if i - prev_index >= 2:
                return True
        else:
            mod_map[prefix_sum] = i
    
    return False


# Test cases
def test_solution():
    """Test the solution with various test cases"""
    
    # Test case 1: Basic example
    print("Test 1:", has_good_subarray([23, 2, 4, 6, 7], 6))  # Expected: True
    # Subarray [2, 4] sums to 6, which is divisible by 6
    
    # Test case 2: Another example
    print("Test 2:", has_good_subarray([23, 2, 6, 4, 7], 6))  # Expected: True
    # Subarray [2, 6, 4] sums to 12, which is divisible by 6
    
    # Test case 3: No good subarray
    print("Test 3:", has_good_subarray([1, 2, 3, 4], 10))  # Expected: False
    
    # Test case 4: Single element (edge case)
    print("Test 4:", has_good_subarray([1], 10))  # Expected: False
    
    # Test case 5: Two elements that work
    print("Test 5:", has_good_subarray([5, 5], 10))  # Expected: True
    
    # Test case 6: Subarray starting at index 0
    print("Test 6:", has_good_subarray([10, 5, 3], 5))  # Expected: True
    
    # Test case 7: Negative numbers
    print("Test 7:", has_good_subarray([1, -1, 3], 3))  # Expected: True


if __name__ == "__main__":
    test_solution()
