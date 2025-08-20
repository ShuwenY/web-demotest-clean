#!/usr/bin/env python3
# -*- coding:utf-8 -*-
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DEFAULT_TIMEOUT = 10

class WebPage:
    def __init__(self, driver: WebDriver, url: str = None):
        self.driver = driver
        self.base_url = url

    def open(self, url: str = None):
        self.driver.get(url or self.base_url)

    def find(self, by: str, value: str):
        # Map yaml-friendly keys to selenium By
        mapping = {
            "id": By.ID,
            "name": By.NAME,
            "xpath": By.XPATH,
            "css": By.CSS_SELECTOR,
            "link_text": By.LINK_TEXT,
            "partial_link_text": By.PARTIAL_LINK_TEXT,
            "tag": By.TAG_NAME,
            "class": By.CLASS_NAME,
        }
        by_upper = mapping.get(by.lower(), None)
        if by_upper is None:
            raise ValueError(f"不支持的定位方式: {by}")
        return self.driver.find_element(by_upper, value)

    def wait_visible(self, by: str, value: str, timeout: int = DEFAULT_TIMEOUT):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((getattr(By, by.upper()), value)))
        except Exception as e:
            raise TimeoutException(f"等待元素可见超时: {by}={value}") from e
