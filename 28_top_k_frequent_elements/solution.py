"""Top K Frequent Elements."""
import heapq
from collections import Counter


def top_k_frequent_heap(nums: list[int], k: int) -> list[int]:
    """Return k most frequent elements using a min-heap.

    Args:
        nums: Input array.
        k: Number of top elements to return.

    Returns:
        List of k most frequent elements.
    """
    counts = Counter(nums)
    heap: list[tuple[int, int]] = []

    for elem, count in counts.items():
        if len(heap) < k:
            heapq.heappush(heap, (count, elem))
        elif count > heap[0][0]:
            heapq.heapreplace(heap, (count, elem))

    return [elem for _, elem in heap]


def top_k_frequent_bucket(nums: list[int], k: int) -> list[int]:
    """Return k most frequent elements using bucket sort — O(n).

    Args:
        nums: Input array.
        k: Number of top elements to return.

    Returns:
        List of k most frequent elements.
    """
    counts = Counter(nums)
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]

    for elem, count in counts.items():
        buckets[count].append(elem)

    result: list[int] = []
    for i in range(len(buckets) - 1, -1, -1):
        for elem in buckets[i]:
            result.append(elem)
            if len(result) == k:
                return result

    return result
