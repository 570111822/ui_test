from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging

logger = logging.getLogger(__name__)


class LoginPage:
    """登录页面对象类"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # 元素定位器
        self.username_input = (By.ID, 'login-username')
        self.password_input = (By.ID, 'login-password')
        self.login_button = (By.XPATH, "//button[contains(@type, 'submit')]")
        self.user_info = (By.XPATH, "//div[contains(@class, 'user')]//p")
        self.user_info_fallback = (By.XPATH, "//p[text()='admin']")
    
    def open(self, url):
        """打开登录页面"""
        self.driver.get(url)
        self.driver.maximize_window()
        logger.info(f"已打开页面：{url}")
    
    def input_username(self, username):
        """输入用户名"""
        try:
            element = self.wait.until(
                EC.presence_of_element_located(self.username_input)
            )
            element.clear()
            element.send_keys(username)
            logger.info(f"已输入用户名：{username}")
        except TimeoutException:
            logger.error("用户名输入框未找到")
            raise
    
    def input_password(self, password):
        """输入密码"""
        try:
            element = self.wait.until(
                EC.presence_of_element_located(self.password_input)
            )
            element.clear()
            element.send_keys(password)
            logger.info("已输入密码")
        except TimeoutException:
            logger.error("密码输入框未找到")
            raise
    
    def click_login_button(self):
        """点击登录按钮"""
        try:
            element = self.wait.until(
                EC.element_to_be_clickable(self.login_button)
            )
            element.click()
            logger.info("已点击登录按钮")
        except TimeoutException:
            logger.error("登录按钮未找到或不可点击")
            raise
    
    def login(self, username, password):
        """执行登录操作"""
        logger.info(f"执行登录操作，用户名：{username}")
        self.input_username(username)
        self.input_password(password)
        self.click_login_button()
    
    def get_logged_in_user(self):
        """获取已登录用户信息"""
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(self.user_info)
            )
            user = element.text
            logger.info(f"获取到登录用户：{user}")
            return user
        except TimeoutException:
            try:
                element = self.wait.until(
                    EC.presence_of_element_located(self.user_info_fallback)
                )
                user = element.text
                logger.info(f"通过备用方式获取到登录用户：{user}")
                return user
            except TimeoutException:
                logger.warning("未找到登录用户信息")
                return None
    
    def is_login_success(self, expected_user):
        """检查登录是否成功"""
        actual_user = self.get_logged_in_user()
        is_success = actual_user == expected_user
        logger.info(f"登录检查结果：期望={expected_user}, 实际={actual_user}, 成功={is_success}")
        return is_success
    
    def get_current_url(self):
        """获取当前页面 URL"""
        return self.driver.current_url
    
    def is_on_login_page(self):
        """检查是否在登录页面"""
        return 'login' in self.get_current_url().lower()
