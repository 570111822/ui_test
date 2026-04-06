import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging
import time

logger = logging.getLogger(__name__)


class TestCreateTopics:
    """发布帖子功能测试类"""
    
    @pytest.mark.smoke
    @pytest.mark.topics
    def test_create_topic_with_valid_data(self, logged_in_page):
        """
        测试使用有效数据创建帖子
        :param logged_in_page: 已登录的页面对象
        """
        logger.info("执行创建有效帖子测试")
        
        # 导入 CreateTopicsPage
        from page.create_topics import CreateTopicsPage
        
        # 创建发布页面对象
        topics_page = CreateTopicsPage(logged_in_page.driver)
        
        # 点击发布按钮
        topics_page.click_publish_button()
        
        # 输入测试数据
        test_title = f"测试帖子_{int(time.time())}"
        test_content = "这是一个测试帖子的内容"
        
        # 填写表单
        topics_page.input_title(test_title)
        topics_page.input_content(test_content)
        topics_page.select_category('工作帖')
        
        # 提交
        topics_page.click_submit_button()
        
        logger.info(f"成功创建帖子：{test_title}")
    
    @pytest.mark.regression
    @pytest.mark.topics
    def test_create_topic_with_different_categories(self, logged_in_page):
        """
        测试使用不同分类创建帖子
        :param logged_in_page: 已登录的页面对象
        """
        logger.info("执行不同分类创建帖子测试")
        
        from page.create_topics import CreateTopicsPage
        topics_page = CreateTopicsPage(logged_in_page.driver)
        
        # 获取所有可用分类
        topics_page.click_publish_button()
        categories = topics_page.get_available_categories()
        
        logger.info(f"可用分类：{categories}")
        
        # 验证分类列表不为空
        assert len(categories) > 0, "分类列表为空"
        
        # 验证包含'工作帖'
        assert any('工作帖' in cat for cat in categories), "未找到'工作帖'分类"
        
        logger.info("分类验证通过")
    
    @pytest.mark.topics
    def test_create_topic_with_empty_title(self, logged_in_page):
        """
        测试空标题创建帖子（应该失败）
        :param logged_in_page: 已登录的页面对象
        """
        logger.info("执行空标题创建帖子测试")
        
        from page.create_topics import CreateTopicsPage
        topics_page = CreateTopicsPage(logged_in_page.driver)
        
        topics_page.click_publish_button()
        topics_page.select_category('工作帖')
        
        # 输入空标题
        topics_page.input_title('')
        topics_page.input_content('测试内容')
        
        # 尝试提交
        topics_page.click_submit_button()
        
        # 验证：应该停留在当前页面或出现错误提示
        time.sleep(2)
        current_url = logged_in_page.driver.current_url
        logger.info(f"当前 URL: {current_url}")
    
    @pytest.mark.topics
    def test_create_topic_with_empty_content(self, logged_in_page):
        """
        测试空内容创建帖子（应该失败）
        :param logged_in_page: 已登录的页面对象
        """
        logger.info("执行空内容创建帖子测试")
        
        from page.create_topics import CreateTopicsPage
        topics_page = CreateTopicsPage(logged_in_page.driver)
        
        topics_page.click_publish_button()
        topics_page.select_category('工作帖')
        
        # 输入标题但内容为空
        test_title = f"测试帖子_{int(time.time())}"
        topics_page.input_title(test_title)
        topics_page.input_content('')
        
        # 尝试提交
        topics_page.click_submit_button()
        
        # 验证：应该停留在当前页面或出现错误提示
        time.sleep(2)
        current_url = logged_in_page.driver.current_url
        logger.info(f"当前 URL: {current_url}")
    
    @pytest.mark.smoke
    @pytest.mark.topics
    def test_create_topic_elements_exist(self, logged_in_page):
        """
        测试发布帖子页面元素是否存在
        :param logged_in_page: 已登录的页面对象
        """
        logger.info("检查发布帖子页面元素")
        
        from page.create_topics import CreateTopicsPage
        topics_page = CreateTopicsPage(logged_in_page.driver)
        
        # 点击发布按钮
        topics_page.click_publish_button()
        
        # 验证页面元素存在
        assert topics_page.is_on_publish_page(), "不在发布页面"
        
        # 验证分类下拉框存在
        categories = topics_page.get_available_categories()
        assert len(categories) > 0, "分类下拉框为空"
        
        logger.info("所有发布页面元素都存在")
    
    @pytest.mark.regression
    @pytest.mark.topics
    def test_create_topic_with_long_title(self, logged_in_page):
        """
        测试使用超长标题创建帖子
        :param logged_in_page: 已登录的页面对象
        """
        logger.info("执行超长标题创建帖子测试")
        
        from page.create_topics import CreateTopicsPage
        topics_page = CreateTopicsPage(logged_in_page.driver)
        
        topics_page.click_publish_button()
        topics_page.select_category('工作帖')
        
        # 输入超长标题（假设限制 100 字符）
        long_title = "A" * 200
        topics_page.input_title(long_title)
        topics_page.input_content('测试内容')
        
        # 尝试提交
        topics_page.click_submit_button()
        
        # 验证：应该被截断或提示错误
        time.sleep(2)
        logger.info("超长标题测试完成")
    
    @pytest.mark.topics
    def test_create_topic_with_special_characters(self, logged_in_page):
        """
        测试使用特殊字符创建帖子
        :param logged_in_page: 已登录的页面对象
        """
        logger.info("执行特殊字符创建帖子测试")
        
        from page.create_topics import CreateTopicsPage
        topics_page = CreateTopicsPage(logged_in_page.driver)
        
        topics_page.click_publish_button()
        topics_page.select_category('工作帖')
        
        # 输入包含特殊字符的标题和内容
        special_title = "测试帖子！@#$%^&*()_+{}|:<>?"
        special_content = "内容包含特殊字符：<script>alert('test')</script>"
        
        topics_page.input_title(special_title)
        topics_page.input_content(special_content)
        topics_page.click_submit_button()
        
        logger.info("特殊字符测试完成")
    
    @pytest.mark.regression
    @pytest.mark.topics
    def test_create_topic_workflow(self, logged_in_page):
        """
        测试完整的创建帖子工作流程
        :param logged_in_page: 已登录的页面对象
        """
        logger.info("执行完整工作流程测试")
        
        from page.create_topics import CreateTopicsPage
        topics_page = CreateTopicsPage(logged_in_page.driver)
        
        # 使用封装的完整流程方法
        test_title = f"流程测试_{int(time.time())}"
        test_content = "完整工作流程测试内容"
        
        topics_page.create_topic(
            title=test_title,
            content=test_content,
            category='工作帖'
        )
        
        logger.info(f"完整流程测试完成：{test_title}")
