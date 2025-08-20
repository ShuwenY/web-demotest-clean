#!/usr/bin/env python3
# -*- coding:utf-8 -*-
import os
import time
from pathlib import Path
from configparser import ConfigParser

ROOT_DIR = Path(__file__).resolve().parents[1]

class Settings:
    def __init__(self) -> None:
        self.root = ROOT_DIR
        self.result_dir = self.root / "allure-results"
        self.report_dir = self.root / "allure-report"
        self.screenshot_dir = self.root / "screenshots"
        self.screenshot_dir.mkdir(parents=True, exist_ok=True)
        self._config = ConfigParser()
        self._config.read(self.root / "config" / "config.ini", encoding="utf-8")

    @property
    def url(self) -> str:
        return self._config.get("HOST", "HOST", fallback="https://www.baidu.com")

    @property
    def screen_path(self):
        now = time.strftime("%Y%m%d%H%M%S")
        fname = f"screen_{now}.png"
        fpath = self.screenshot_dir / fname
        return now, str(fpath)

settings = Settings()
