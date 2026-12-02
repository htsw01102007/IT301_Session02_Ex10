"""Nghiên cứu mở rộng về thuật toán sắp xếp Timsort của Python:
1. Đo thời gian sorted() trên 200.000 số với 4 dạng phân bố dữ liệu.
2. Minh họa tính ổn định (stability) trên dữ liệu người chơi bằng điểm.
"""
import random
import timeit

N = 200000


def make_datasets(n):
    """Tạo 4 tập dữ liệu n phần tử: ngẫu nhiên, đã xếp, xếp ngược, đã xếp nhưng đảo 1% vị trí."""
    rng = random.Random(42)
    random_data = [rng.randint(0, 1_000_000) for _ in range(n)]
    sorted_data = list(range(n))
    reversed_data = list(range(n, 0, -1))

    nearly_sorted = list(range(n))
    swaps = (n // 100) // 2  # Đổi chỗ 1.000 cặp = làm xáo trộn 2.000 vị trí (1% của 200.000)
    for _ in range(swaps):
        i = rng.randrange(n)
        j = rng.randrange(n)
        nearly_sorted[i], nearly_sorted[j] = nearly_sorted[j], nearly_sorted[i]

    return [
        ("Ngẫu nhiên", random_data),
        ("Đã xếp", sorted_data),
        ("Xếp ngược", reversed_data),
        ("Đã xếp, đảo 1%", nearly_sorted),
    ]


def benchmark_timsort(n=N, number=5):
    """Đo thời gian trung bình (ms) của sorted() trên từng dạng dữ liệu."""
    print(f"=== ĐO TIMSORT TRÊN {n:,} SỐ (trung bình {number} lần chạy) ===")
    print("Dạng dữ liệu | Thời gian sorted (ms)")
    for label, data in make_datasets(n):
        ms = (timeit.timeit(lambda d=data: sorted(d), number=number) / number) * 1000
        print(f"{label:15s} | {ms:.2f}")


def demo_stability():
    """Minh họa tính ổn định của sorted(): các phần tử bằng điểm giữ nguyên thứ tự đăng ký."""
    print("\n=== MINH HỌA TÍNH ỔN ĐỊNH (STABILITY) KHI BẰNG ĐIỂM ===")
    players = [
        ("ShadowFox", 2350, "đăng ký #1"),
        ("Bông", 1980, "đăng ký #2"),
        ("KiraVN", 2350, "đăng ký #3"),
        ("Zed99", 1980, "đăng ký #4"),
    ]
    ranked = sorted(players, key=lambda p: -p[1])
    for rank, (name, score, note) in enumerate(ranked, start=1):
        print(f"Hạng {rank}: {name:10s} | {score} điểm ({note})")


if __name__ == "__main__":
    benchmark_timsort()
    demo_stability()

