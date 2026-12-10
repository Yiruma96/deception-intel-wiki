# [事件] Lookout追踪GravityRAT假防务招聘门户（2026-11）：高仿Google Play按钮诱导侧载GlobalRecruiters间谍App链

* **攻击类型**：定向间谍软件（Spyware） · 职业社工门户仿冒与伪应用商店弹窗诱导侧载
* **活跃时间与地区**：`GravityRAT` 框架至少自 `2015年` 起活跃；本轮活动由 Lookout 于 `2026年11月17日` 披露 · 过去 12 个月内在 `印度` 检出 `14` 台受感染设备（主要针对寻求海外防务承包商职位的印度军工与防务人员，亦可能波及他国相关人员） · 归因：关联巴基斯坦方向威胁行为体 `SpaceCobra` / `Cosmic Leopard`
* **涉事软件与样本**：
  * **恶意家族**：`GravityRAT`（跨 Android、Windows 与 macOS 的间谍框架）；同基础设施关联的 Windows Electron 云存储伪装载荷 `DropDeckX`（同类变种公开称 `HeavyLift`）
  * **核心诱饵应用与包名**：`GlobalRecruiters.apk`（`com.resumee.resumebuilder`，伪装 `"Global Recruiter"` 自动简历制作与求职对接应用）
  * **仿冒客户背书**：`recruitersglobal[.]net` 页面展示 `Airbus SE`、`BAE Systems PLC`、`Thales`、`Lockheed Martin Corporation`、`Rheinmetall AG`、`Northrop Grumman Corporation`、`Saab AB`、`Rolls-Royce`、`Safran` 标志及虚假用户评价与信任徽章
  * **关联域名与 C2 接口**：`recruitersglobal[.]net`、`movie-date[.]net`、`dock-sync[.]com`、`dropdeckx[.]com`（C2 `web.dropdeckx[.]com`）、`linkuptoday[.]net`、`cloudupnext[.]com`、`myvaultz[.]com`、`chatnplay[.]in`，以及依托 Cloudflare 伪装为 Android 开发框架的 PHP C2 域名与端点：`an-east.androidannotations[.]com/vanilla/B67j96dg.php`、`api.androidwebsys[.]com/delta/X25r87Nf.php`、`meta.androidasynclib[.]com/azure/H54F257gd4.php`、`static.androidufslib[.]com/hotel/H28j75Ft.php`、`connectivity.androidstaticserve[.]com/blue/B67j96dg.php`、`api.androiddevpool[.]com/mike/B67j96dg.php`
  * **IOC 哈希（SHA-1）**：`ce2ce25cbe461af221cf215b3c67bf531cf74855`、`1567801b0614d814ea681867891d2fb4c68a5f3b`、`4b1c78f35510f77d896014cabbed8bfd3c5a4fdf`、`c48b72f248f4ffea3e2dc960331a19556acb9256`、`a80af5b2f0c5ff71e4384dc273822eda28068878`、`10a8fcb42993fa75310a4767c03d89c5aac86e10`、`1aba3697a090e0be0dc8dbab4987c6bc585629ef`、`14a2177bf319f1d592b31153ab9526312c939ae`、`bbbdcb8a7f25c1b1345f54c95049eb8b1cea10ab`、`86683d68c942326d9f547bd6878a4da43e9eceb3`、`9ffe46c3a2c8b3131084e881e0cd2554e2d7f93d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿防务招聘门户接触与信任背书

* **行为序列与强迫交互**：
  1. 目标人员被吸引访问 `recruitersglobal[.]net` 等单页伪装网站；页面冒充国际防务猎头与商用工具站点，提供自动简历生成与高薪防务岗位对接服务。
  2. 站点通过知名航空防务企业徽标展示区、虚假用户评价、信任徽章及标准应用商店风格下载按钮建立职业公信力（同类 Windows 诱饵 `dropdeckx[.]com` 则伪装云存储工具）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼门户界面文案】**
> * 站点名称 `"Global Recruiter"`，客户端背书栏目 `"Our Clients"`（罗列 Airbus SE、BAE Systems PLC、Lockheed Martin Corporation 等跨国防务与航空企业徽标）。

#### 阶段 2：“商店审核中”弹窗诱骗与 APK 侧载

* **行为序列与强迫交互**：
  1. 当用户点击页面上的高仿 Google Play 下载按钮时，页面并未跳转至官方 Google Play 商店，而是弹出自定义提示对话框，以商店审核延迟为由诱导直接从站点侧载 `GlobalRecruiters.apk`（Windows 变种亦采用提及 Microsoft Store 的类似引导话术）。
* **真实诱骗原话 / 界面文案**：

> **【高仿商店跳转失败提示弹窗】**
> * `"The Google Play version is currently under review. Please download the APK for now."`（Google Play 版本目前正在审核中，请暂先下载 APK。）

#### 阶段 3：端内安装运行与敏感数据权限覆盖

* **行为序列与强迫交互**：
  1. `GlobalRecruiters.apk`（`com.resumee.resumebuilder`）侧载安装后在目标终端持续潜伏运行，获取读取通讯录、通话记录、历史与实时短信、GPS 定位、外部存储文件及设备网络/硬件标识的能力（对应 Windows `DropDeckX` 载荷亦具备虚拟环境规避与计划任务驻留特征）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：周期性定向情报采集与回传

* **行为序列与强迫交互**：
  1. `GravityRAT` 以 1 至 30 分钟为间隔自主运转，将设备通讯录、通话与短信记录、位置信息、外部存储中的各类文档/图像/音频文件、加密 WhatsApp 备份数据库以及 Wi-Fi 信息、设备账号与 IMEI 等敏感情报持续回传至伪装为合法 Android 框架子域的 PHP C2 节点（关联 `DropDeckX` 则采集系统信息与凭据并下载后续载荷）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GravityRAT Mobile Cyber-Campaign Targets Defense Personnel - Lookout](https://www.lookout.com/threat-intelligence/article/gravityrat-spyware)
