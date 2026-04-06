from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import ddddocr
import requests

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get('https://eduos.roncoos.com/admin/#/login')
driver.maximize_window()
time.sleep(2)

try:
    # 1. 定位验证码图片元素（根据实际页面调整选择器）
    captcha_img = driver.find_element(By.XPATH, '/html/body/div[1]/div[1]/div[1]/div[2]/form/div[3]/div/img')
    
    # 2. 获取图片的 URL 地址
    captcha_url = captcha_img.get_attribute('src')
    print(f"验证码图片URL: {captcha_url}")
    
    # 3. 如果 src 是相对路径，拼接成完整URL
    if captcha_url.startswith('/'):
        captcha_url = 'https://eduos.roncoos.com' + captcha_url
    elif captcha_url.startswith('data:image'):
        # 如果是 base64 编码的图片，需要特殊处理
        import base64
        img_data = captcha_url.split(',')[1]
        img_bytes = base64.b64decode(img_data)
    else:
        # 4. 通过 HTTP 请求下载验证码图片
        response = requests.get(captcha_url)
        img_bytes = response.content
    
    # 5. 保存验证码图片到本地（方便查看）
    with open('captcha.png', 'wb') as f:
        f.write(img_bytes)
    print("验证码图片已保存为: captcha.png")
    
    # 6. 使用 ddddocr 自动识别验证码（针对数字类型优化）
    ocr = ddddocr.DdddOcr(show_ad=False)
    captcha_code = ocr.classification(img_bytes)
    
    # 7. 清理识别结果：只保留数字
    captcha_code = ''.join(filter(str.isdigit, captcha_code))
    print(f"自动识别的验证码: {captcha_code}")
    
    # # 8. 输入账号（根据实际情况修改）
    # driver.find_element(By.NAME, 'username').send_keys("admin")  # 根据实际字段名调整
    # time.sleep(1)
    #
    # # 9. 输入密码
    # driver.find_element(By.NAME, 'password').send_keys("123456")  # 根据实际密码修改
    # time.sleep(1)
    
    # 10. 输入验证码
    driver.find_element(By.XPATH, '/html/body/div[1]/div[1]/div[1]/div[2]/form/div[3]/div/div/div/input').send_keys(captcha_code)  # 根据实际字段名调整
    time.sleep(1)
    
    # 11. 点击登录按钮
    driver.find_element(By.XPATH, '/html/body/div[1]/div[1]/div[1]/div[2]/form/button').click()
    time.sleep(3)
    
    # 12. 检查登录是否成功
    current_url = driver.current_url
    print(f"当前URL: {current_url}")
    if 'login' not in current_url.lower():
        print("✓ 登录成功！")
    else:
        print("✗ 登录失败，可能需要重新识别验证码")
        
except Exception as e:
    print(f"发生错误: {e}")
    import traceback
    traceback.print_exc()
finally:
    time.sleep(5)
    driver.quit()
