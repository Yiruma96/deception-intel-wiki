# [事件] 非洲 M-Pesa、OPay 与 PalmPay 本土仿冒移动钱包钓鱼与 USSD 会话劫持 APK

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 肯尼亚（M-Pesa）、尼日利亚（OPay / PalmPay）及撒哈拉以南非洲移动支付市场
* **涉事软件与样本**：仿冒本土移动钱包、包裹追踪与网店 APK（含 Kaspersky 追踪的 `Trojan.AndroidOS.Boogr.gsh` 及 SMS/USSD 窃资木马）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过伪造发件人 ID 的短信与本地语言/皮钦语社交消息，冒充钱包代理商、银行客服或物流追踪诱导侧载假 APK。 | **【本地化代理商与钱包升级诱饵】**<br>（区域研究与年报未给出逐字短信原文） |
| **2. 诱导进入/下载** | 诱导授予短信读取（SMS）、悬浮窗及通话/USSD 控制权限。 | — |
| **3. 端内强迫交互** | 弹出高仿钱包登录框/WebView 截获 4–6 位钱包 PIN 与密码，同时拦截短信 OTP 并劫持未加密的 **USSD 移动支付会话指令**。 | — |
| **4. 盗刷/收割** | 结合 SIM 卡劫持或后台静默发送 SMS/USSD 转账指令，秒速添加收款人清空移动钱包余额。 | — |

### 汇聚信源与样本
* [Kaspersky Securelist: The Mobile Threat Landscape in 2024 — SMS/USSD Trojans (2025-03-03)](https://securelist.com/mobile-threat-report-2024/115494/)
* [YouVerify: Mobile Money Fraud Prevention in Kenya — M-Pesa & USSD Attacks (2026-04-20)](https://youverify.co/en/blogs/mobile-money-fraud-prevention-kenya-guide)
