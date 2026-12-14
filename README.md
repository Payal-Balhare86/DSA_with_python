# DSA_with_python

Documenting my journey of learning the each concepts of  dsa with python 

Questions

1)Two Sum
There are two approaches to solve the Two Sum problem.
1. Brute Force Approach (Concept: Two For Loops)
- In this approach, we use two nested for loops.
- The first loop selects the first element from the array.
- The second loop traverses the remaining elements to find the second number.
- We add both numbers and check whether their sum is equal to the target.
- If the sum of two numbers matches the target, we return their indices.
Time Complexity: (O(n^2) (Because We use two nested loops to check different pairs of elements.)
2. Optimized Approach (Concept: Hash Map (Dictionary))
- In this approach, we use a single for loop and a dictionary.
- First, we calculate the required number using the difference method.
  required_number = target - current_number
- Then, we check whether the required number already exists in the dictionary.
- If the number exists, we return the index of the required number and the current number.
- Otherwise, we store the current number as a key and its index as a value in the dictionary.
- We continue this process until we find the required pair.
Time Complexity: (O(n) average case. (Because We use only one loop, and dictionary lookup takes (O(1) average time.)
