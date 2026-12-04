# [事件] GoldPickaxe 跨 iOS（TestFlight/MDM）与 Android 窃取活体刷脸视频结合 AI 换脸绕过银行 KYC 木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 泰国、越南为主（GoldFactory 团伙 2025–2026 仍活跃，波及印尼与繁中/西语区）
* **涉事软件与样本**：`GoldPickaxe.iOS`（`4571f8c8560a8a66a90763d7236f55273750cf8dd8f4fdf443b5a07d7a93a3df`）、`GoldPickaxe.Android`（`b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875`），伪装泰国政府 `Digital Pension` 等 20+ 政务/金融应用

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 借退税/养老金补贴短信冒充财政部官员引导加 LINE；iOS 端早期经 `TestFlight`、后期经泰语图文教程诱骗安装 **MDM 企业描述文件**完全控机，Android 端经高仿 Google Play 页侧载。 | — |
| **2. 诱导进入/下载** | 先在假 `Digital Pension` 页收集姓名、手机号与密码；iOS 端诱导开启自定义短信过滤扩展，Android 端诱导开启无障碍服务。 | — |
| **3. 端内强迫交互** | 下发 `upload_idcard` 与 `face` 指令，引导受害者拍摄身份证正反面并录制**眨眼、微笑、转头等完整活体人脸视频**，同时在手机端开启本地 SOCKS5 + FRP 反向代理。 | **【iOS 端活体人脸采集界面引导原文】**<br>「Please hold the camera steady」「Please blink」 |
| **4. 盗刷/收割** | 将窃取的人脸视频输入 **AI 换脸服务**生成实时深度伪造画面，在攻击者自有设备上登录受害者银行 App 通过刷脸 KYC 校验清空存款。 | — |

### 汇聚信源与样本
* [Group-IB: Face Off — First iOS Trojan GoldPickaxe Stealing Facial Recognition Data for AI Deepfake KYC Bypass (2024-02)](https://www.group-ib.com/blog/goldfactory-ios-trojan/)
* [Group-IB Threat Intelligence Profile: GoldFactory Group (2025–2026)](https://www.group-ib.com/masked-actors/goldfactory/)
