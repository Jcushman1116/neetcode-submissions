from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        top_counts = count.most_common(k)

        top_k_elements = [item[0] for item in top_counts]
        return top_k_elements