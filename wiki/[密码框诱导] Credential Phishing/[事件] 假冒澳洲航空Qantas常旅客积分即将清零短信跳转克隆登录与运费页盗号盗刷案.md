---
title: "[事件] 假冒澳洲航空Qantas常旅客积分即将清零短信跳转克隆登录与运费页盗号盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "澳大利亚 / 亚太"
date: "2026-02"
hop: "Hop-73A"
ui_self_check: "受害会员在点击积分逾期提醒短信跳转的高仿澳洲航空常旅客网页中，被大额里程即将作废清零需立即登录兑奖的话术诱导，输入了会员账号、安全PIN码、动态验证码及信用卡运费信息。"
---

# [事件] 假冒澳洲航空Qantas常旅客积分即将清零短信跳转克隆登录与运费页盗号盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害会员在点击积分逾期提醒短信跳转的高仿澳洲航空常旅客网页中，被大额里程即将作废清零需立即登录兑奖的话术诱导，输入了会员账号、安全PIN码、动态验证码及信用卡运费信息。

## 1. 事件摘要与核心载体
澳大利亚反诈机构Scamwatch与澳航Qantas官方预警：不法分子群发常旅客里程即将清零的紧急短信，诱导会员点击伪装子域名短链进入高仿积分商城，在克隆登录框输入会员号、PIN码与OTP并在兑奖运费页提交信用卡密。

## 2. 端侧交互行为链（4 阶段）
1. 伪造航司发送方名称群发常旅客积分即将到期作废的紧急短信与邮件 → 2. 诱导会员点击伪装子域名的短链跳转至像素级复刻的常旅客登录门户 → 3. 实时截取输入的常旅客卡号、安全PIN码及一次性短信验证码盗走里程 → 4. 进一步展示零元积分换礼页诱导填写信用卡信息支付小额运费双重盗刷

## 3. 权威披露原话与界面诱骗信号
> The email or text message will urge you to click a link to either: claim a refund; claim a gift; redeem points that are about to expire.

## 4. 3B Agent 端侧防御与检测要点
移动端安全智能体应拦截短信中带品牌子域名伪装的积分清零短链，在非航司官方域名触发常旅客PIN码与信用卡双表单采集时锁定告警。

## 5. 权威一手信源
- [Scam alert: Qantas impersonation scam - Scamwatch Australia](https://www.scamwatch.gov.au/about-us/news-and-alerts/scam-alert-qantas-impersonation-scam)
- [Cyber safety and latest scams | Qantas Official](https://www.qantas.com/en-jp/help/cyber-safety-scams)
