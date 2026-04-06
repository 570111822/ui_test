# coding = utf-8                                            # 为了防止乱码问题，以及方便的在程序中添加中文注释，把编码统一成 UTF-8。
from selenium import webdriver                              # 只有导入 webdriver 包我们才能使用 webdriver API 进行自动化脚本的开发
from selenium.webdriver.common.by import By                 # 导入By
import time                                                 # 导入time，可以使用time.sleep()   固定睡眠/等待x秒
from selenium.webdriver.chrome.service import Service       # Service 类用于配置和管理 ChromeDriver 的启动参
from webdriver_manager.chrome import ChromeDriverManager    # ChromeDriverManager 会自动检测你安装的 Chrome 浏览器版本，并下载对应的驱动程序，避免手动下载的麻烦
service = Service(ChromeDriverManager().install())          # install() 方法会检查并下载合适的 ChromeDriver，然后创建 Service 对象来管理它
driver = webdriver.Chrome(service=service)                  # 使用配置好的 Service 对象初始化 Chrome 浏览器，之后就可以通过 driver 对象控制浏览器了

"""
Selenium Manager 是 Selenium 4.9.0 的一个新特性，
将selenium升级到最新版本：pip install --upgrade selenium
2、验证版本:pip show selenium
Selenium Manager 会自动下载与你的 Chrome 浏览器匹配的 ChromeDriver，
无需手动管理驱动版本。
"""
# driver.get("https://www.baidu.com")
# # 获得浏览器对象后，通过 get()方法，可以向浏览器发送网址
# driver.maximize_window()                     # 最大化窗口
# print("页面标题:", driver.title)             # 获取当前页面的标题
# print("当前页面的URL:", driver.current_url)  # 获取当前页面的URL
#
# driver.get("https://news.baidu.com")
# print("页面标题:", driver.title)
# print("当前页面的URL:", driver.current_url)
#
# time.sleep(1)                               # 休眠1秒
# driver.refresh()                            # 刷新当前页面
# time.sleep(1)
# driver.back()                               # 返回上一页
# time.sleep(1)
# driver.forward()                            # 前进一页
# time.sleep(1)
# driver.quit()                               # 退出浏览器


# 八种定位元素的方式：
# id    --定位方式更直观和可维护
# name  --定位方式更直观和可维护
# class name  --不太靠谱，一个页面中具有相同class name的元素极其容易出现
# tag name  --很不靠谱，一个页面中具有相同tag name的元素极其容易出现
# link text --匹配页面中的文字链接
# partial link text --匹配页面中的部分文字链接
# xpath         --可以匹配任意元素，但是不建议使用，因为xpath表达式非常长，可读性差
# css selector  --可以匹配任意元素，但是不建议使用，因为css表达式非常长，可读性差


# 百度搜索： 使用ID定位:
# driver = webdriver.Chrome()
# driver.get("https://www.baidu.com")
# time.sleep(1)
# driver.find_element(By.ID, "chat-textarea").send_keys("selenium")
# time.sleep(1)
# driver.find_element(By.ID, "chat-submit-button").click()
# time.sleep(3)
# print("页面标题:", driver.title)
# # assert "selenium" in driver.title
# if "selenium" in driver.title:          # 判断页面标题是否包含selenium
#     print("测试通过")
# else:
#     print("测试失败")
# driver.quit()



# 使用NAME和CLASS_NAME、TAG_NAME定位:
# tag name 定位应该是所有定位方式中最不靠谱的一种了，因为在一个页面中具有相同 tag name 的元素极其容易出现。
# driver = webdriver.Chrome()
# driver.get("file:///D:/PythonProject1/login.html")    # 进入登录页面
# driver.maximize_window()                            # 最大化窗口
# driver.find_element(By.TAG_NAME, "input").send_keys("admin") # 输入用户名
# time.sleep(1)
# driver.find_element(By.NAME, "pwd").send_keys("admin123")  # 输入密码
# time.sleep(1)
# driver.find_element(By.CLASS_NAME, "login-btn").click()          # 点击登录
# time.sleep(1)


# link text 与 partial link text 定位：要操作的元素是一个文字链接时
# driver = webdriver.Chrome()
# driver.get("https://www.baidu.com/")    # 进入百度搜索页面
# driver.maximize_window()                            # 最大化窗口
# time.sleep(3)
# # driver.find_element(By.LINK_TEXT, "新闻").click()     # 点击新闻
# driver.find_element(By.PARTIAL_LINK_TEXT, "新").click()     # 当一个文字连接很长时，取其中的一部分，只要取的部分可以唯一标识元素
# time.sleep(1)


