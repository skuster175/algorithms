"""Transaction Sum Window — Moving Average over a sliding window."""


def moving_average(transactions: list[float], k: int) -> list[float]:
    """Return the moving average for each window of size k.

    Args:
        transactions: Stream of transaction amounts.
        k: Window size (must be >= 1).

    Returns:
        List of averages, one per valid window.
    """
    if k <= 0:
        raise ValueError("Window size k must be positive")
    if not transactions or k > len(transactions):
        return []

    result: list[float] = []
    window_sum = 0.0

    for i, amount in enumerate(transactions):
        window_sum += amount
        if i >= k:
            window_sum -= transactions[i - k]
        if i >= k - 1:
            result.append(window_sum / k)

    return result
