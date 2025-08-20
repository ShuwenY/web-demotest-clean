# web-demotest (clean runnable edition)

基于 **pytest + selenium + POM** 的简单 UI 自动化示例（百度搜索）。
此版本移除了对 `chromedriver_py` 的依赖，改为使用 **Selenium Manager** 自动管理驱动（Selenium 4.6+）。

## 运行步骤

1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

2. 可选：修改测试地址 `config/config.ini`（默认 https://www.baidu.com）。

3. 运行：
   ```bash
   python run_case.py
   ```
   - 若本机已安装 allure 命令，脚本会自动生成并打开报告；
   - 未安装时仍会运行用例并生成 `report.html`（pytest-html）。

> 提示：Linux 服务器或无桌面环境可设置无头模式：`HEADLESS=1 python run_case.py`