# 元素的XPATH、CSS定位方式
# driver = webdriver.Chrome()
# driver.get("https://www.baidu.com/")    # 进入百度搜索页面
# driver.maximize_window()                            # 最大化窗口
# time.sleep(1)
# driver.find_element(By.XPATH, "//*[@id='chat-textarea']").send_keys("selenium") # 选中输入框，选择复制XPATH
# time.sleep(1)
# driver.find_element(By.CSS_SELECTOR, "#chat-submit-button").click()             # 选中搜索按钮，选择复制CSS
# time.sleep(1)



# 登录案例，登陆后判断页面标题是否符合预期：
# driver = webdriver.Chrome()
# # 创建一个 Chrome 浏览器对象
# driver.get("https://150.158.78.234/admin/login")    # 进入登录页面
# driver.maximize_window()                            # 最大化窗口
# # driver.find_element(By.TAG_NAME, "input").clear()   # 清空输入框
# driver.find_element(By.TAG_NAME, "input").send_keys("admin")    # 输入用户名
# time.sleep(2)
# # 输入密码
# driver.find_element(By.XPATH, "//*[@id='app']/div[1]/div[1]/div[2]/form/div[2]/div/div/input").send_keys("admin123")
# time.sleep(2)
# # 点击登录
# driver.find_element(By.TAG_NAME, "button").click()
# time.sleep(2)
# # assert "主页" in driver.title       # 断言
# if "主页" in driver.title:          # 判断页面标题是否包含主页
#     print("测试通过")
# else:
#     print("测试失败")



# 打印百度首页的文字：
# driver = webdriver.Chrome()
# driver.get("https://www.baidu.com/")                                        # 进入登录页面
# driver.maximize_window()                                                    # 最大化窗口
# time.sleep(1)                                                               # 休眠1秒
# text = driver.find_element(By.XPATH, '//*[@id="s-top-left"]/a[1]').text     # 获取百度首页的文字
# print(text)                                                                 # 输出
# driver.quit()                                                               # 退出浏览器



# 打印元素的text文本信息
# driver = webdriver.Chrome()
# # 创建一个 Chrome 浏览器对象
# driver.get("https://www.baidu.com/")                                        # 进入登录页面
# driver.maximize_window()                                                    # 最大化窗口
# time.sleep(1)                                                               # 休眠1秒
# text = driver.find_element(By.XPATH, '//*[@id="s-top-left"]/a[1]').text     # 获取百度首页的文字
# # print(text)
# if "新闻" in text:
#     print("测试通过")
# else:
#     print("测试失败")
# driver.quit()                                                               # 退出浏览器




# 三种等待时间：
# time.sleep(1)
# sleep()：设置固定休眠时间。python 的 time 包提供了休眠方法 sleep() ，导入 time 包后就可以使用 sleep()
# 进行脚本的执行过程进行休眠。

# driver.implicitly_wait(10)
# implicitly_wait()：是 webdirver 提供的一个超时等待。隐的等待一个元素被发现，或一个命令完成。
# 如果超出了设置时间的则抛出异常。

# wait = WebDriverWait(driver, 10)
# WebDriverWait()：同样也是 webdirver 提供的方法。在设置时间内，默认每隔一段时间检测一次当前
# 页面元素是否存在，如果超过设置时间检测不到则抛出异常。



# 定位一组元素： 百度设置的下拉框
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# import time
#
# service = Service(ChromeDriverManager().install())
# driver = webdriver.Chrome(service=service)
# driver.get('https://www.baidu.com/')
# time.sleep(1)
# driver.maximize_window()
#
# try:
#     # 点击设置按钮
#     setting_btn = WebDriverWait(driver, 10).until(
#         EC.element_to_be_clickable((By.ID, 's-usersetting-top'))
#     )
#     setting_btn.click()
#     time.sleep(1)
#
#     # 点击搜索设置
#     search_setting = WebDriverWait(driver, 10).until(
#         EC.element_to_be_clickable((By.CLASS_NAME, 'setpref'))
#     )
#     search_setting.click()
#     time.sleep(1)
#
#     # 点击高级搜索
#     advanced_search = WebDriverWait(driver, 10).until(
#         EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div[7]/div/div/ul/li[3]'))
#     )
#     advanced_search.click()
#     time.sleep(1)
#
#     # 点击时间筛选的下拉框
#     time_filter = WebDriverWait(driver, 10).until(
#         EC.element_to_be_clickable((By.XPATH, '//span[text()="时间不限"]'))
#     )
#     time_filter.click()
#     time.sleep(1)
#
#     # 选择"最近一月"
#     options = driver.find_elements(By.XPATH, '//*[@id="adv-setting-gpc"]/div/div[2]/div[2]/p')
#     for option in options:
#         print(option.text)
#         if option.text == "一周内":
#             option.click()
#             print("成功选择：一月内")
#             break
#     else:
#         print("未找到'一月内'选项")
#
# except Exception as e:
#     print(f"发生错误: {e}")
# finally:
#     time.sleep(3)
#     driver.quit()




