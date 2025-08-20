#!/usr/bin/env python3
# -*- coding:utf-8 -*-
import yaml
from pathlib import Path

class ElementData:
    def __init__(self, page_name: str):
        yml = Path(__file__).resolve().parents[1] / "page_element" / f"{page_name}.yaml"
        if not yml.exists():
            raise FileNotFoundError(f"元素文件不存在: {yml}")
        with open(yml, "r", encoding="utf-8") as f:
            self.data = yaml.safe_load(f) or {}

    def get(self, key: str):
        if key not in self.data:
            raise KeyError(f"未找到元素: {key}")
        locator = self.data[key]
        if not isinstance(locator, (list, tuple)) or len(locator) != 2:
            raise ValueError(f"元素定义错误，应为 [by, value]，实际: {locator}")
        return locator[0], locator[1]
