from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get('https://www.baidu.com/')
time.sleep(1)
driver.maximize_window()

try:
    # 点击设置按钮
    setting_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, 's-usersetting-top'))
    )
    setting_btn.click()
    time.sleep(1)
    
    # 点击搜索设置
    search_setting = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CLASS_NAME, 'setpref'))
    )
    search_setting.click()
    time.sleep(1)
    
    # 点击高级搜索
    advanced_search = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div[7]/div/div/ul/li[3]'))
    )
    advanced_search.click()
    time.sleep(1)
    
    # 点击时间筛选的下拉框
    time_filter = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//span[text()="时间不限"]'))
    )
    time_filter.click()
    time.sleep(1)
    
    # 选择"一月内"
    options = driver.find_elements(By.XPATH, '/html/body/div[1]/div[7]/div/div/div/div[3]/div/form/ul/li[2]/span[2]/div/div[2]/div[2]/p')
    for option in options:
        if option.text == "一月内":
            option.click()
            print("成功选择：一月内")
            break
    else:
        print("未找到'一月内'选项")

except Exception as e:
    print(f"发生错误: {e}")

finally:
    time.sleep(3)
    driver.quit()


