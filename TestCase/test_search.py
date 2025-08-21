#!/usr/bin/env python3
# -*- coding:utf-8 -*-
"""百度搜索示例"""
import pytest
import allure
from selenium.webdriver.common.by import By

@allure.feature("百度搜索")
@pytest.mark.parametrize("keyword", ["Selenium", "pytest", "POM"])
def test_baidu_search(drivers, keyword):
    """搜索并校验页面中包含关键字"""
    from page_object.searchpage import SearchPage
    from common.readconfig import ini

    page = SearchPage(drivers, ini.url)
    page.open()
    page.input_search(keyword)
    page.click_search()

    # 等待结果加载
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    WebDriverWait(drivers, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.result"))
    )

    # 断言页面中包含关键词
    assert keyword.lower() in drivers.page_source.lower()


