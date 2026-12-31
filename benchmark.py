"""In 6 bảng census cho abstract arXiv:2612.48111."""
from fractions import Fraction

from coveragecredit_lab import (
    BRANCH_HOTPOT, BRANCH_LAYOUT, PAIRS, PANELS, PRODUCTS, SCORABLE,
    STOP_CONSTRUCTED, STOP_W01,
    branch_weight_bounds, paired_gain_p_range, point_drop_counts,
    preference_pairs, wilson,
)

print("Bảng 1 — Học dừng trên 279 sản phẩm (Wilson 95%)")
for k, name in [(0, "GRPO / advantage amplification"),
                (STOP_CONSTRUCTED, "constructed groups")] + \
               [(k, f"span weight w=0,1 (đầu {k})") for k in STOP_W01]:
    lo, hi = wilson(k, PRODUCTS)
    print(f"  {name:34s} {k:3d}/279 = {k/PRODUCTS*100:5.2f}%  [{lo:.2f}; {hi:.2f}]%")

print("\nBảng 2 — 47 -> 53..55 ghép cặp: p McNemar theo bảng chéo không in")
for k2 in STOP_W01:
    lo, hi, dmin, dmax = paired_gain_p_range(STOP_CONSTRUCTED, k2, PRODUCTS)
    print(f"  47->{k2}: bất đồng {dmin}..{dmax}, p từ {lo:.4f} tới {hi:.4f}")

pairs = preference_pairs()
ns = sorted(n for _, n in pairs)
print("\nBảng 3 — 66,5% mean non-tie preference trên 540 cặp")
print(f"  {len(pairs)} cặp (k,n) khả thi, mẫu số non-tie {ns[0]}..{ns[-1]}, "
      f"tie bị loại 0..{PAIRS - ns[0]}")
print(f"  gộp thẳng 540 cặp: chỉ 359/540 làm tròn về 66,5%")

print("\nBảng 4 — Giảm low-panel: mẫu số sản phẩm hay panel?")
for pts in (Fraction(386, 100), Fraction(146, 100)):
    counts = point_drop_counts(pts, (SCORABLE, PANELS * SCORABLE))
    print(f"  {float(pts):.2f} điểm: trên {SCORABLE} sản phẩm {counts[SCORABLE]}, "
          f"trên {PANELS * SCORABLE} panel {counts[PANELS * SCORABLE]}")
print(f"  43/279 = {43/PRODUCTS*100:.2f}% sản phẩm bị loại khỏi tập chấm chung")

print("\nBảng 5 — Effective branch count -> trọng số lớn nhất (giả định 1/sum w^2)")
for e in BRANCH_LAYOUT + BRANCH_HOTPOT:
    lo, hi = branch_weight_bounds(e)
    print(f"  E={float(e):.3f}: max(w) trong [{lo:.4f}; {hi:.4f}]")

print("\nBảng 6 — Đánh đổi span weight")
print("  w=0,5: low-panel -3,86 điểm nhưng mất dừng (0 con số dừng in)")
print("  w=0,1: low-panel -1,46 điểm trung bình 3 seed, giữ dừng 53-55/279")
print(f"  tỉ số gain panel {3.86/1.46:.2f}x; dấu 3/3 seed p một phía = 0,125")
