"""
项目路径与接口基地址等配置。

多环境：在运行前设置环境变量即可覆盖默认值，例如：

    set API_BASE_URL=https://api.example.com/adminapi
    python main.py
"""
from __future__ import annotations

import os
from pathlib import Path


def _root() -> Path:
    return Path(__file__).resolve().parent.parent


def _get(key: str, default: str) -> str:
    v = os.environ.get(key)
    if v is None or v.strip() == "":
        return default
    return v


# 项目根目录（随代码仓库位置变化，一般无需改环境变量）
PROJECT_ROOT = Path(_get("PROJECT_ROOT", str(_root()))).resolve()

# 接口根路径，无尾部斜杠
API_BASE_URL = _get("API_BASE_URL", "https://150.158.78.234/adminapi").rstrip("/")

# 目录与文件
REPORT_DIR = Path(_get("REPORT_DIR", str(PROJECT_ROOT / "report")))
LOG_DIR = Path(_get("LOG_DIR", str(PROJECT_ROOT / "log")))
DATA_DIR = Path(_get("DATA_DIR", str(PROJECT_ROOT / "data")))
LOGIN_EXCEL_PATH = Path(_get("LOGIN_EXCEL_PATH", str(DATA_DIR / "data1.xlsx")))

REPORT_HTML_NAME = "report.html"


def report_html_path() -> Path:
    """pytest-html 输出文件路径。"""
    return REPORT_DIR / REPORT_HTML_NAME