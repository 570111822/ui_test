# Pytest 自动化测试框架

## 项目结构

```
PythonProject4/
├── common/              # 公共模块
├── data/                # 测试数据
│   └── data.py         # 测试数据定义
├── page/                # 页面对象模型 (POM)
│   └── login.py        # 登录页面对象
├── testcase/            # 测试用例
│   └── test_login.py   # 登录测试用例
├── report/              # 测试报告
├── conftest.py          # pytest 配置和 fixtures
├── pytest.ini           # pytest 配置文件
├── run_tests.py         # 测试运行脚本
└── requirements.txt     # 项目依赖
```

## 环境要求

- Python 3.9+
- Chrome 浏览器
- 虚拟环境：`.venv`

## 安装依赖

```bash
# 激活虚拟环境
.venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

## 运行测试

### 方式 1：使用运行脚本（推荐）

```bash
# 运行所有测试
python run_tests.py

# 运行冒烟测试
python run_tests.py --smoke

# 运行回归测试
python run_tests.py --regression

# 运行登录相关测试
python run_tests.py --login

# 生成 HTML 报告
python run_tests.py --html

# 并行执行测试
python run_tests.py --parallel

# 组合使用
python run_tests.py --smoke --html
```

### 方式 2：直接使用 pytest

```bash
# 运行所有测试
.venv\Scripts\python.exe -m pytest

# 运行特定测试文件
.venv\Scripts\python.exe -m pytest testcase/test_login.py -v

# 运行特定测试类
.venv\Scripts\python.exe -m pytest testcase/test_login.py::TestLogin -v

# 运行特定测试方法
.venv\Scripts\python.exe -m pytest testcase/test_login.py::TestLogin::test_login_with_valid_credentials -v

# 使用标记过滤测试
.venv\Scripts\python.exe -m pytest -m smoke
.venv\Scripts\python.exe -m pytest -m regression
.venv\Scripts\python.exe -m pytest -m login

# 生成 HTML 报告
.venv\Scripts\python.exe -m pytest --html=report/report.html --self-contained-html
```

## 测试标记说明

- `@pytest.mark.smoke`: 冒烟测试，验证核心功能
- `@pytest.mark.regression`: 回归测试，验证功能完整性
- `@pytest.mark.login`: 登录相关测试

## 主要优化点

### 1. conftest.py 优化
- ✅ 使用 `scope='function'` 为每个测试创建独立浏览器实例
- ✅ 添加日志记录功能
- ✅ 改进异常处理
- ✅ 修复数据导入路径（`data.data` -> `data.test_data`）
- ✅ 增加浏览器启动参数优化

### 2. test_login.py 优化
- ✅ 每个测试方法职责单一
- ✅ 添加详细的文档字符串
- ✅ 添加日志记录
- ✅ 改进断言错误信息
- ✅ 移除重复的参数化测试
- ✅ 使用 conftest 中的参数化 fixture

### 3. page/login.py 优化
- ✅ 添加完整的文档字符串
- ✅ 改进异常处理（使用 TimeoutException）
- ✅ 添加日志记录
- ✅ 增加辅助方法：`get_current_url()`, `is_on_login_page()`
- ✅ 改进代码可读性和可维护性

### 4. 数据管理
- ✅ 统一数据文件路径：`data/data.py`
- ✅ 集中管理测试数据和配置

## 常见问题

### 1. 浏览器无法启动
- 检查 Chrome 浏览器是否已安装
- 确保 webdriver-manager 已安装：`pip install webdriver-manager`
- 检查网络连接（需要下载 ChromeDriver）

### 2. 元素定位失败
- 检查页面是否正确加载
- 增加等待时间或调整显式等待条件
- 验证元素定位器是否正确

### 3. 测试执行缓慢
- 使用并行执行：`python run_tests.py --parallel`
- 考虑使用无头模式（在 conftest.py 中取消注释 `--headless=new`）
- 减少不必要的等待时间

## 最佳实践

1. **测试独立性**: 每个测试用例应该独立运行，不依赖其他测试的状态
2. **页面对象模式**: 使用 POM 模式封装页面操作，提高可维护性
3. **显式等待**: 使用 WebDriverWait 代替 time.sleep()
4. **有意义的断言**: 断言应该清晰表达预期结果
5. **日志记录**: 添加适当的日志便于调试
6. **测试标记**: 合理使用标记组织测试用例

## 持续改进

- 添加截图功能（测试失败时自动截图）
- 添加 allure 报告
- 集成 CI/CD 流程
- 增加测试覆盖率
