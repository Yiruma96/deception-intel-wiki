# [事件] Vapor 331 款虚拟显示全屏广告劫持与隐藏桌面图标流氓工具集群（6,000 万+下载）

* **攻击类型**：金融欺诈
* **活跃时间与地区**：2024–2026 · 全球 Google Play 平台超 6,000 万次下载 Android 终端
* **涉事软件与样本**：`Vapor` 恶意工具集群（331 款伪装二维码扫描、记账、健康监测、壁纸与手机清理工具 App）及 Dr.Web 追踪的 `Android.HiddenAds.Aegis` / `Program.FakeAntiVirus.1` / `Android.Joker.2496`（`Useful Cleaner`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 在 Google Play 先上架功能完全正常的干净实用工具（扫码、记账、清理、健康），通过商店审核并积累大量下载量后，借助后续版本更新（Versioning）彻底剥离正常功能、注入流氓广告与恐吓模块。 | **【伪装系统组件名躲避卸载与假杀毒恐吓】**<br>部分样本在系统应用列表中将自身更名为「Google Voice」迷惑用户；`Program.FakeAntiVirus.1` 则模拟全盘扫描虚报中毒威胁要求付费购买完整版清除（具体弹窗逐字原文一手报告未披露）。 |
| **2. 诱导进入/下载** | 利用声明 `ContentProvider` 借系统自动查询在 Android 13+ 实现零交互后台自启动，并拉起空白通知栏前台服务常驻保活。 | — |
| **3. 端内强迫交互** | 通过原生代码禁用桌面启动图标并隐藏最近任务列表；**完全不申请 `SYSTEM_ALERT_WINDOW` 悬浮窗权限**，而是滥用 `DisplayManager.createVirtualDisplay` 配合 `Presentation` API 在其他正常应用上层强弹无法退出的全屏插屏广告与钓鱼登录窗，同时注册空的返回键（Back）回调直接锁死退出通道。 | — |
| **4. 盗刷/收割** | 持续制造虚假广告曝光牟利，或在全屏劫持窗口弹出仿冒 Facebook/YouTube 登录页与付费增值订阅页面（`Android.Joker` 静默订购付费服务）收割用户。 | — |

### 汇聚信源与样本
* [IAS Threat Lab: Vapor Ad-Fraud Scheme — 180+ Fake Android Utility Apps (2025-03-05)](https://integralads.com/insider/ias-threat-lab-fraud-scheme-fake-android-apps/)
* [Bitdefender Labs: Vapor Campaign — 331 Malicious Google Play Apps Bypassed Android Security with 60M+ Downloads (2025-03-18)](https://www.bitdefender.com/en-gb/blog/labs/malicious-google-play-apps-bypassed-android-security)
* [Doctor Web: Review of Virus Activity on Mobile Devices in 2025 — HiddenAds, FakeAntiVirus & Useful Cleaner Joker (2026-01-15)](https://news.drweb.com/show/?i=15104&lng=en&c=5)
