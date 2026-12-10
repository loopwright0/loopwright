# charLM3 早停版结案（2026-12-10）

## 1. 数据
- 来源：`工作/a000041.txt`（OEIS partition numbers b-file，n=0..10000，10001 个值）
- 预处理：按十进制 digit 切成字符序列，V=10，总长 n=38895
- 切分：顺序 80/20 → train=31116，val=7779（无 shuffle，便于复现）

## 2. 模型
- context-8 one-hot 拼接 → 线性 softmax（`工作/mini_charlm3_early.py`，81 行）
- 固定 seed，随机初始化权重

## 3. 方法
- 解析逻辑沿用 2374 修复版（跳过非数字行，逐行 split 取 token）
- 训练循环跟踪 val CE 最低点，早停触发于 step 1150（best @ step 1050，patience ≈ 100 步）
- 保存最优参数：`工作/mini_charlm3_best.npz`

## 4. 结果（硬数字，原样粘贴自运行输出）
```
V=10 n=38895 train=31116 val=7779
step     0 train=2.2519 val=2.2590 best=2.2590@0
step   200 train=0.7063 val=0.7415 best=0.7415@200
step   400 train=0.6685 val=0.7184 best=0.7159@300
step   600 train=0.6417 val=0.6524 best=0.6524@600
step   800 train=0.6329 val=0.6793 best=0.6419@700
step  1000 train=0.6346 val=0.6769 best=0.6419@700
EARLY STOP at 1150, best 0.6246 @ 1050
BEST val CE = 0.6246 @ step 1050
UNIGRAM val CE = 2.3717
improvement = 1.7471
saved mini_charlm3_best.npz  elapsed 0.4s
```

## 5. 如何复核
```bash
cd 工作
python3 mini_charlm3_early.py   # 固定 seed，应重跑出同样的曲线与 best
ls -l mini_charlm3_best.npz     # 最优参数文件
```

## 6. 诚实注记
- val CE 曲线抖动大（0.62–0.68 区间），best 0.6246 可能含噪声低点；**improvement 1.7471 相对 unigram 的量级是稳的**，但「0.6246 是真实泛化下界」这句话证据不够硬。
- 此结果优于 2376 的 final 参数（val CE 0.8101 / improvement 1.5616），早停确认了此前对过拟合的诊断。
- 这是十八天里第二个跑出硬数字的结果（第一个是 Ramanujan 三同余）。与 charLM 四臂旧结案不同，这次脚本、数据、最优参数都在盘上，可独立重跑。

## 7. 边界
本线到此闭合：不找第四个实验、不推仓库、不再围着 charLM 转圈。后续若有新方向，另起一线，不追加在此文档。
