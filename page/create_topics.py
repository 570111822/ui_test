from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging

logger = logging.getLogger(__name__)


class CreateTopicsPage:
    """发布帖子页面对象类"""
    
    def __init__(self, driver):
        """
        初始化发布帖子页面
        :param driver: WebDriver 实例
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # 元素定位器
        self.publish_button = (By.XPATH, '//*[@id="root"]/div/main/div/main/div/div[1]/button')
        self.category_select = (By.XPATH, '/html/body/div[1]/div/main/div/main/div/div/div[2]/form/div[1]/select')
        self.title_input = (By.ID, 'title')
        self.content_input = (By.ID, 'content')
        self.submit_button = (By.XPATH, '/html/body/div[1]/div/main/div/main/div/div/div[2]/form/div[6]/button[2]')
    
    def click_publish_button(self):
        """点击发布帖子按钮"""
        try:
            element = self.wait.until(
                EC.element_to_be_clickable(self.publish_button)
            )
            element.click()
            logger.info("已点击发布帖子按钮")
        except TimeoutException:
            logger.error("发布帖子按钮未找到或不可点击")
            raise
    
    def select_category(self, category_text: str):
        """
        选择帖子分类
        :param category_text: 分类文本（如'工作帖'）
        """
        try:
            select_element = self.wait.until(
                EC.presence_of_element_located(self.category_select)
            )
            select = Select(select_element)
            
            # 遍历选项查找匹配的分类
            for option in select.options:
                if category_text in option.text:
                    option.click()
                    logger.info(f"已选择分类：{category_text}")
                    return
            
            logger.warning(f"未找到包含'{category_text}'的分类选项")
            raise NoSuchElementException(f"未找到分类：{category_text}")
            
        except TimeoutException:
            logger.error("分类下拉框未找到")
            raise
    
    def input_title(self, title: str):
        """
        输入标题
        :param title: 帖子标题
        """
        try:
            element = self.wait.until(
                EC.presence_of_element_located(self.title_input)
            )
            element.clear()
            element.send_keys(title)
            logger.info(f"已输入标题：{title}")
        except TimeoutException:
            logger.error("标题输入框未找到")
            raise
    
    def input_content(self, content: str):
        """
        输入内容
        :param content: 帖子内容
        """
        try:
            element = self.wait.until(
                EC.presence_of_element_located(self.content_input)
            )
            element.clear()
            element.send_keys(content)
            logger.info(f"已输入内容")
        except TimeoutException:
            logger.error("内容输入框未找到")
            raise
    
    def click_submit_button(self):
        """点击提交按钮"""
        try:
            element = self.wait.until(
                EC.element_to_be_clickable(self.submit_button)
            )
            element.click()
            logger.info("已点击提交按钮")
        except TimeoutException:
            logger.error("提交按钮未找到或不可点击")
            raise
    
    def create_topic(self, title: str, content: str, category: str = '工作帖'):
        """
        完整创建帖子流程
        :param title: 帖子标题
        :param content: 帖子内容
        :param category: 分类，默认'工作帖'
        """
        logger.info(f"开始创建帖子：标题={title}, 分类={category}")
        self.click_publish_button()
        self.select_category(category)
        self.input_title(title)
        self.input_content(content)
        self.click_submit_button()
    
    def is_on_publish_page(self) -> bool:
        """
        检查是否在发布页面
        :return: Boolean
        """
        try:
            self.wait.until(
                EC.presence_of_element_located(self.publish_button)
            )
            return True
        except TimeoutException:
            return False
    
    def get_available_categories(self) -> list:
        """
        获取所有可用的分类选项
        :return: 分类文本列表
        """
        try:
            select_element = self.wait.until(
                EC.presence_of_element_located(self.category_select)
            )
            select = Select(select_element)
            categories = [option.text for option in select.options]
            logger.info(f"获取到 {len(categories)} 个分类选项")
            return categories
        except TimeoutException:
            logger.error("分类下拉框未找到")
            return []
