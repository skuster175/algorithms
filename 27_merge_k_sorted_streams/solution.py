"""Merge K Sorted Streams using min-heap."""
import heapq
from typing import Iterator


def merge_k_sorted(streams: list[list[int]]) -> list[int]:
    """Merge K sorted lists into one sorted list.

    Args:
        streams: List of sorted lists.

    Returns:
        Single merged sorted list.
    """
    heap: list[tuple[int, int, int]] = []  # (value, stream_idx, element_idx)

    for i, stream in enumerate(streams):
        if stream:
            heapq.heappush(heap, (stream[0], i, 0))

    result: list[int] = []
    while heap:
        val, stream_idx, elem_idx = heapq.heappop(heap)
        result.append(val)
        next_idx = elem_idx + 1
        if next_idx < len(streams[stream_idx]):
            heapq.heappush(heap, (streams[stream_idx][next_idx], stream_idx, next_idx))

    return result


def merge_k_sorted_iter(streams: list[list[int]]) -> Iterator[int]:
    """Generator version of merge — yields elements one at a time."""
    heap: list[tuple[int, int, int]] = []
    for i, stream in enumerate(streams):
        if stream:
            heapq.heappush(heap, (stream[0], i, 0))

    while heap:
        val, stream_idx, elem_idx = heapq.heappop(heap)
        yield val
        next_idx = elem_idx + 1
        if next_idx < len(streams[stream_idx]):
            heapq.heappush(heap, (streams[stream_idx][next_idx], stream_idx, next_idx))
