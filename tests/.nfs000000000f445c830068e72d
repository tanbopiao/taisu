# taisu 回归用例（Regression）

## R1 精确配比回归
合金 6:3:1 归一为 3/5、3/10、1/10（Fraction 精确值），和恒为 1；纯度 3/5。
任何改动后重跑，防止有理数运算被换成浮点（一旦出现小数即回退）。

## R2 混合守恒与指纹回归
2:1 混合后总量精确守恒（25）；量纲缩放（6:3:1 ↔ 60:30:10）与成分书写顺序均不改指纹；
改配比指纹必变，verify 现形为 False，verify_substance 抛 TamperError（篡改现形）。

## R3 输入守卫回归
空成分表、零总量、负成分量、空成分名、负混合比均须抛 ValueError。
防止构造守卫被弱化。

回归方式：`python -m unittest discover -v` 全绿 + `python taisu_cli.py self` 六断言全过。
