class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # For each occurrence, increment the corresponding key in dict by one.
        # Sort dict in descending order and pop as many times as needed.
        # Ideally this should be a heap question
        my_dict = {}
        for i in nums:
            if i not in my_dict:
                my_dict[i] = 1
            my_dict[i] += 1
        output = []
        for i in range(k):
            max_key = max(my_dict, key=my_dict.get, default=None)
            my_dict.pop(max_key)
            output.append(max_key)
        return output
