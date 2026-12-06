---
title: "[事件] 印度伪造RTO电子罚单应用故意触发UPI支付失败挽留受害者并开启自定义VPN与呼叫转移案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度"
date: "2025-12"
hop: "Hop-97A"
ui_self_check: "车主收到交通违章待缴通知侧载伪装RTO e-Challan的应用，按提示放行VPN、短信与电话权限并提交身份信息及UPI支付密码时界面反复提示“验证失败请重试”，期间后台已通过自定义VPN隐匿C2并操控USSD呼叫转移。"
---

# [事件] 印度伪造RTO电子罚单应用故意触发UPI支付失败挽留受害者并开启自定义VPN与呼叫转移案

## 0. §四.4 界面诱骗一句话自检
> 车主收到交通违章待缴通知侧载伪装RTO e-Challan的应用，按提示放行VPN、短信与电话权限并提交身份信息及UPI支付密码时界面反复提示“验证失败请重试”，期间后台已通过自定义VPN隐匿C2并操控USSD呼叫转移。

## 1. 事件摘要与核心载体
CYFIRMA于2025年12月剖析针对印度车主的双阶段隐蔽金融窃密木马（包名如`com.Ixstqn.android`，采用NP控制流混淆）：攻击者以交通管理部门RTO电子违章罚单（e-Challan）查询缴纳为诱饵，诱导受害者侧载一阶段加载器并静默安装自动隐藏桌面图标的二阶段载荷；应用不仅诱导用户批准自定义`VpnService`拦截操控本机流量以逃避安全软件网络抓包与检测，还索取短信与电话拨打权限执行OTP截获及USSD呼叫转移，同时在前台渲染逼真的罚单收银台收集Aadhaar/PAN身份证件、银行卡CVV与UPI PIN，并故意模拟UPI扣款失败弹出欺骗性“核验中”提示稳住受害者以便后台洗劫账户。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪造交通违章逾期通知诱导车主侧载RTO罚单应用，并引导完成隐藏应用抽屉图标的二阶段载荷部署 → 2. 请求开启自定义`VpnService`建立本地流量控制层以屏蔽安全工具抓包，同步索取读写短信与外呼电话权限 → 3. 展示高仿政务e-Challan核验表单，连环套取身份证号、网银账密、银行卡CVV及UPI支付PIN码 → 4. 前端故意返回UPI交易失败与持续验证假象拖延时间，后台同步拦截银行短信OTP并触发USSD指令配置呼叫转移盗刷

## 3. 权威披露原话与界面诱骗信号
> CYFIRMA技术报告指出，该伪装RTO电子罚单的二阶段安卓木马一方面注册自定义VPNService操控流量以隐蔽C2通信，另一方面诱导授予全套短信与电话权限触发USSD呼叫转移，并在假收银台故意制造UPI支付失败提示持续套取全套金融凭据。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别“交通罚单/政务缴费”侧载安装包内嵌故意报错收银台模板，并由HSDR阻断非通讯类隐藏图标应用并发启用`VpnService`与自动拨打`*21*`等USSD呼叫转移指令。

## 5. 权威一手信源
- [RTO Challan Fraud: Technical Report on Two-Stage APK Abusing VPNService & Telephony Takeover - CYFIRMA](https://www.cyfirma.com/research/rto-challan-fraud-a-technical-report-on-apk-based-financial-and-identity-theft/)
