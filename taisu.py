# -*- coding: utf-8 -*-
"""taisu — 太素·质之始 (Substance-Begin stage of the Taixuan cosmological sequence)

道统语义：太素者，质之始也。形已立而质始成，质者，构成之本。
工程语义：以精确分数（fractions.Fraction）承载「质」的最小确定性对象——
         成分配比归一、纯度度量、混合守恒（全程有理数零浮点误差）；
         规范化成分表出具 sha256 指纹：同质同指纹，配比一字之改指纹必变，篡改现形。

仅依赖标准库。
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction

__all__ = ["Taisu", "TamperError"]


class TamperError(Exception):
    """质指纹不符（篡改现形）时抛出。"""


class Taisu:
    """太素质：精确分数成分表及其指纹封印。"""

    def __init__(self, composition: dict[str, Fraction | int | str]):
        comps: dict[str, Fraction] = {}
        for name, amount in composition.items():
            if not name:
                raise ValueError("成分名不得为空")
            frac = Fraction(amount)
            if frac < 0:
                raise ValueError("成分量须非负")
            comps[name] = frac
        if not comps:
            raise ValueError("成分表不得为空")
        total = sum(comps.values())
        if total == 0:
            raise ValueError("成分总量为零，不构成质")
        self._parts: dict[str, Fraction] = comps
        self._total: Fraction = total

    # ---------- 质之量 ----------

    def parts(self) -> dict[str, Fraction]:
        """原始成分表（不归一）。"""
        return dict(self._parts)

    def normalized(self) -> dict[str, Fraction]:
        """归一配比：各成分占总量的精确分数，和恒为 1（守恒）。"""
        return {name: frac / self._total for name, frac in self._parts.items()}

    def purity(self) -> Fraction:
        """纯度：最大成分的归一占比。"""
        return max(self.normalized().values())

    def share(self, name: str) -> Fraction:
        """指定成分的归一占比；未知成分抛 KeyError 由调用方处理。"""
        return self._parts[name] / self._total

    # ---------- 质合 ----------

    def blend(self, other: "Taisu", ratio: Fraction | int | str = 1) -> "Taisu":
        """混合：按 ratio:self 质量比混合两质，总量精确守恒。"""
        r = Fraction(ratio)
        if r < 0:
            raise ValueError("混合比须非负")
        merged: dict[str, Fraction] = {}
        for name, frac in self._parts.items():
            merged[name] = merged.get(name, Fraction(0)) + frac
        for name, frac in other._parts.items():
            merged[name] = merged.get(name, Fraction(0)) + frac * r
        return Taisu(merged)

    # ---------- 封印与核验 ----------

    def fingerprint(self) -> str:
        """规范指纹：归一配比按成分名排序后 sha256——
        成分书写顺序、量纲缩放不影响指纹，配比实质变化指纹必变。"""
        norm = {name: str(frac) for name, frac in sorted(self.normalized().items())}
        canonical = json.dumps(norm, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def seal(self) -> tuple[dict[str, Fraction], str]:
        return self.normalized(), self.fingerprint()

    def verify(self, fingerprint: str) -> bool:
        """核验质指纹：一致为 True，被篡改则现形为 False。"""
        return self.fingerprint() == fingerprint

    def verify_substance(self, fingerprint: str) -> dict[str, Fraction]:
        """核验本质：指纹不符即抛 TamperError（篡改现形）。"""
        if not self.verify(fingerprint):
            raise TamperError("质指纹不符，篡改现形")
        return self.normalized()
