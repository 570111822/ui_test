from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://mail.163.com/")
driver.maximize_window()
iframe = driver.find_element(By.TAG_NAME, 'iframe')
driver.switch_to.frame(iframe)

time.sleep(2)
driver.find_element(By.NAME, 'email').send_keys("dongs0521@163.com")
time.sleep(1)
driver.find_element(By.NAME, 'password').send_keys("like;314")
time.sleep(1)
driver.find_element(By.ID, 'dologin').click()
time.sleep(1)
driver.find_element(By.LINK_TEXT, '登录').click()
time.sleep(3)

try:
    # 登录成功后，切换回主文档（退出iframe）
    driver.switch_to.default_content()
    print("已切换回主文档")
    
    # 等待用户名元素出现
    username_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, 'spnUid'))
    )
    username = username_element.text
    print(f"获取到的用户名: {username}")
    
    if username == 'dongs0521@163.com':
        print("登录成功")
    else:
        print("登录失败")
        
except Exception as e:
    print(f"发生错误: {e}")
    import traceback
    traceback.print_exc()
finally:
    time.sleep(5)
    driver.quit()
