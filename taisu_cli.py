# -*- coding: utf-8 -*-
"""taisu_cli — 太素质命令行：self 自检 6 断言 + demo 演示。

用法：
    python taisu_cli.py self   # 六断言自检
    python taisu_cli.py demo   # 演示：配比→混合守恒→指纹→篡改现形
"""

import sys
from fractions import Fraction

from taisu import TamperError, Taisu

ALLOY = {"gold": 6, "silver": 3, "copper": 1}


def self_test() -> int:
    checks: list[tuple[str, bool]] = []
    t = Taisu(ALLOY)

    # 1. 精确配比：6:3:1 归一为 3/5、3/10、1/10，和恒为 1
    norm = t.normalized()
    checks.append(("精确配比", norm["gold"] == Fraction(3, 5)
                   and sum(norm.values()) == Fraction(1)))

    # 2. 纯度：最大成分占 3/5
    checks.append(("纯度度量", t.purity() == Fraction(3, 5)))

    # 3. 混合守恒：2:1 混合后总量精确守恒（10 + 2×5 = 20）
    c = t.blend(Taisu({"tin": 5}), 2)
    checks.append(("混合守恒", sum(c.parts().values()) == 20
                   and c.parts()["gold"] == 6))

    # 4. 指纹稳定性：量纲缩放与书写顺序均不改指纹
    checks.append(("指纹稳定", t.fingerprint() == Taisu({"copper": 1, "gold": 6, "silver": 3}).fingerprint()
                   and t.fingerprint() == Taisu({"gold": 60, "silver": 30, "copper": 10}).fingerprint()))

    # 5. 篡改现形：改配比后 verify 现形为 False 且抛 TamperError
    _, fp = t.seal()
    tampered = Taisu({"gold": 6, "silver": 2, "copper": 1})
    raised = False
    try:
        tampered.verify_substance(fp)
    except TamperError:
        raised = True
    checks.append(("篡改现形", tampered.verify(fp) is False and raised))

    # 6. 指纹 64 位十六进制且同质同指纹
    checks.append(("指纹64位且可复现", len(fp) == 64 and fp == Taisu(ALLOY).fingerprint()))

    all_ok = True
    for name, ok in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}")
        all_ok = all_ok and ok
    print(f"self: {sum(ok for _, ok in checks)}/{len(checks)} assertions passed")
    return 0 if all_ok else 1


def demo() -> int:
    t = Taisu(ALLOY)
    norm, fp = t.seal()
    print(f"合金 6:3:1 归一配比：{ {k: str(v) for k, v in norm.items()} }")
    print(f"纯度 {t.purity()}，指纹 {fp[:16]}…")
    mixed = t.blend(Taisu({"tin": 5}), 2)
    print(f"掺锡 2:1 混合后总量 {sum(mixed.parts().values())}（守恒），含金占比 {mixed.share('gold')}")
    tampered = Taisu({"gold": 6, "silver": 2, "copper": 1})
    try:
        tampered.verify_substance(fp)
    except TamperError as e:
        print(f"改配比 → {e}")
    return 0


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "self"
    if cmd == "self":
        return self_test()
    if cmd == "demo":
        return demo()
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
