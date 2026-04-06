from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get('https://eduos.roncoos.com/admin/#/login')    # 通过 get()方法，可以向浏览器发送网址
driver.maximize_window()
time.sleep(2)
# 定义完整的 Cookie 信息
cookie = {
    'name': 'EDU_OS_ADMIN_TOKEN',
    'value': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJST05DT08iLCJleHAiOjE3NzgwNTMyOTUsInVzZXJJZCI6IjMifQ.3Am10Sz0s8OMPnpYnJZt-5EDuamoAwLus4LRISnimeQ',
    'domain': '.eduos.roncoos.com'  # 注意：前面加点号表示主域名及其所有子域名
}
driver.add_cookie(cookie)         # 加入cookie
driver.refresh()                # 浏览器刷新，使 Cookie 生效
time.sleep(1)
driver.get('https://eduos.roncoos.com/admin/#/dashboard')
time.sleep(1)
driver.find_element(By.XPATH, '/html/body/div[1]/section/div/div[1]/div/section/aside/div/div[1]/ul[2]/div/a/li').click()
time.sleep(3)
driver.quit()


