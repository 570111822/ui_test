#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Excel 数据读取工具类
用于从 Excel 文件读取测试数据并进行参数化
"""

import openpyxl
import os
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class ExcelDataLoader:
    """Excel 数据加载器"""
    
    def __init__(self, file_path: str):
        """
        初始化 Excel 数据加载器
        :param file_path: Excel 文件路径
        """
        self.file_path = file_path
        self.workbook = None
        self.worksheet = None
        
    def load(self, sheet_name: str = None) -> List[Dict[str, Any]]:
        """
        加载 Excel 文件数据
        :param sheet_name: 工作表名称，默认为第一个工作表
        :return: 包含所有行数据的列表
        """
        try:
            # 获取项目根目录
            project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            
            # 如果是相对路径，转换为绝对路径
            if not os.path.isabs(self.file_path):
                self.file_path = os.path.join(project_root, self.file_path)
            
            logger.info(f"加载 Excel 文件：{self.file_path}")
            self.workbook = openpyxl.load_workbook(self.file_path)
            
            # 选择工作表
            if sheet_name:
                self.worksheet = self.workbook[sheet_name]
            else:
                self.worksheet = self.workbook.active
            
            # 获取列名（第一行）
            headers = [cell.value for cell in self.worksheet[1]]
            logger.info(f"列名：{headers}")
            
            # 读取数据行（从第二行开始）
            data = []
            for row_idx, row in enumerate(self.worksheet.iter_rows(min_row=2, values_only=True), start=2):
                # 跳过空行
                if all(cell is None for cell in row):
                    continue
                    
                # 创建字典
                row_data = {}
                for col_idx, value in enumerate(row):
                    if col_idx < len(headers):
                        row_data[headers[col_idx]] = value
                
                # 添加行号信息用于测试标识
                if row_data:
                    row_data['_row'] = row_idx
                    data.append(row_data)
            
            logger.info(f"读取到 {len(data)} 行数据")
            return data
            
        except FileNotFoundError:
            logger.error(f"文件不存在：{self.file_path}")
            raise
        except Exception as e:
            logger.error(f"读取 Excel 文件失败：{e}", exc_info=True)
            raise
    
    def get_login_data(self) -> List[Dict[str, Any]]:
        """
        获取登录测试数据
        假设 Excel 包含列：登录测试用例、账号、密码
        :return: 登录测试数据列表
        """
        data = self.load()
        login_data = []
        
        for row in data:
            # 兼容不同的列名
            username = row.get('账号') or row.get('用户名') or row.get('username')
            password = row.get('密码') or row.get('password')
            testcase_name = row.get('登录测试用例') or row.get('测试用例') or row.get('testcase')
            
            # 确定期望结果
            expected_user = None
            if username and password:
                # 如果账号密码都存在，期望登录成功
                expected_user = username
            else:
                # 否则期望登录失败
                expected_user = None
            
            login_data.append({
                'testcase': testcase_name,
                'username': str(username) if username else '',
                'password': str(password) if password else '',
                'expected_user': expected_user,
                '_row': row.get('_row')
            })
        
        logger.info(f"获取到 {len(login_data)} 条登录测试数据")
        return login_data
    
    def close(self):
        """关闭工作簿"""
        if self.workbook:
            self.workbook.close()
            logger.info("Excel 工作簿已关闭")


def get_login_credentials_from_excel(excel_file: str = 'data/data1.xlsx') -> List[tuple]:
    """
    从 Excel 文件获取登录凭据（用于 pytest 参数化）
    :param excel_file: Excel 文件路径
    :return: 包含 (username, password, expected_user) 元组的列表
    """
    loader = ExcelDataLoader(excel_file)
    try:
        data = loader.get_login_data()
        credentials = []
        
        for item in data:
            # 创建测试 ID
            testcase_id = f"row{item['_row']}_{item['testcase']}" if item['testcase'] else f"row{item['_row']}"
            # 清理 ID 中的非法字符
            testcase_id = testcase_id.replace(' ', '_').replace('-', '_')
            
            credentials.append(
                pytest.param(
                    (item['username'], item['password'], item['expected_user']),
                    id=testcase_id
                )
            )
        
        return credentials
    finally:
        loader.close()


# 为了方便在 conftest 中使用，这里提供一个简单的获取数据函数
def read_excel_login_data(excel_file: str = 'data/data1.xlsx') -> List[Dict[str, Any]]:
    """
    读取 Excel 中的登录数据
    :param excel_file: Excel 文件路径
    :return: 登录数据列表
    """
    loader = ExcelDataLoader(excel_file)
    try:
        return loader.get_login_data()
    finally:
        loader.close()
