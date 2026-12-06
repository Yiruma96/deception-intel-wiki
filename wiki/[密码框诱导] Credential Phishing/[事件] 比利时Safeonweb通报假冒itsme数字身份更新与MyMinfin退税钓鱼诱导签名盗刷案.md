---
title: "[事件] 比利时Safeonweb通报假冒itsme数字身份更新与MyMinfin退税钓鱼诱导签名盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "比利时"
date: "2026-10"
hop: "Hop-71A"
ui_self_check: "受害者在仿冒比利时联邦财政部MyMinfin退税门户与手机端itsme数字身份授权弹窗界面中，被四十八小时内未验证将冻结账户或需扫码确认银行信息以领取退税的话术误导，填写银行资料并批准非本人发起的数字身份签名请求。"
---

# [事件] 比利时Safeonweb通报假冒itsme数字身份更新与MyMinfin退税钓鱼诱导签名盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒比利时联邦财政部MyMinfin退税门户与手机端itsme数字身份授权弹窗界面中，被四十八小时内未验证将冻结账户或需扫码确认银行信息以领取退税的话术误导，填写银行资料并批准非本人发起的数字身份签名请求。

## 1. 事件摘要与核心载体
比利时网络安全中心Safeonweb通报多轮钓鱼攻击：诈骗分子伪造数字身份itsme账户限制通知及财政部MyMinfin退税二维码邮件，诱导居民在高仿政务网页填写银行信息，并在手机端itsme批准攻击者发起的交易签名。

## 2. 端侧交互行为链（4 阶段）
1. 伪造官方发件人投递itsme账户冻结预警或MyMinfin税务退费通知及二维码 → 2. 受害者点击按钮或扫码进入高仿联邦财政部与数字身份核验门户 → 3. 钓鱼页收集身份证号与银行卡信息并由攻击者后台实时发起网银登录 → 4. 受害者在手机itsme应用中误点批准非本人发起的签名请求导致被盗刷

## 3. 权威披露原话与界面诱骗信号
> Some messages claim that your account will be blocked unless you confirm your details quickly. Others promise a refund or claim that your information is incomplete.

## 4. 3B Agent 端侧防御与检测要点
查询税务退费应手动访问MyMinfin官方门户，并在itsme端侧核对交易发起方与操作摘要，拒绝任何非本人主动发起的签名请求。

## 5. 权威一手信源
- [Safeonweb: Beware of fake emails impersonating itsme](https://safeonweb.be/en/news/beware-fake-emails-impersonating-itsmer)
- [Safeonweb: Warning fake refund from the SPF Finances do not scan the QR code](https://safeonweb.be/en/news/warning-fake-refund-spf-finances-do-not-scan-qr-code)
