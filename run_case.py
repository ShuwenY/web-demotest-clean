#!/usr/bin/env python3
# -*- coding:utf-8 -*-
import sys
import subprocess
import shutil
from config.conf import settings

WIN = sys.platform.startswith('win')

def main():
    """主函数"""
    # 1) 运行 pytest 生成 allure 结果 + pytest-html
    pytest_cmd = "pytest --alluredir {} --clean-alluredir".format(settings.result_dir)
    subprocess.run("call " + pytest_cmd if WIN else pytest_cmd, shell=True, check=False)

    # 2) 如果安装了 allure 命令，则生成、打开 allure 报告
    if shutil.which("allure"):
        gen_cmd = "allure generate {} -c -o {}".format(settings.result_dir, settings.report_dir)
        open_cmd = "allure open {}".format(settings.report_dir)
        subprocess.run("call " + gen_cmd if WIN else gen_cmd, shell=True, check=False)
        subprocess.run("call " + open_cmd if WIN else open_cmd, shell=True, check=False)
    else:
        print("[info] 未检测到 allure 命令，已生成 pytest-html 报告：report.html")

if __name__ == "__main__":
    main()
