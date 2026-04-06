#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试数据配置文件
"""

# 登录页面 URL
LOGIN_URL = 'https://app-96v6jqe5u1hd.appmiaoda.com/login'

# 超时时间（秒）
TIMEOUT = 10

# 测试用户数据
TEST_USERS = {
    'valid_user': {
        'username': 'admin',
        'password': '123456',
        'expected_result': 'admin',
        'description': '有效用户登录'
    },
    'invalid_password': {
        'username': 'admin',
        'password': 'wrong_password',
        'expected_result': None,
        'description': '错误密码登录'
    },
    'empty_username': {
        'username': '',
        'password': '123456',
        'expected_result': None,
        'description': '空用户名登录'
    },
    'empty_password': {
        'username': 'admin',
        'password': '',
        'expected_result': None,
        'description': '空密码登录'
    }
}
