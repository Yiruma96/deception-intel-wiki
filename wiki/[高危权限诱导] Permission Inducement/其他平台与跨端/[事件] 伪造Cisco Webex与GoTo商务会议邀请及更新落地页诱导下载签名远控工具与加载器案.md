# [事件] 伪造Cisco Webex与GoTo商务会议邀请及更新落地页诱导下载签名远控工具与加载器案

* **攻击类型**：高危权限诱导 · 搜索引擎恶意广告（Malvertising）与伪造商务会议/日程邀请诱导执行木马加载器及合法签名远程管理软件（RMM）
* **活跃时间与地区**：2023 年 9 月（Webex 恶意广告投放 BatLoader/DanaBot 活动，恶意广告在 Google 持续在线近一周，Google 于 9 月 15 日处置关联账户）及 2025 年 8 月至 12 月（Blackpoint Cyber 披露 GoTo Resolve 联动 ScreenConnect 活动） · 面向全球企业办公用户（覆盖 13 个不同行业领域） · 原文未披露具体受害主机总数与经济损失金额
* **涉事软件与样本**：
  * 品牌伪装与诱饵文件：仿冒 Cisco Webex 搜索广告与高仿官网 `webexadvertisingoffer[.]com`（`31.31.196[.]208`）；伪造日程邀请可执行文件（如 `232invite_s_8DDFF00C56FF12-3-0_c_w (1).exe`）
  * 跳转与隐蔽过滤基础设施：Firebase 跟踪模板短链 `trixwe.page.link`、访客指纹分流站 `monoo3at[.]com`（`206.71.149[.]46`）
  * 恶意加载器与载荷：`BatLoader` MSI 安装包 `Installer90.2.msi`（下载源 `fugas[.]site/debug/Installer90.2.msi`，SHA-256：`2727a418f31e8c0841f8c3e79455067798a1c11c2b83b5c74d2de4fb3476b654`），C2 为 `updatecorporatenetworks[.]ru`（`91.199.147[.]226`）；二阶段木马 `DanaBot`（SHA-256：`7a1245584c0a12186aa7228c75a319ca7f57e7b0db55c1bd9b8d7f9b397bfac8`）
  * 滥用的合法签名远控工具：GoTo Resolve、ScreenConnect（实例 ID：`a0854298238b2442`、`e69d50b6ca31c3ec`；外联域名含 `server[.]kukujuju[.]online`、`wsecu[.]in`、`bterwqasdf[.]online`、`blog[.]alrvpanl[.]top`、`support[.]ssaconn3ct[.]info`）及 GoToAssist 补丁组件 `WinGet`
  * 滥用高危能力：Windows MSI/EXE 本地软件安装执行权限、合法签名 RMM 无人值守远程访问与计划任务持久化权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒品牌搜索广告与伪造日程邀请触达企业用户

* **行为序列与强迫交互**：
  1. **Webex 恶意广告分支（Malwarebytes ThreatDown，2023 年 9 月）**：攻击者购买 Google 搜索赞助广告并冒用 Cisco Webex 品牌图标与官方显示域名 `https://www.webex.com`（广告主详情实为一名墨西哥个人账户），当企业员工搜索 `"webex"` 准备下载会议客户端时，该恶意广告排在自然搜索结果首位。
  2. **GoTo 日程邀请分支（Blackpoint Cyber，2025 年 8 月—12 月）**：攻击者跨 13 个行业向企业员工投递伪装成会议日程邀请的恶意下载文件（如 `232invite_s_8DDFF00C56FF12-3-0_c_w (1).exe`），诱导参会者误以为是商务会议入口而点击下载。
* **真实诱骗原话 / 界面文案**：

> **【Google 搜索置顶恶意赞助广告界面文案（Webex 案）】**
> * 广告标题：`"Webex - Meetings"`（Webex - 会议）
> * 展示域名：`"https://www.webex.com"`
> * 广告正文：`"This help dashboard is relevant to free subscriptions purchased via Webex. Roundtable Templates. Breakout Sessions. Three simple steps to sign-up for your free Webex plan. Smart Status. Highlights: Webinars Available, Events Available, Help Center Available."`（本帮助面板适用于通过 Webex 购买的免费订阅。圆桌模板、分组会议。三步即可注册您的免费 Webex 方案。智能状态。亮点：提供网络研讨会、活动及帮助中心。）