# 滚动条问题
# driver = webdriver.Chrome()
# driver.get("https://www.baidu.com/")
# driver.maximize_window()
# driver.find_element(By.ID, 'kw').send_keys("selenium")
# driver.find_element(By.ID, 'su').click()
# time.sleep(2)
# # 将页面滚动条拖到底部
# js = "var q=document.documentElement.scrollTop=10000"
# driver.execute_script(js)
# time.sleep(2)
# # 将滚动条移动到页面的顶部
# js1 = "var q=document.documentElement.scrollTop=0"
# driver.execute_script(js1)
# time.sleep(2)
# driver.quit()




#  frame 内嵌问题：
# 在web应用中经常会出现frame嵌套的应用，假设页面上有A、B两个frame，
# 其中B在A内，那么定位B中的内容则需要先到A，然后再到B
# switch_to.frame() 方法可以把当前定位的主体切换了frame里
# 用 switch_to.frame 方法去获取frame中嵌入的页面，对那个页面里的元素进行定位
# QQ邮箱登录：
# from selenium.webdriver.common.by import By
# from selenium import webdriver
# import time
# driver = webdriver.Chrome()
# driver.get("https://mail.qq.com/")
# iframe = driver.find_element(By.ID, 'login_frame')      # 定位内嵌的页面元素，首先找到内嵌页面的地址
# driver.switch_to.frame(iframe)    # 然后使用switch_to.frame转到内嵌页面，才能对内嵌页面进行定位、点击等操作
# time.sleep(1)
# driver.find_element(By.ID, 'u').send_keys("570111822")
# time.sleep(1)
# driver.find_element(By.ID, 'p').send_keys("123456")

# 163邮箱登录：
# driver.get("https://mail.163.com/")
# driver.maximize_window()
# iframe = driver.find_element(By.TAG_NAME, 'iframe')
# driver.switch_to.frame(iframe)
# time.sleep(2)
# driver.find_element(By.NAME, 'email').send_keys("dongs0521@163.com")
# time.sleep(1)
# driver.find_element(By.NAME, 'password').send_keys("like;314")
# time.sleep(1)
# driver.find_element(By.ID, 'dologin').click()
# time.sleep(1)
# driver.find_element(By.LINK_TEXT, '登录').click()
# time.sleep(3)
# try:
#     # 登录成功后，切换回主文档（退出iframe）
#     driver.switch_to.default_content()
#     print("已切换回主文档")
#
#     # 等待用户名元素出现
#     username_element = WebDriverWait(driver, 10).until(
#         EC.presence_of_element_located((By.ID, 'spnUid'))
#     )
#     username = username_element.text
#     print(f"获取到的用户名: {username}")
#
#     if username == 'dongs0521@163.com':
#         print("登录成功")
#     else:
#         print("登录失败")
#
# except Exception as e:
#     print(f"发生错误: {e}")
#     import traceback
#
#     traceback.print_exc()
# finally:
#     time.sleep(5)
#     driver.quit()




# 验证码问题
# 1.去掉验证码
# 这是最简单的方法，对于开发人员来说，只是把验证码的相关代码注释掉即可
# 如果是在测试环境，这样做可省去了测试人员不少麻烦
# 如果自动化脚本是要在正式环境跑，这样就给系统带来了一定的风险

# 2.设置万能码
# 去掉验证码的主要是安全问题，为了应对在线系统的安全性威胁，可以在修改程序时不取消验证码
# 而是程序中留一个“后门”---设置一个“万能验证码”，只要用户输入这个“万能验证码”
# 程序就认为验证通过，否则按照原先的验证方式进行验证

# 3.验证码识别技术
# 例如可以通过Python-tesseract来识别图片验证码，Python-tesseract
# 是光学字符识别Tesseract OCR引擎的 Python 封装类。能够读取任何常规的图片文件(JPG GIF,PNG,TIFF等)
# 目前市面上的验证码形式繁多，目前任何一种验证码识别技术，识别率都不是 100%

# 4.通过向浏览器中添加cookie可以绕过登录的验证码
# 我们可以在用户登录之前，通过add_cookie()方法将用户名密码写入浏览器cookie,再次访问系统登录链接将自动登录






