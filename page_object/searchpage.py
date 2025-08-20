#!/usr/bin/env python3
# -*- coding:utf-8 -*-
import allure
from common.readelement import ElementData
from page.webpage import WebPage

class SearchPage(WebPage):
    def __init__(self, driver, url):
        super().__init__(driver, url)
        self.el = ElementData("search")

    @allure.step("输入搜索词：{text}")
    def input_search(self, text: str):
        by, value = self.el.get("search_input")
        self.find(by, value).clear()
        self.find(by, value).send_keys(text)

    @allure.step("点击搜索")
    def click_search(self):
        by, value = self.el.get("search_button")
        self.find(by, value).click()
