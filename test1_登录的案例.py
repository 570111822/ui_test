from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 方式1：自动下载和管理驱动（需要安装 webdriver-manager）
# pip install webdriver-manager
from webdriver_manager.chrome import ChromeDriverManager
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
# 【修改建议】
# 1. 使用显式等待，防止页面还没渲染出来就抓取导致报错
# 2. 尝试寻找更具体的路径。如果不确定 class，可以尝试模糊匹配文本

# 三种等待时间：
# time.sleep(1)
# sleep()：设置固定休眠时间。python 的 time 包提供了休眠方法 sleep() ，导入 time 包后就可以使用 sleep()
# 进行脚本的执行过程进行休眠。
# driver.implicitly_wait(10)
# implicitly_wait()：是 webdirver 提供的一个超时等待。隐的等待一个元素被发现，或一个命令完成。
# 如果超出了设置时间的则抛出异常。
# WebDriverWait()：同样也是 webdirver 提供的方法。在设置时间内，默认每隔一段时间检测一次当前
# 页面元素是否存在，如果超过设置时间检测不到则抛出异常


wait = WebDriverWait(driver, 10)

# 方案 A: 如果你知道那个 p 标签所在的父级 div 有什么特征（比如 class）
# 假设用户信息在一个 class 包含 'user' 的 div 里
# # 创建一个 Chrome 浏览器对象
driver.get("https://app-94ivc9xdvy81.appmiaoda.com/")    # 进入登录页面
driver.maximize_window()                            # 最大化窗口
# driver.find_element(By.TAG_NAME, "input").clear()   # 清空输入框
driver.find_element(By.XPATH, "//*[@id='root']/div/header/div/div[2]/button[1]").click()
time.sleep(1)
driver.find_element(By.ID, "username").send_keys("admin")    # 输入用户名
# 输入密码
driver.find_element(By.ID, "password").send_keys("123456")
time.sleep(1)
# 点击登录
driver.find_element(By.XPATH, "/html/body/div[1]/div/main/div/div/div[2]/div/div[2]/form/button").click()
time.sleep(1)
driver.find_element(By.XPATH, "/html/body/div[1]/div/header/div/div[2]/button[2]").click()
time.sleep(1)
try:
    element = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'user')]//p")))
    text2 = element.text
except:
    # 方案 B: 如果方案 A 失败，退而求其次，但比绝对路径稍微稳健一点
    # 查找页面上所有 p 标签中包含 "admin" 的元素
    element = wait.until(EC.presence_of_element_located((By.XPATH, "//p[text()='admin']")))
    text2 = element.text

print(text2)
if text2 == "admin":
    print("登录成功")
else:
    print("登录")
time.sleep(1)
driver.quit()










