"""
You are given an array of integers nums and an integer k. There is a sliding window of size k that starts at the left edge of the array. The window slides one position to the right until it reaches the right edge of the array.

Return a list that contains the maximum element in the window at each step.

Example 1:  What are the codex? Is this codex here?  
Input: nums = [1,2,1,0,4,2,6], k = 3
  
Output: [2,2,4,4,6]

Explanation:
Window position             Heap               Max.     
---------------             -----              -----  
[1  2  1] 0  4  2  6                            2


We fill the heap with value,index pairs once the top value is out of the current range we keep popping until the max index is in our array

heap    (2,1)
     (1,0) (1,2)


 1 [2  1  0] 4  2  6                            2

 heap 2
     1 1
    0 1

 1  2 [1  0  4] 2  6                            4
 heap 2
     1 1
    0 1
 heap 4
     1  2
    0 1 1

 heap 2
     1 1
    1
 1  2  1 [0  4  2] 6                            4
 1  2  1  0 [4  2  6]                           6

 heap 2
     1 1

 [1 2 1] 0 4 2 6       Max
    L 
         R                2

  {1:0,2, 2:1}
  max = 2
  O(n)


You are given an array of integers nums and an integer k. There is a sliding window
of size k that starts at the left edge of the array. the Window slides one position to
the right until it reaches the right edge of the array.

Input: nums = [1,2,1,0,4,2,6], k = 3

Output: [2,2,4,4,6]

"""
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        heap = []
        # heap = [(-2,1),(-1,0),(-1,2)]
        for i in range(k):
            heap.append((-nums[i], i))
        heapq.heapify(heap)
        res.append(-heap[0][0])
        # res = [2,2]
        # for i in range(3, )
        # [1,2,1,0,4,2,6] len = 7
        # we want to loop when i = 4, j = 4 + 3 - 1 = 6
        for i in range(1, len(nums) - k + 1):
            # add newest element to the heap
            # heap = [(-4,4),(-2,1),(-1,0),(-1,2), (0,3)]
            heapq.heappush(heap,(-nums[i + k - 1], i + k - 1))
            # while the biggest element is outside of the current window. pop it off.
            while heap[0][1] < i:
                heapq.heappop(heap)
            res.append(-heap[0][0])
        return res
            
        