from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://www.baidu.com/")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.ID, 'chat-textarea').send_keys("selenium")
time.sleep(2)
driver.find_element(By.ID, 'chat-submit-button').click()
time.sleep(2)

# 将页面滚动条拖到底部
# 使用JavaScript代码控制页面滚动：document.documentElement.scrollTop设置垂直滚动条位置
# scrollTop=10000 表示向下滚动到距离顶部10000像素的位置（接近页面底部）
js = "var q=document.documentElement.scrollTop=10000"
driver.execute_script(js)  # 执行JavaScript代码，实现页面滚动
time.sleep(2)

# 将滚动条移动到页面的顶部
# scrollTop=0 表示滚动到页面最顶部（距离顶部0像素）
js1 = "var q=document.documentElement.scrollTop=0"
driver.execute_script(js1)  # 执行JavaScript代码，滚动回顶部
time.sleep(2)

driver.quit()