from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get('https://app-96v6jqe5u1hd.appmiaoda.com/login')
time.sleep(1)
driver.maximize_window()
driver.find_element(By.ID, 'login-username').send_keys('admin')
driver.find_element(By.ID, 'login-password').send_keys('123456')
time.sleep(1)
driver.find_element(By.XPATH, '/html/body/div[1]/div/main/div/div/div[2]/div/div[2]/form/button').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="root"]/div/main/div/main/div/div[1]/button').click()    # 点击发布帖子
time.sleep(1)

# 使用 Select 类操作下拉框
category_select = Select(driver.find_element(By.XPATH, '/html/body/div[1]/div/main/div/main/div/div/div[2]/form/div[1]/select'))

try:
    # 遍历所有选项
    for option in category_select.options:
        # print(option.text)
        if '工作帖' in option.text:
            option.click()
            print('成功选择：工作帖')
            break
    else:
        print("未找到'工作帖'选项")
except Exception as e:
    print(e)

driver.find_element(By.ID, 'title').send_keys('测试标题')
time.sleep(1)
driver.find_element(By.ID, 'content').send_keys('测试内容')
time.sleep(1)
driver.find_element(By.XPATH, '/html/body/div[1]/div/main/div/main/div/div/div[2]/form/div[6]/button[2]').click()    # 点击发布帖子

time.sleep(3)
driver.quit()
