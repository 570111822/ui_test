import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logger = logging.getLogger(__name__)


class TestLogin:
    """登录功能测试类"""
    
    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_with_valid_credentials(self, login_page):
        """测试有效用户登录"""
        logger.info("执行有效用户登录测试")
        
        login_page.login('admin', '123456')
        logged_in_user = login_page.get_logged_in_user()
        
        assert logged_in_user == 'admin', \
            f"期望登录用户为 admin，实际为：{logged_in_user}"
        logger.info(f"登录成功，用户：{logged_in_user}")
    
    @pytest.mark.regression
    @pytest.mark.login
    def test_login_with_invalid_password(self, login_page):
        """测试错误密码登录"""
        logger.info("执行错误密码登录测试")
        
        login_page.login('admin', 'wrong_password')
        
        current_url = login_page.driver.current_url
        actual_user = login_page.get_logged_in_user()
        
        assert 'login' in current_url.lower() or actual_user is None, \
            f"登录失败时应该停留在登录页面。当前 URL: {current_url}, 用户：{actual_user}"
        logger.info("错误密码登录失败，符合预期")
    
    @pytest.mark.regression
    @pytest.mark.login
    def test_login_with_empty_username(self, login_page):
        """测试空用户名登录"""
        logger.info("执行空用户名登录测试")
        
        login_page.login('', '123456')
        
        current_url = login_page.driver.current_url
        logged_in_user = login_page.get_logged_in_user()
        
        assert 'login' in current_url.lower() or logged_in_user is None, \
            "空用户名登录应该失败"
        logger.info("空用户名登录失败，符合预期")
    
    @pytest.mark.regression
    @pytest.mark.login
    def test_login_with_empty_password(self, login_page):
        """测试空密码登录"""
        logger.info("执行空密码登录测试")
        
        login_page.login('admin', '')
        
        current_url = login_page.driver.current_url
        logged_in_user = login_page.get_logged_in_user()
        
        assert 'login' in current_url.lower() or logged_in_user is None, \
            "空密码登录应该失败"
        logger.info("空密码登录失败，符合预期")
    
    @pytest.mark.login
    def test_login_page_title(self, login_page):
        """测试登录页面 URL 是否正确"""
        logger.info("检查登录页面 URL")
        
        assert 'login' in login_page.driver.current_url.lower(), \
            f"当前页面 URL 不包含 login: {login_page.driver.current_url}"
        logger.info(f"当前页面 URL: {login_page.driver.current_url}")
    
    @pytest.mark.smoke
    def test_login_elements_exist(self, login_page):
        """测试登录页面元素是否存在"""
        logger.info("检查登录页面元素")
        
        wait = WebDriverWait(login_page.driver, 10)
        
        username_input = wait.until(
            EC.presence_of_element_located((By.ID, 'login-username'))
        )
        assert username_input.is_displayed(), "用户名输入框未显示"
        
        password_input = wait.until(
            EC.presence_of_element_located((By.ID, 'login-password'))
        )
        assert password_input.is_displayed(), "密码输入框未显示"
        
        login_button = wait.until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(@type, 'submit')]"))
        )
        assert login_button.is_displayed(), "登录按钮未显示"
        
        logger.info("所有登录元素都存在")
    
    @pytest.mark.regression
    @pytest.mark.login
    def test_login_with_empty_fields(self, login_page):
        """测试空用户名和密码登录"""
        logger.info("执行空字段登录测试")
        
        login_page.login('', '')
        
        current_url = login_page.driver.current_url
        logged_in_user = login_page.get_logged_in_user()
        
        assert 'login' in current_url.lower() or logged_in_user is None, \
            "使用空字段登录应该失败"
        logger.info("空字段登录失败，符合预期")
    
    @pytest.mark.regression
    @pytest.mark.login
    def test_login_with_excel_data(self, login_page, login_credentials_from_excel):
        """
        从 Excel 读取数据进行参数化测试
        测试数据来自 data/data1.xlsx 文件
        """
        logger.info(f"执行 Excel 数据登录测试：{login_credentials_from_excel['username']}")
        
        login_page.login(
            login_credentials_from_excel['username'],
            login_credentials_from_excel['password']
        )
        
        if login_credentials_from_excel['expected_user']:
            logged_in_user = login_page.get_logged_in_user()
            assert logged_in_user == login_credentials_from_excel['expected_user'], \
                f"期望登录用户为{login_credentials_from_excel['expected_user']}，实际为：{logged_in_user}"
            logger.info(f"登录成功，用户：{logged_in_user}")
        else:
            current_url = login_page.driver.current_url
            actual_user = login_page.get_logged_in_user()
            assert 'login' in current_url.lower() or actual_user is None, \
                f"登录失败时应该停留在登录页面。当前 URL: {current_url}, 用户：{actual_user}"
            logger.info("登录失败，符合预期")

