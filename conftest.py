# conftest.py

import pytest
from api_client import ProjApi
from config import ADMIN_USER, NORMAL_USER

@pytest.fixture(scope="session")
def api():
    """全局唯一的 API 实例"""
    return ProjApi()

@pytest.fixture(scope="session")
def admin_token(api):
    """全局管理员 Token（只登录一次）"""
    return api.login(ADMIN_USER)

@pytest.fixture(scope="session")
def user_token(api):
    """全局普通用户 Token"""
    return api.login(NORMAL_USER)