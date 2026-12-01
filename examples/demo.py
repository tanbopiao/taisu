# -*- coding: utf-8 -*-
"""taisu 示例：路径自举，直接运行即可演示配比→混合守恒→指纹→篡改现形。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from taisu import TamperError, Taisu  # noqa: E402


def main() -> int:
    t = Taisu({"gold": 6, "silver": 3, "copper": 1})
    norm, fp = t.seal()
    print(f"合金 6:3:1 归一配比：{ {k: str(v) for k, v in norm.items()} }，纯度 {t.purity()}")
    print(f"指纹 {fp[:16]}…")

    mixed = t.blend(Taisu({"tin": 5}), 2)
    print(f"掺锡 2:1 混合，总量 {sum(mixed.parts().values())}，含金 {mixed.share('gold')}")

    tampered = Taisu({"gold": 6, "silver": 2, "copper": 1})
    try:
        tampered.verify_substance(fp)
        print("未检出篡改（不应发生）")
    except TamperError as e:
        print(f"篡改现形：{e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
