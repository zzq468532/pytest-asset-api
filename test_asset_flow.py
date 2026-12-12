# test_asset_flow.py
import pytest

def test_asset_borrow_flow(api, admin_token, user_token):
    """测试：资产创建 -> 申请 -> 审批全链路"""
    
    # 1. 构造数据：管理员创建资产
    asset_info = {
        "name": "企业级测试大宝剑",
        "category": "服装道具类",
        "ownershipType": "社团公有",
        "currentStatus": "可用"
    }
    asset_res = api.create_asset(admin_token, asset_info)
    assert asset_res["code"] == 200
    asset_id = asset_res["data"]["id"]
    
    # 2. 普通用户申请借用
    loan_info = {
        "assetId": asset_id,
        "startDate": "2026-12-15",
        "expectedReturnDate": "2026-12-20",
        "remark": "Fixture 框架发起的借用"
    }
    loan_res = api.apply_loan(user_token, loan_info)
    assert loan_res["data"]["status"] == "pending"
    loan_id = loan_res["data"]["id"]
    
    # 3. 管理员审批
    approve_res = api.approve_loan(admin_token, loan_id, "同意借用")
    assert approve_res["code"] == 200
    
    # 4. 验证资产状态
    final_status = api.get_asset_status(admin_token, asset_id)
    assert final_status == "已借出", "BUG：审批通过后，资产未变为已借出"

