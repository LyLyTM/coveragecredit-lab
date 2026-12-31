"""Census số học abstract arXiv:2612.48111 (Coverage Is Not Credit).

Chỉ dùng thư viện chuẩn. Phân số chính xác bằng Fraction; phần trăm
trong abstract được đối xử như số đã làm tròn ở độ chính xác đã in.
"""
from fractions import Fraction
import math

PRODUCTS = 279            # sản phẩm validation
PANELS = 9                # panel mỗi sản phẩm
STOP_GRPO = 0             # GRPO / advantage amplification học dừng
STOP_CONSTRUCTED = 47     # constructed groups học dừng
STOP_W01 = (53, 54, 55)   # w=0,1 giữ dừng 53-55/279
SCORABLE = 236            # sản phẩm chấm chung được (w=0,5)
LOW_PANEL_W05 = Fraction(386, 100)   # giảm 3,86 điểm
LOW_PANEL_W01 = Fraction(146, 100)   # giảm trung bình 1,46 điểm
PREF_PCT = Fraction(665, 10)         # 66,5% mean non-tie preference
PAIRS = 540               # cặp product-seed
BRANCH_LAYOUT = (Fraction(102, 100), Fraction(115, 100))  # 1,02-1,15
BRANCH_HOTPOT = (Fraction(1816, 1000), Fraction(1373, 1000))


def rounds_to(k: int, n: int, pct: Fraction, dp: int = 1) -> bool:
    """k/n (phần trăm) có làm tròn half-up về pct ở dp thập phân không."""
    if n <= 0 or not 0 <= k <= n:
        return False
    scale = 10 ** dp
    value = Fraction(k * 100, n) * scale
    return Fraction(math.floor(value + Fraction(1, 2)), scale) == pct


def wilson(k: int, n: int, z: float = 1.959964):
    ph = k / n
    d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
    return (c - h) * 100, (c + h) * 100


def mcnemar_exact_p(b: int, c: int) -> float:
    """p hai phía exact cho bảng ghép cặp bất đồng (b, c)."""
    n = b + c
    if n == 0:
        return 1.0
    m = min(b, c)
    tail = sum(math.comb(n, i) for i in range(m + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def paired_gain_p_range(k_before: int, k_after: int, n: int):
    """Khoảng p McNemar khả thi khi chỉ biết hai biên trên cùng n.

    Bảng chéo không in nên số bất đồng s chạy từ |d| tới mức tối đa
    tương thích hai biên; p thuận lợi nhất khi mọi bất đồng cùng chiều.
    """
    d = k_after - k_before
    max_disc = min(k_before + k_after, 2 * n - k_before - k_after)
    ps = []
    for s in range(abs(d), max_disc + 1):
        if (s - d) % 2:
            continue
        ps.append(mcnemar_exact_p((s + d) // 2, (s - d) // 2))
    return min(ps), max(ps), abs(d), max_disc


def preference_pairs(limit: int = PAIRS):
    """Mọi (k, n), n <= limit, mà k/n làm tròn 1dp về 66,5%."""
    return [(k, n) for n in range(1, limit + 1) for k in range(n + 1)
            if rounds_to(k, n, PREF_PCT)]


def smallest_denominator(pct: Fraction, dp: int = 1, limit: int = 100000):
    for n in range(1, limit + 1):
        lo = max(0, int(float(pct) * n / 100) - 2)
        hi = min(n, int(float(pct) * n / 100) + 3)
        for k in range(lo, hi + 1):
            if rounds_to(k, n, pct, dp):
                return k, n
    raise ValueError(pct)


def point_drop_counts(points: Fraction, denominators):
    """Tử nguyên khả thi cho mức giảm `points` điểm ở mỗi mẫu số.

    points in 2 thập phân nên k/n*100 phải làm tròn 2dp về points.
    """
    out = {}
    for n in denominators:
        out[n] = [k for k in range(n + 1) if rounds_to(k, n, points, dp=2)]
    return out


def branch_weight_bounds(effective: Fraction):
    """Chặn trọng số lớn nhất nếu effective branch count là 1/sum(w^2).

    Định nghĩa này là giả định ngoài abstract (abstract không in công
    thức): sum(w^2) = 1/E và max(w) nằm trong [sum(w^2), sqrt(sum(w^2))]
    vì mọi w trong [0, 1] và sum(w) = 1.
    """
    ss = Fraction(1, 1) / effective
    return float(ss), math.sqrt(float(ss))


def sign_test_p(wins: int, total: int) -> float:
    """p một phía khi thắng `wins`/`total` so sánh seed độc lập."""
    return sum(math.comb(total, i) for i in range(wins, total + 1)) / 2 ** total
