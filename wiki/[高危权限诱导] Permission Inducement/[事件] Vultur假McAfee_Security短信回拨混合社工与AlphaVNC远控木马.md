# [事件] Vultur 假 McAfee Security 短信回拨混合社工与 AlphaVNC 远控木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 欧洲及多国手机银行用户（NCC Group Fox-IT 2024 年 3 月披露升级版）
* **涉事软件与样本**：Brunhilda 篡改 `McAfee Security`（`com.wsandroid.suite` `edef007f1ca60fdf75a7d5c5ffe09f1fc3fb560153633ec18c5ddb46cc75ea21`）、`Vultur` 载荷（`se.accessibility.app` `fc8c69bddd40a24d6d28fbf0c0d43a1a57067b19e6c3cc07e2664ef4879c221b`，冒用 TalkBack 无障碍服务）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | **短信 + 语音混合社工**：先发短信虚构大额未授权扣款诱导受害者主动回拨，假客服在通话中发来第二条带链接短信诱导侧载篡改版 `McAfee Security`。 | **【假杀软保护关闭恐吓与目标 App 阻断维护提示原文】**<br>无障碍诱导：「Your system not safe, service McAfee Master Protection turned off. For using full device protection turn it on.」<br>阻断页：「Temporarily Unavailable」 |
| **2. 诱导进入/下载** | Dropper 逐层解密部署 3 阶段 Vultur 载荷，以系统不安全警告强迫诱导开启无障碍权限并自动授予未知来源安装权。 | — |
| **3. 端内强迫交互** | 窃取按键、屏幕内容与锁屏图案，可禁用 Keyguard 绕过锁屏，并对目标银行 App 弹出「Temporarily Unavailable」维护页阻止受害者查看余额。 | — |
| **4. 盗刷/收割** | 经 AlphaVNC/ngrok 与 41 条 FCM 无障碍指令实施黑屏点击滑动、远程文件读写管理与端侧银行盗刷。 | — |

### 汇聚信源与样本
* [NCC Group (Fox-IT): Android Malware Vultur Expands Its Wingspan (2024-03)](https://www.nccgroup.com/research/android-malware-vultur-expands-its-wingspan/)