![阶段 1 实景（报告原图）：Google 搜索「webex」时排在自然结果首位的恶意赞助广告，冒用官方图标与 webex.com 显示域名诱导企业用户点击](../../assets/report_screenshots/p1_perm/www-threatdown-com-cd5cfe4a6f_428448af.png)

#### 阶段 2：滥用广告跟踪模板指纹分流并跳转高仿会议下载页

* **行为序列与强迫交互**：
  1. 在 Webex 恶意广告链中，广告表面严格满足最终着陆域名一致的平台规则，实则滥用 Google Ads 跟踪模板（Tracking Template）将点击先导向 Firebase 短链 `trixwe.page.link`，再重定向至攻击者控制的指纹分流站点 `monoo3at[.]com`。
  2. 分流站对访客环境进行校验：若识别为安全沙盒或研究人员，直接将其重定向至正版 `webex.com` 以维持广告长期存活；若判定为真实企业终端用户，则定向跳转至仿冒 Webex 的钓鱼下载站 `webexadvertisingoffer[.]com`。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露仿冒落地页完整页面文案。

#### 阶段 3：诱导用户运行超大容量 MSI 加载器或合法签名 RMM 安装包

* **行为序列与强迫交互**：
  1. **Webex 分支**：受害者在仿冒页面下载看似正常的 Webex 安装程序 `Installer90.2.msi`（由 `fugas[.]site` 下发）并双击运行。该 MSI 体积超出多数沙盒检测上限，最初在 VirusTotal 上保持零检出，从而绕过传统防病毒告警。
  2. **GoTo 分支**：企业员工双击运行伪装为商务日程邀请的下载程序，实际在主机上静默落地并启动带有合法数字签名的 GoTo Resolve 远程管理客户端，无需任何漏洞利用即可获得受信任执行权限。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段安装界面具体话术。

#### 阶段 4：二阶段解密载荷投放与双 RMM 持久化驻留控制

* **行为序列与强迫交互**：
  1. **BatLoader 投放 DanaBot（Webex 案）**：`Installer90.2.msi` 通过反沙盒环境校验后激活 `BatLoader`，从 C2 服务器 `updatecorporatenetworks[.]ru` 拉取加密二阶段载荷，在本地通过 OpenSSL 解密并释放执行 `DanaBot` 窃密/远控木马，为后续内网渗透或勒索部署窃取企业凭据。
  2. **GoTo Resolve 联动 ScreenConnect（GoTo 案）**：已落地的 GoTo Resolve 先向外联 IP 回连，随即拉取并部署第二套远控工具 ScreenConnect 及补丁管理工具 `WinGet`，并注册形如 `GoToResolve_<19位数字> starter` 的计划任务实现重启自启。借由较少触发下载告警的 GoTo Resolve 隐蔽拉起 ScreenConnect，攻击者在受害主机上建立双通道无人值守远程后门，持续外联恶意域名以待后续横向移动或出售初始访问权限。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **广告分流隐蔽机制**：利用合法广告平台的跟踪模板（Firebase `trixwe.page.link` → `monoo3at[.]com`）实施访客指纹分流，仅对真实终端暴露钓鱼下载站，延长恶意广告存活周期。
* **MSI 膨胀与打包对抗（BatLoader）**：`Installer90.2.msi` 体积刻意超过常见沙盒扫描阈值，解包后包含大量冗余目录与数百个文件库，结合环境感知与反沙盒校验，仅在目标环境下下载加密载荷并调用 OpenSSL 落地解密 `DanaBot`。
* **「以合法 RMM 拉起高监控 RMM」双通道驻留（GoTo / ScreenConnect）**：利用签名合法的 GoTo Resolve 作为初始入口与隐藏通道，规避安全产品对 ScreenConnect 直接下载的高频告警，同时复用 `WinGet` 混入正常补丁流量并借助 `GoToResolve_<19位数字> starter` 计划任务维持类「影子 IT」持久访问。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PSA: Ongoing Webex malvertising campaign drops BatLoader - Malwarebytes ThreatDown](https://www.threatdown.com/blog/ongoing-webex-malvertising-drops-batloader)
  * [Rogue RMMs: RMM Abuse Has a New GoTo - Blackpoint Cyber](https://blackpointcyber.com/threat-intelligence-and-research/rogue-rmm-goto-resolve-abuse)
