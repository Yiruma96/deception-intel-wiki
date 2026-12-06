---
title: "[事件] CoinTracker加密报税平台用户信息泄露衍生假客服审计邮件诱导连接钱包与输助记词案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "美国 / 全球"
date: "2024-04"
hop: "Hop-74B"
ui_self_check: "加密资产投资者在收到精准发往其报税绑定邮箱的仿冒CoinTracker税务账目核验或钱包同步异常通知邮件后，点击链接并在克隆税务同步界面中输入恢复助记词或签署恶意钱包授权。"
---

# [事件] CoinTracker加密报税平台用户信息泄露衍生假客服审计邮件诱导连接钱包与输助记词案

## 0. §四.4 界面诱骗一句话自检
> 加密资产投资者在收到精准发往其报税绑定邮箱的仿冒CoinTracker税务账目核验或钱包同步异常通知邮件后，点击链接并在克隆税务同步界面中输入恢复助记词或签署恶意钱包授权。

## 1. 事件摘要与核心载体
安全机构披露加密税务软件CoinTracker第三方营销邮件库泄露引发长尾精准钓鱼：由于绑定报税服务的邮箱对应真实持币人，攻击者每逢报税季向泄露名单发送高仿“年度加密税表异常需重新同步自托管钱包”邮件，导向克隆页面套取助记词与签名授权。

## 2. 端侧交互行为链（4 阶段）
1. 利用泄露的加密报税平台用户邮箱名单精准锁定加密资产持有者 → 2. 在报税季投递伪造年度资本利得税表报错需重新同步钱包的紧急邮件 → 3. 诱导投资者点击核验按钮进入高仿CoinTracker钱包资产同步网页 → 4. 以修复链上账目索引为名弹出助记词恢复框或恶意授权窃取资产

## 3. 权威披露原话与界面诱骗信号
> An email address that's tied to a crypto tax service tells a scammer you probably hold crypto, which makes you a target for fake support messages and wallet phishing.

## 4. 3B Agent 端侧防御与检测要点
加密报税平台仅需公开的钱包收款地址或只读接口即可计算税表，任何在报税同步界面要求输入助记词或签署链上交易的页面均为钓鱼。

## 5. 权威一手信源
- [CoinTracker Data Breach & Follow-Up Wallet Phishing Risks - Serus Security](https://www.serus.ai/data-breaches/cointracker/)
