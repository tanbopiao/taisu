# taisu
> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
[Taixuan Sequence] Taisu - Substance-Begin stage of the Taixuan cosmological sequence | Ω0 sub infinity sub Omega

## 定名语义
太素，质之始也：形已立而质始成，质者构成之本。
Taisu - Substance-Begin：以精确分数成分表承载「质」的最小确定性对象，质可配、可合、可封印。

## 定名语义与工程映射

| 道统语义 | 工程语义 |
|---|---|
| 质之始 | 精确分数成分表，`Taisu(composition)` |
| 质可配 | 归一配比与占比，`normalized` / `share` |
| 质有纯 | 纯度度量（最大成分占比），`purity` |
| 质合守恒 | 按比混合，总量精确守恒，`blend` |
| 质指纹 | 归一配比 sha256 封印（量纲/顺序不变），`seal` / `fingerprint` / `verify` |
| 篡改现形 | 指纹不符即 `TamperError`，`verify_substance` |

## 快速开始

```bash
python -m unittest discover -v   # 12 测全绿
python taisu_cli.py self         # 六断言自检
python taisu_cli.py demo         # 演示
python examples/demo.py          # 路径自举示例
```

```python
from taisu import Taisu
t = Taisu({"gold": 6, "silver": 3, "copper": 1})
norm, fp = t.seal()              # 归一配比 + 指纹封印
mixed = t.blend(Taisu({"tin": 5}), 2)  # 混合守恒
assert t.verify(fp)              # 核验通过；篡改即现形
```

## 六件套清单

| 件 | 文件 |
|---|---|
| 核心 | `taisu.py` |
| 测试 | `test_taisu.py`（12 例） |
| CLI | `taisu_cli.py`（self 六断言 + demo） |
| 示例 | `examples/demo.py` |
| 回归 | `tests/regression.md`（R1–R3） |
| 说明 | `README.md`（本文件） |

## Usage

无需安装，仅依赖 Python 标准库；克隆后按「快速开始」验证即可。

## 保存价值与利用方案

价值：太素仓以最小完备方式固化「精确配比—混合守恒—指纹封印」闭环，
fractions 全程有理数零浮点误差，是体系内「确定性成分对象＋防篡改核验」的基准件。
利用：①配比守恒与指纹逻辑可复用于账目分摊、配额切分等需精确等分的场景；
②与 taichu（振荡谱）、taishi（格点形）同谱系，构成确定性封印家族的质料分支；
③归一配比的精确性可作为其他分数运算仓回归测试的对照基准。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is taisu?**
taisu (taisu) — 太素，质之始也：形已立而质始成，质者构成之本。 Taisu - Substance-Begin：以精确分数成分表承载「质」的最小确定性对象，质可配、可合、可封印。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python -m unittest discover -v   # 12 测全绿
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
