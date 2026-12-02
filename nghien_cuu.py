"""Thử nghiệm thuật toán Timsort của Python (hàm sorted):
1. Đo thời gian sorted() trên 200.000 số ở 4 kịch bản dữ liệu.
2. Minh họa tính ổn định (stability) khi có nhiều người chơi bằng điểm.
"""
import random
import timeit

SIZE = 200000


def measure_sorted(data, number=5):
    """Đo thời gian trung bình (ms) của sorted(data) qua number lần chạy."""
    elapsed = timeit.timeit(lambda: sorted(data), number=number)
    return (elapsed / number) * 1000


def run_sorted_experiments():
    """Đo sorted() trên 200.000 số với 4 dạng phân bố dữ liệu."""
    rng = random.Random(42)

    random_data = [rng.randint(0, SIZE) for _ in range(SIZE)]
    sorted_data = list(range(SIZE))
    reversed_data = list(range(SIZE, 0, -1))

    nearly_sorted = list(range(SIZE))
    swaps = SIZE // 100  # 1% số phần tử
    for _ in range(swaps):
        i = rng.randrange(SIZE)
        j = rng.randrange(SIZE)
        nearly_sorted[i], nearly_sorted[j] = nearly_sorted[j], nearly_sorted[i]

    cases = [
        ("Ngẫu nhiên", random_data),
        ("Đã xếp", sorted_data),
        ("Xếp ngược", reversed_data),
        ("Đã xếp, đảo 1%", nearly_sorted),
    ]

    print(f"Đo sorted() trên {SIZE:,} số:")
    for label, dataset in cases:
        ms = measure_sorted(dataset)
        print(f"- {label}: {ms:.2f} ms")


def demo_stability():
    """Minh họa tính ổn định (stability) của sorted() với dữ liệu bằng điểm."""
    players = [
        ["ShadowFox", 2350],
        ["Bông", 1980],
        ["KiraVN", 2350],
        ["Zed99", 1980],
        ["An", 2350],
    ]
    ranked = sorted(players, key=lambda player: player[1], reverse=True)
    print("\nMinh họa tính ổn định (sắp xếp giảm dần theo điểm):")
    print("Danh sách đăng ký gốc:", players)
    print("Sau sorted(..., reverse=True):", ranked)
    print("Nhận xét: Nhóm 2350 điểm vẫn giữ đúng thứ tự ShadowFox -> KiraVN -> An;")
    print("nhóm 1980 điểm vẫn giữ đúng thứ tự Bông -> Zed99.")


if __name__ == "__main__":
    run_sorted_experiments()
    demo_stability()

