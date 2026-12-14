# api_client.py
import requests
from config import BASE_URL

class ProjApi:
    def __init__(self):
        # 使用 session 可以保持连接，提升性能
        self.session = requests.Session()

    def login(self, user_info):
        """登录并返回 Token"""
        res = self.session.post(f"{BASE_URL}/api/auth/login", json=user_info)
        assert res.status_code == 200
        return res.json()["data"]["token"]

    def create_asset(self, token, asset_data):
        """创建资产，token 为空时不带鉴权头，用于测试未登录拦截"""
        headers = {"Authorization": f"Bearer {token}"} if token else {}
        res = self.session.post(f"{BASE_URL}/api/assets", json=asset_data, headers=headers)
        return res.json()

    def apply_loan(self, token, loan_data):
        """申请借用"""
        headers = {"Authorization": f"Bearer {token}"}
        res = self.session.post(f"{BASE_URL}/api/asset-loans", json=loan_data, headers=headers)
        return res.json()

    def approve_loan(self, token, loan_id, remark):
        """审批通过（PUT请求）"""
        headers = {"Authorization": f"Bearer {token}"}
        res = self.session.put(f"{BASE_URL}/api/asset-loans/{loan_id}/approve", json={"remark": remark}, headers=headers)
        return res.json()

    def get_asset_status(self, token, asset_id):
        """查询资产状态"""
        headers = {"Authorization": f"Bearer {token}"}
        res = self.session.get(f"{BASE_URL}/api/assets/{asset_id}", headers=headers)
        # 注意这里的坑：我们之前发现这里没有 data 包装
        return res.json()["currentStatus"]