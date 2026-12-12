 资产管理与活动协同系统 - 接口自动化测试框架

 📖 项目简介
本项目是针对社团资产管理与活动系统核心业务链路（鉴权、资产创建、借用审批流转）的接口自动化测试框架。

 🛠️ 技术栈
- Python 3.13
- Pytest (测试框架)
- Requests (HTTP请求库)

 🏗️ 框架设计
采用分层设计思想，实现数据与逻辑解耦：
- config.py：环境配置与测试账号管理
- api_client.py：接口请求封装层（PO模式）
- conftest.py：Pytest 全局 Fixture（管理 JWT Token 复用）
- test_asset_flow.py：核心业务测试用例层

 🚀 如何运行
1. 安装依赖：`pip install -r requirements.txt`
2. 启动被测后端服务
3. 执行测试：`pytest test_asset_flow.py -s -v`

 ✅ 测试覆盖
- 核心正向链路：管理员登录 -> 创建资产 -> 普通用户申请借用 -> 管理员审批 -> 校验状态机流转一致性。
- 设计亮点：实现了跨接口动态参数提取（Token 与 资产ID）；使用 Session 级 Fixture 提升执行效率。
