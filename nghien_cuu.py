"""So sánh phát hiện mã trùng bằng Counter và bằng sắp xếp."""

from collections import Counter
from platform import platform, processor, python_version
from random import Random
from timeit import repeat

from cskh import duplicate_codes as duplicate_codes_sorted


def duplicate_codes(orders):
    counts = Counter(order["code"] for order in orders)
    return sorted(code for code, count in counts.items() if count >= 2)


if __name__ == "__main__":
    orders = [{"code": f"DH{i % 150_000:06d}"} for i in range(200_000)]
    Random(19).shuffle(orders)
    expected = duplicate_codes_sorted(orders)
    assert len(expected) == 50_000 and duplicate_codes(orders) == expected

    print(f"Python {python_version()} | {platform()} | {processor()}")
    for label, solve in (("Sắp xếp bản sao", duplicate_codes_sorted), ("Counter", duplicate_codes)):
        times = repeat(lambda: solve(orders), repeat=5, number=3)
        print(f"{label}: {min(times) / 3:.6f} giây/lượt")
