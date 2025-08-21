#!/usr/bin/env python3
# -*- coding:utf-8 -*-
import base64
import os
import pytest
import allure
import tempfile
import shutil
from py.xml import html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from config.conf import settings
from common.readconfig import ini
from utils.times import timestamp
from utils.send_mail import send_report

driver = None

@pytest.fixture(scope='session', autouse=True)
def drivers(request):
    global driver
    if driver is None:
        chrome_options = Options()

        # 强制使用临时目录作为用户数据目录
        user_data_dir = tempfile.mkdtemp(prefix="chrome_")
        chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

        # 无头模式 + 禁用 GPU + 沙箱
        # chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--window-size=1920,1080")

        # 无痕模式
        # chrome_options.add_argument("--incognito")

        try:
            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=chrome_options
            )
            driver.maximize_window()
        except Exception as e:
            shutil.rmtree(user_data_dir, ignore_errors=True)
            raise e

        def teardown():
            driver.quit()
            shutil.rmtree(user_data_dir, ignore_errors=True)

        request.addfinalizer(teardown)
    return driver

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """ 当测试失败的时候，自动截图，展示到html报告中 """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    report.description = str(item.function.__doc__)
    extra = getattr(report, 'extra', [])
    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            screen_img = _capture_screenshot()
            if screen_img and pytest_html:
                html_img = '<div><img src="data:image/png;base64,%s" alt="screenshot" style="width:1024px;height:768px;" ' \
                          'onclick="window.open(this.src)" align="right"/></div>' % screen_img
                extra.append(pytest_html.extras.html(html_img))
        report.extra = extra

def pytest_html_results_table_header(cells):
    cells.insert(1, html.th('用例名称'))
    cells.insert(2, html.th('Test_nodeid'))
    cells.pop(2)

def pytest_html_results_table_row(report, cells):
    cells.insert(1, html.td(report.description))
    cells.insert(2, html.td(report.nodeid))
    cells.pop(2)

def pytest_html_results_table_html(report, data):
    if report.passed:
        del data[:]
        data.append(html.div('通过的用例未捕获日志输出.', class_='empty log'))

def pytest_html_report_title(report):
    report.title = "pytest示例项目测试报告"

def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([html.p("所属部门: XX公司测试部")])
    prefix.extend([html.p("测试执行人: 随风挥手")])

def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """收集测试结果"""
    result = {
        "total": terminalreporter._numcollected,
        'passed': len(terminalreporter.stats.get('passed', [])),
        'failed': len(terminalreporter.stats.get('failed', [])),
        'error': len(terminalreporter.stats.get('error', [])),
        'skipped': len(terminalreporter.stats.get('skipped', [])),
        'total times': timestamp() - terminalreporter._sessionstarttime
    }
    print(result)
    if result['failed'] or result['error']:
        send_report()

def _capture_screenshot():
    """截图保存为base64"""
    try:
        now_time, screen_file = settings.screen_path
        if driver is not None:
            driver.save_screenshot(screen_file)
            allure.attach.file(screen_file, "失败截图{}".format(now_time), allure.attachment_type.PNG)
            with open(screen_file, 'rb') as f:
                imagebase64 = base64.b64encode(f.read())
                return imagebase64.decode()
    except Exception as e:
        print(f"截图失败: {e}")
    return None
