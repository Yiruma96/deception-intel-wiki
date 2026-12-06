---
title: "[事件] 希腊警方通报假冒Power Pass与Market Pass政务补贴申领网关套取网银密码与OTP案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "希腊"
date: "2023-10"
hop: "Hop-71A"
ui_self_check: "受害者在仿冒希腊政务补贴申领银行选择门户与克隆电子银行登录界面中，被核实收款账户即可领取Power Pass电费补贴或Market Pass生活补贴的电话及消息话术欺骗，填写电子银行用户名、密码及一次性动态验证码。"
---

# [事件] 希腊警方通报假冒Power Pass与Market Pass政务补贴申领网关套取网银密码与OTP案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒希腊政务补贴申领银行选择门户与克隆电子银行登录界面中，被核实收款账户即可领取Power Pass电费补贴或Market Pass生活补贴的电话及消息话术欺骗，填写电子银行用户名、密码及一次性动态验证码。

## 1. 事件摘要与核心载体
希腊警方网安部门破获特大政务补贴钓鱼团伙：犯罪分子以发放Power Pass电费补贴与Market Pass生活补贴为饵发送链接，诱导民众在高仿申领网关点选开户行并在克隆网银页交出密码与动态码，盗转逾六百万欧元。

## 2. 端侧交互行为链（4 阶段）
1. 冒充税务或电力部门致电并发送Power Pass与Market Pass补贴申领链接 → 2. 受害者打开高仿政务补贴网关并在合作银行列表中点选开户银行图标 → 3. 无缝跳转至像素级克隆的商业银行电子银行登录与账户核验表单 → 4. 提交网银账号密码与一次性短信验证码后存款被瞬间跨行转走

## 3. 权威披露原话与界面诱骗信号
> αναφορικά με επιστροφή χρηματικού ποσού, χορήγηση επιδομάτων όπως market pass, fuel pass, power pass

## 4. 3B Agent 端侧防御与检测要点
办理政务补贴仅需使用国家税务认证凭据并提供IBAN收款账号，端侧应阻断任何以发放补贴为名索要电子银行登录密码与OTP的聚合选行门户。

## 5. 权威一手信源
- [LiFO: Phishing Εξαρθρώθηκε εγκληματική οργάνωση με λεία 6 εκατ ευρώ](https://www.lifo.gr/now/greece/phishing-exarthrothike-egklimatiki-organosi-me-leia-6-ekateu)
- [Hellenic Bank Association: Phishing Awareness Campaign](https://www.hba.gr/info/PhishingCamp)
