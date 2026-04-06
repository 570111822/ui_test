#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
pytest 测试运行脚本
使用方法：
    python run_tests.py                    # 运行所有测试
    python run_tests.py --smoke           # 运行冒烟测试
    python run_tests.py --regression      # 运行回归测试
    python run_tests.py --login           # 运行登录相关测试
    python run_tests.py --html            # 生成 HTML 报告
"""

import pytest
import sys
import os

# 添加项目根目录到 Python 路径
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)


def run_tests():
    """运行测试的主函数"""
    
    # 基础参数
    args = [
        'testcase',                      # 测试目录
        '-v',                            # 详细输出
        '-s',                            # 打印 print 输出
        '--tb=short',                    # 简短的 traceback
        '--maxfail=3',                   # 失败 3 次后停止
        '--durations=10',                # 显示耗时
        '--html=D:\\PythonProject4\\report\\report.html', # HTML 报告
    ]
    
    # 根据命令行参数添加标记
    if '--smoke' in sys.argv:
        args.extend(['-m', 'smoke'])
        print("运行模式：冒烟测试")
    
    elif '--regression' in sys.argv:
        args.extend(['-m', 'regression'])
        print("运行模式：回归测试")
    
    elif '--login' in sys.argv:
        args.extend(['-m', 'login'])
        print("运行模式：登录测试")
    
    # 并行执行测试（可选）
    if '--parallel' in sys.argv:
        args.extend(['-n', 'auto'])
        print("运行模式：并行执行")
    
    # 运行测试
    print(f"开始运行测试，参数：{' '.join(args)}")
    exit_code = pytest.main(args)
    
    # 返回退出码
    return exit_code


if __name__ == '__main__':
    exit_code = run_tests()
    sys.exit(exit_code)
