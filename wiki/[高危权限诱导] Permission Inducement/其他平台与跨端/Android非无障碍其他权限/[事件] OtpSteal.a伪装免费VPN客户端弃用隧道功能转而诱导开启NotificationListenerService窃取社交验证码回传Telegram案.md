# [事件] OtpSteal.a 伪装免费 VPN 客户端弃用隧道功能转而诱导开启 NotificationListenerService 窃取社交验证码回传 Telegram 案

* **攻击类型**：高危权限诱导 · 伪装工具应用滥用通知监听服务（`NotificationListenerService`）窃取一次性验证码（OTP）实施账号接管
* **活跃时间与地区**：2025 年第二季度（Q2 2025）活跃 · 全球（卡巴斯基 Q2 2025 移动威胁统计背景：全季共拦截 1,071 万次移动端恶意软件、广告软件及不受欢迎软件攻击，检出 142,762 个恶意及潜在不受欢迎 Android 安装包，其中移动银行木马 42,220 个、勒索木马 695 个，木马类影响 31.69% 遇袭移动用户）
* **涉事软件与样本**：恶意家族与卡巴斯基判定名 `Trojan-Spy.AndroidOS.OtpSteal.a`；伪装形态为虚假 VPN 客户端（Fake VPN client）；滥用系统权限/能力为 Android `NotificationListenerService`（通知监听服务）；窃取数据外传通道为攻击者控制的 Telegram 聊天群组（经 Telegram Bot 转发）。原文未披露具体 APK 包名、SHA-256 哈希、分发域名或 Telegram Bot 标识。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚假 VPN 客户端伪装与引流安装

* **行为序列与强迫交互**：
  1. 攻击者将间谍木马 `Trojan-Spy.AndroidOS.OtpSteal.a` 包装为虚假 VPN 客户端，以常规 VPN 网络代理功能作为表面卖点诱骗 Android 用户下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：弃用宣传功能并诱导授予通知监听服务权限

* **行为序列与强迫交互**：
  1. 受害者启动该虚假 VPN 客户端后，应用并未提供其宣传的任何真实 VPN 网络功能。
  2. 木马转而引导用户为其开启 Android 系统的通知监听服务（`NotificationListenerService`）权限，以获取全局状态栏通知内容的读取能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默拦截即时通讯与社交应用 OTP 验证码

* **行为序列与强迫交互**：
  1. 获得通知监听权限后，木马在后台持续截获多款即时通讯应用与社交网络应用推送至状态栏的一次性登录验证码（OTP）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：经 Telegram Bot 外传验证码完成账号接管

* **行为序列与强迫交互**：
  1. 木马将截获的各社交与通讯平台 OTP 验证码通过内置 Telegram 机器人（Bot）实时转发至攻击者控制的 Telegram 聊天频道。
  2. 攻击者利用窃取的验证码劫持并接管受害者的社交与即时通讯账号。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [IT Threat Evolution in Q2 2025 Mobile Statistics: Fake VPN Client OtpSteal.a Abusing Notification Listener - Kaspersky Securelist](https://securelist.com/malware-report-q2-2025-mobile-statistics/117349)
