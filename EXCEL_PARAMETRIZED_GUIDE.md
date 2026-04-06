# Excel 参数化测试使用指南

## ✅ 功能说明

已成功实现从 Excel 文件读取账号数据进行 pytest 参数化测试！

## 📊 测试结果

成功收集到 **13 个测试用例**：
- 7 个固定测试用例
- 6 个从 Excel 读取数据的参数化测试用例

```
========================= 13 tests collected in 0.05s =========================
```

## 📁 Excel 文件格式要求

Excel 文件应包含以下列：

| 列名 | 说明 | 必填 |
|------|------|------|
| 登录测试用例 | 测试用例名称 | 可选 |
| 账号 | 登录账号 | 必填 |
| 密码 | 登录密码 | 必填 |

### 示例数据（data/data1.xlsx）：

```
登录测试用例 | 账号 | 密码
测试用例 1    | admin | 123456
测试用例 2    | user1 | password1
测试用例 3    | user2 | password2
...
```

## 🔧 实现原理

### 1. Excel 数据读取工具类

文件：`common/excel_utils.py`

```python
from common.excel_utils import ExcelDataLoader

# 读取 Excel 数据
loader = ExcelDataLoader('data/data1.xlsx')
data = loader.get_login_data()
```

### 2. conftest.py 配置

自动从 Excel 读取数据并生成参数化 fixture：

```python
# 从 Excel 读取登录测试数据
excel_login_data = read_excel_login_data('data/data1.xlsx')

# 动态生成参数化 fixture
@pytest.fixture(params=[...])
def login_credentials_from_excel(request):
    return {
        'username': request.param[0],
        'password': request.param[1],
        'expected_user': request.param[2]
    }
```

### 3. 测试用例

使用 `login_credentials_from_excel` fixture：

```python
def test_login_with_excel_data(self, login_page, login_credentials_from_excel):
    """从 Excel 读取数据进行参数化测试"""
    login_page.login(
        login_credentials_from_excel['username'],
        login_credentials_from_excel['password']
    )
    # ... 断言逻辑
```

## 📝 使用方法

### 方式 1：直接修改 Excel 文件

1. 打开 `data/data1.xlsx` 文件
2. 按照格式添加测试数据
3. 运行测试：

```bash
.venv\Scripts\activate
python run_tests.py
```

### 方式 2：指定其他 Excel 文件

修改 `conftest.py` 中的文件路径：

```python
excel_login_data = read_excel_login_data('data/your_file.xlsx')
```

### 方式 3：在代码中使用 Excel 数据

```python
from common.excel_utils import read_excel_login_data

# 获取数据
data = read_excel_login_data('data/data1.xlsx')

# 遍历数据
for item in data:
    print(f"账号：{item['username']}, 密码：{item['password']}")
```

## 🎯 测试用例标识

每个从 Excel 读取的测试用例会生成唯一的标识 ID：

```
test_login_with_excel_data[row2_测试用例 1]
test_login_with_excel_data[row3_测试用例 2]
...
```

格式：`row{行号}_{测试用例名称}`

## ⚠️ 注意事项

1. **Excel 文件路径**：相对于项目根目录
2. **列名支持**：
   - 账号/用户名/username
   - 密码/password
   - 登录测试用例/测试用例/testcase
3. **空值处理**：账号或密码为空时，期望登录失败
4. **文件编码**：建议使用 UTF-8 编码保存 Excel 文件

## 🔍 运行特定 Excel 数据测试

```bash
# 运行所有 Excel 数据测试
.venv\Scripts\python.exe -m pytest -k "excel_data" -v

# 运行特定行的测试
.venv\Scripts\python.exe -m pytest -k "row2" -v

# 运行特定测试用例
.venv\Scripts\python.exe -m pytest -k "测试用例 1" -v
```

## 📦 依赖包

已添加到 `requirements.txt`：

```txt
openpyxl>=3.1.2
```

安装依赖：

```bash
.venv\Scripts\pip.exe install -r requirements.txt
```

## 🚀 优势

1. **数据驱动**：测试数据与测试代码分离
2. **易于维护**：只需修改 Excel 文件即可更新测试数据
3. **可扩展**：支持任意数量的测试数据
4. **清晰标识**：每个测试用例都有唯一的行号和名称标识
5. **自动参数化**：无需手动编写 `@pytest.mark.parametrize`

## 📋 完整测试列表

```
✅ test_login_with_valid_credentials（有效用户登录）
✅ test_login_with_invalid_password（错误密码登录）
✅ test_login_with_empty_username（空用户名登录）
✅ test_login_with_empty_password（空密码登录）
✅ test_login_page_title（登录页面 URL 检查）
✅ test_login_elements_exist（登录元素检查）
✅ test_login_with_empty_fields（空字段登录）
✅ test_login_with_excel_data[row2_1]（Excel 数据测试 1）
✅ test_login_with_excel_data[row3_2]（Excel 数据测试 2）
✅ test_login_with_excel_data[row4_3]（Excel 数据测试 3）
✅ test_login_with_excel_data[row5_4]（Excel 数据测试 4）
✅ test_login_with_excel_data[row6_5]（Excel 数据测试 5）
✅ test_login_with_excel_data[row7_6]（Excel 数据测试 6）
```

## 🎉 开始使用

```bash
# 激活虚拟环境
.venv\Scripts\activate

# 运行所有测试（包括 Excel 数据）
python run_tests.py

# 或直接使用 pytest
.venv\Scripts\python.exe -m pytest -v
```

现在你可以轻松地在 Excel 文件中添加、修改或删除测试数据，pytest 会自动读取并执行相应的测试！🎊
