# [事件] MazarBot借彩信包裹短信链接诱导安装并索取设备管理员权限案

* **攻击类型**：Android 短信钓鱼（Smishing）侧载 / 设备管理员权限诱骗与代理中间人银行木马
* **活跃时间与地区**：2015 年 11 月首次由 Recorded Future 发现踪迹，2016 年 2 月由 Heimdal Security 披露活跃群发攻击（报告更新于 2024 年 11 月 15 日） · 当时面向随机手机号群发、具体地域边界未明 · 2016 年 2 月 12 日 VirusTotal 检出率仅 `3/54`
* **涉事软件与样本**：恶意家族 `Mazar Android BOT`（`Mazar BOT`）；伪装应用名 `MMS Messaging`；分发网址 `hxxp://www.mmsforyou[.]net/mms.apk`；Tor 合法拉取源 `https://f-droid.org/repository/browse/?fdid=org.torproject.android`、`https://play.google.com/store/apps/details?id=org.torproject.android`；Tor 洋葱 C2 `hxxp://pc35hiptpcwqezgs[.]onion`；回传号码 `9876543210`（`+98` 伊朗区号）；本地释放伪装文件 `polipo.mp3`（122,933 字节）、`tor.mp3`（1,885,100 字节）、`debiancacerts.bks`、`torpolipo.conf`、`torpolipo_old.conf`、`torrc`、`torrc_old`；声明权限 `SEND_SMS`、`RECEIVE_BOOT_COMPLETED`、`INTERNET`、`SYSTEM_ALERT_WINDOW`、`WRITE_SMS`、`ACCESS_NETWORK_STATE`、`WAKE_LOCK`、`GET_TASKS`、`CALL_PHONE`、`RECEIVE_SMS`、`READ_PHONE_STATE`、`READ_SMS`、`ERASE_PHONE` 及设备管理员权限（Device Administrator rights）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：随机群发仿冒彩信通知短信

* **行为序列与强迫交互**：
  1. 攻击者向随机手机号码批量发送伪装为多媒体消息（MMS）查看提醒的短信。
  2. 短信内附带指向外部托管恶意安装包 `mms.apk` 的链接，诱导收件人点击查看所谓彩信内容。
* **真实诱骗原话 / 界面文案**：

> **【诱饵短信原话（报告脱敏实录）】**
> * `"You have received a multimedia message from +[country code] [sender number] Follow the link http://www.mmsforyou[.]Net/mms.apk to view the message."`（“您收到一条来自 +[国家代码] [发件号码] 的多媒体消息，请点击链接查看消息。”）

#### 阶段 2：诱导放行未知来源侧载并确认高危权限

* **行为序列与强迫交互**：
  1. 受害者通过浏览器下载 `mms.apk` 并在系统允许“未知来源”应用安装的条件下触发安装流程。
  2. 安装确认页面伪装为名为 `MMS Messaging` 的消息应用（配绿色短信气泡图标），列出短信编辑/读取/接收、联网、付费拨号发信、读取设备状态及悬浮窗等权限列表，诱导点击 `Install`。
* **真实诱骗原话 / 界面文案**：

> **【应用安装权限确认界面文案（报告截图）】**
> * 应用名称：`"MMS Messaging"`
> * 安装权限确认文案：`"Do you want to install this application? It will get access to: Allow this app to: Your messages (edit your text messages (SMS or MMS), read your text messages (SMS or MMS), receive text messages (SMS)) / Network communication (full network access) / Services that cost you money (directly call phone numbers, send SMS messages) / Phone calls (read phone status and identity) / System tools (draw over other apps, prevent phone from sleeping, retrieve running apps)"`（“是否要安装此应用程序？它将获得以下权限：允许此应用操作您的短信、完整网络访问、可能产生费用的拨号与发信服务、读取通话状态与身份以及悬浮窗和防休眠等系统工具。”）

![阶段 2 实景（报告原图）：仿冒 MMS Messaging 安装包权限确认弹窗截图](../../../../assets/report_screenshots/p1_perm/heimdalsecurity-com-2f3a7e731a_2f58f830.png)

#### 阶段 3：索取设备管理员权限并部署 Tor 匿名信道

* **行为序列与强迫交互**：
  1. 恶意应用运行后索取设备管理员权限（含 `ERASE_PHONE` 等高危系统级控制能力），大幅提高用户卸载与清理阻力。
  2. 样本经由 F-Droid 或 Google Play 公开链接下载并解包运行 Tor 客户端，随后连接 `.onion` 暗网服务节点完成上线。
  3. 感染成功后自动向 `+98` 号码 `9876543210` 发送包含设备位置信息的确认短信 `"Thank you"`。
* **真实诱骗原话 / 界面文案**：原文未披露设备管理员弹窗具体界面话术。

#### 阶段 4：短信双因素窃取、Polipo 本地代理劫持与浏览器注入

* **行为序列与强迫交互**：
  1. 木马在端侧释放伪装为 `.mp3` 的 `Polipo` 与 `Tor` 组件并建立本地代理链，在设备与网络服务之间实施中间人流量篡改。
  2. 借助悬浮窗与系统控制权限向 Chrome 浏览器注入恶意界面，并可执行读取网银双因素短信验证码、向高资费号码发信、阻断通话、接管按键与休眠状态乃至远程擦除整机数据等恶意指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多媒体后缀伪装与本地双跳代理**：样本将 HTTP 代理 `Polipo`（源自 Polipoid）与 `Tor` 客户端二进制分别伪装存储为 `polipo.mp3` 和 `tor.mp3`，配合自定义证书（`debiancacerts.bks`）及配置文件（`torpolipo.conf`、`torrc`）在回环地址将 HTTP 代理串联至 SOCKS5 通道，实现隐蔽 C2 控制与端侧中间人劫持。
* **区域检测自杀规避机制**：代码在启动校验阶段调用系统接口检查设备国家/区域代码（`locale.getCountry()`），若识别为俄罗斯（`RU`）则直接终止当前进程以避开特定地区安全监测。
* **防御检测要点**：端侧安全策略应拦截由短信链接触发的未知来源 APK 侧载，并对同时声明短信读写、付费呼叫/发信、悬浮窗与设备管理员权限，且释放伪装媒体文件建立本地代理的样本实施高危阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mazar BOT - the Android Malware That Can Erase Your Phone - Heimdal Security](https://heimdalsecurity.com/blog/security-alert-mazar-bot-active-attacks-android-malware)
  * [MazarBOT Android Malware Distributed via SMS Spoofing Campaign - Tripwire](https://www.tripwire.com/state-of-security/mazarbot-android-malware-distributed-via-sms-spoofing-campaign)
