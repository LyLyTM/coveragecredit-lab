# coveragecredit-lab

Census số học cho abstract arXiv:2612.48111 — *Coverage Is Not Credit:
Auditing Tool-Use Decisions and Text Planning in Agentic Reinforcement
Learning* (Peng Shi và cộng sự, nộp 30/12/2026). Không chạy hệ gốc;
chỉ kiểm chứng các con số abstract đã in bằng phân số chính xác
(`Fraction`), Wilson CI và McNemar exact. Thư viện chuẩn thuần.

## Bài toán gốc (theo abstract)

Agent RL bố cục sản phẩm 9 panel: sau lần retrieve đầu, quyết định
retrieve nữa hay dừng, rồi viết mô tả từng panel. GRPO và advantage
amplification không học được dừng (0/279 sản phẩm validation);
constructed groups (ép nhãn hành động hợp lệ vào mỗi group, đổi
baseline advantage, giữ cố định số trajectory dự kiến) học được trên
47/279. Late effective branch count theo base weight chỉ 1,02–1,15
trên 4 layout run, và giảm 1,816 → 1,373 ở cả 4 seed trên bản
HotpotQA text-only. Span weight w=0,5 giảm low-panel rate 3,86 điểm
trên 236 sản phẩm chấm chung được nhưng làm mất dừng; w=0,1 giảm ở
cả 3 so sánh ghép seed (trung bình 1,46 điểm) và giữ dừng 53–55/279.
Reviewer mù ưu tiên lưới trọng số thấp ở mọi seed: 66,5% mean non-tie
preference trên 540 cặp product-seed.

## Phát hiện census

- **0/279 không phải "không bao giờ"**: Wilson 95% cho cận trên 1,36%.
  47/279 = 16,85% [12,91; 21,68]%; 53–55/279 = 19,00–19,71%.
  Baseline dừng tự nhiên (không huấn luyện) không in nên 0/279 chưa
  tách được "huấn luyện làm mất" khỏi "vốn đã 0".
- **Gain dừng 47 → 53–55 (+6..8 sản phẩm, +12,8..17,0% tương đối)
  có ý nghĩa hay không phụ thuộc hoàn toàn bảng chéo không in**:
  p McNemar exact thuận lợi nhất 0,031/0,016/0,008 (mọi bất đồng
  cùng chiều) nhưng xấu nhất 0,62/0,55/0,49. Abstract in hai biên,
  không in bảng chéo ghép cặp trên cùng 279.
- **66,5% giấu mẫu số non-tie**: mẫu số nguyên nhỏ nhất là 103/155;
  với n ≤ 540 có 148 cặp (k, n) khả thi, mẫu số non-tie từ 155 tới
  540 — tức tối đa 385/540 cặp hòa có thể đã bị loại mà số tie không
  hề được nhắc. Nếu gộp thẳng 540 cặp thì chỉ 359/540 làm tròn về
  66,5%, nhưng chữ "mean" gợi ý trung bình theo seed, cách gộp không
  in. Số seed của reviewer cũng không in (540 = 3×180 hoặc 4×135);
  dấu thắng mọi seed cho p dấu một phía 0,125 (3 seed) hay 0,0625
  (4 seed).
- **3,86 và 1,46 điểm không thể tính theo sản phẩm**: không tử nguyên
  nào trên 236 sản phẩm làm tròn về hai mức giảm đó, nhưng đúng
  82/2.124 và 31/2.124 panel (9 × 236) thì khớp — low-panel rate
  gần như chắc chắn tính theo panel, abstract không nói. Đồng thời
  43/279 = 15,41% sản phẩm bị loại khỏi tập "chấm chung được" không
  kèm tiêu chí loại.
- **Branch count ép trọng số tập trung** (dưới định nghĩa giả định
  E = 1/Σw², abstract không in công thức): E=1,02 buộc một nhánh
  giữ 98,04–99,01% trọng số; E=1,15 buộc 86,96–93,25%. HotpotQA
  1,816 → 1,373 là giảm 24,39% tương đối.
- **Đánh đổi w chưa định lượng phía dừng**: w=0,5 gain panel gấp
  2,64× w=0,1 nhưng "eliminates stopping" không kèm con số dừng;
  w=0,1 giữ dừng 53–55, còn cao hơn cả 47 của constructed groups —
  hai phép so có cùng mốc hay không abstract không nói. Forced
  continuations (return khác, panel quality không khác) và judge thứ
  hai (worst-panel cao hơn) đều 0 con số.

## Chạy

```bash
python3 -m unittest -v   # 16 test
python3 benchmark.py     # 6 bảng census
```

## English summary

Arithmetic census of the arXiv:2612.48111 abstract (agentic RL
tool-use auditing) using exact fractions, Wilson intervals and exact
McNemar tests. Findings: 0/279 stopping still allows up to 1.36%
(Wilson); the 47 → 53–55 stopping gain is significant or not
depending entirely on the unreported paired cross-tab (exact p from
0.008–0.031 best case to 0.49–0.62 worst case); the 66.5% mean
non-tie preference hides its denominator (smallest 103/155, up to
385 of 540 pairs could be excluded ties); the 3.86/1.46-point
low-panel drops are impossible per product (236) but exact per panel
(82/2124, 31/2124); 15.41% of products were excluded from the jointly
scorable set without stated criteria.
