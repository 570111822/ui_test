#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
pytest 配置文件
包含全局 fixture 和配置
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from page.login import LoginPage
import logging
import sys
import os

# 添加项目根目录到路径
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(os.path.join(project_root, 'log', 'test.log'), encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)


@pytest.fixture(scope='function')
def browser():
    """
    为每个测试函数创建独立的浏览器实例
    :return: WebDriver 实例
    """
    driver = None
    try:
        # 配置 Chrome 选项
        chrome_options = Options()
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument('--ignore-certificate-errors')
        chrome_options.add_argument('--start-maximized')
        
        # 可选：无头模式（在 CI/CD 环境中使用）
        # chrome_options.add_argument('--headless=new')
        
        # 初始化 ChromeDriver
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.implicitly_wait(10)
        driver.set_page_load_timeout(30)
        
        logger.info("浏览器启动成功")
        yield driver
        
    except Exception as e:
        logger.error(f"浏览器启动失败：{e}", exc_info=True)
        raise
    finally:
        if driver:
            try:
                driver.quit()
                logger.info("浏览器已关闭")
            except Exception as e:
                logger.error(f"关闭浏览器时出错：{e}")


@pytest.fixture(scope='function')
def login_page(browser):
    """
    为每个测试函数创建登录页面对象（未登录状态）
    :param browser: WebDriver 实例
    :return: LoginPage 实例
    """
    from data.data import LOGIN_URL
    
    try:
        page = LoginPage(browser)
        page.open(LOGIN_URL)
        logger.info(f"已打开登录页面：{LOGIN_URL}")
        yield page
    except Exception as e:
        logger.error(f"打开登录页面失败：{e}", exc_info=True)
        raise


@pytest.fixture(scope='function')
def logged_in_page(browser):
    """
    为每个测试函数创建已登录的页面对象
    自动执行登录操作，返回已登录状态的 LoginPage
    :param browser: WebDriver 实例
    :return: LoginPage 实例（已登录）
    """
    from data.data import LOGIN_URL
    
    try:
        # 打开登录页面
        page = LoginPage(browser)
        page.open(LOGIN_URL)
        logger.info(f"已打开登录页面：{LOGIN_URL}")
        
        # 执行登录操作
        page.login('admin', '123456')
        logger.info("已执行登录操作：admin/123456")
        
        # 等待登录成功
        import time
        time.sleep(2)
        
        # 验证登录状态
        logged_in_user = page.get_logged_in_user()
        if logged_in_user:
            logger.info(f"登录成功，当前用户：{logged_in_user}")
        else:
            logger.warning("未能验证登录状态")
        
        yield page
        
    except Exception as e:
        logger.error(f"登录失败：{e}", exc_info=True)
        raise


# 从 Excel 读取登录测试数据
try:
    from common.excel_utils import read_excel_login_data
    excel_login_data = read_excel_login_data('data/data1.xlsx')
    logger.info(f"从 Excel 读取到 {len(excel_login_data)} 条登录测试数据")
except Exception as e:
    logger.error(f"读取 Excel 数据失败：{e}")
    excel_login_data = []


# 动态生成 Excel 数据的参数化 fixture
if excel_login_data:
    @pytest.fixture(
        params=[
            pytest.param(
                (item['username'], item['password'], item['expected_user']),
                id=f"row{item['_row']}_{item['testcase']}" if item['testcase'] else f"row{item['_row']}"
            )
            for item in excel_login_data
        ],
        scope='function'
    )
    def login_credentials_from_excel(request):
        """
        从 Excel 文件读取的参数化登录凭据
        :param request: pytest request 对象
        :return: 包含 username, password, expected_user 的字典
        """
        return {
            'username': request.param[0],
            'password': request.param[1],
            'expected_user': request.param[2]
        }
else:
    # 如果 Excel 数据为空，使用默认数据
    @pytest.fixture(params=[
        pytest.param(('admin', '123456', 'admin'), id='valid_user'),
        pytest.param(('admin', 'wrong_password', None), id='invalid_password'),
        pytest.param(('', '123456', None), id='empty_username'),
        pytest.param(('admin', '', None), id='empty_password'),
    ])
    def login_credentials_from_excel(request):
        """
        参数化登录凭据（备用）
        :param request: pytest request 对象
        :return: 包含 username, password, expected_user 的字典
        """
        return {
            'username': request.param[0],
            'password': request.param[1],
            'expected_user': request.param[2]
        }
