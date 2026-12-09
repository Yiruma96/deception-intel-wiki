# [事件] ShadowVault弹出高仿macOS系统密码框窃取钥匙串与加密钱包

* **攻击类型**：密码框诱导 / macOS 暗网窃密木马（Info-Stealer）地下悬赏研发与跨平台窃密宣传事件
* **活跃时间与地区**：2023 年 7 月至 8 月（Guardz 于 2023-07/08 披露暗网发现，Objective-See 于 2023 年度报告收录复核） · 全球 macOS 用户 · Guardz 在暗网 XSS 论坛捕获其开发悬赏帖（开价 50,000 美元招募 macOS 窃密器开发者）及成品广告页；但 Objective-See 2023 年度综述明确指出，截至其发布时该家族实样尚未在野捕获或经安全研究人员逆向剖析
* **涉事软件与样本**：恶意家族名称 `ShadowVault`（暗网广告标题 `ShadowVault - macOS Stealer | Your innovative tool in the world of cyberspace`，同批披露关联售卖名称含 `hVNC`）；交易与研发出处为俄语地下 `XSS` 论坛（板块 `[Virology] - malware, exploits, bundles, AZ, crypts`）；宣称窃取目标涵盖浏览器登录凭据与 ID、系统密码、财务数据、个人身份信息（PII）及加密货币钱包数据；原始报告未披露具体安装包名、签名证书、C2 地址或 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：暗网地下论坛悬赏定制与窃密工具商业化推广

* **行为序列与强迫交互**：
  1. 威胁行为者在暗网 XSS 论坛 `[Virology]` 板块发布标题为 `Stiller on MAC` 的悬赏帖，出价 50,000 美元招募开发者编写面向 macOS（帖子隐语称为 `poppy`，Windows 隐语称为 `wines`）的窃密木马，并要求提供后续技术支持。
  2. 悬赏帖明确提出功能基线须达到常规 Windows 窃密器水平，且重点强调必须解决浏览器下载文件时的 Chrome 安全告警拦截问题（`"Must be resolved with the chrome alert when checking out the file."`），以确保受害者下载阶段不被拦截。
  3. 随后 Guardz 网络情报研究团队（CIR）在暗网监测中捕获 `ShadowVault` 的正式宣传页（伪装成类似 GitHub 代码发布样式的广告图及其技术特性总览），公开宣称具备加密外传选项、密码窃取及加密货币钱包窃取能力，并在地下社区面向买家推广售卖。
* **真实诱骗原话 / 界面文案**：

> **【暗网 XSS 论坛研发悬赏帖原话（Guardz 报告 Figure 12）】**
> * `"Stiller on MAC"`（帖子标题：“MAC 窃密器”）
> * `"I will pay the encoder $50k for writing a stealer for poppy, with further technical support, for my TK. The specification will be the minimum required for normal operation .. at the level of a conventional stiller for wines. Must be resolved with the chrome alert when checking out the file."`（“我将向编写 macOS 窃密器并配合后续技术支持的开发者支付 5 万美元。功能规格需满足正常运行的最基本要求……达到常规 Windows 窃密器的水平。必须解决用户在检出/下载文件时的 Chrome 安全告警问题。”）
>
> **【暗网售卖广告页标题原话（Guardz 报告 Figure 10）】**
> * `"ShadowVault - macOS Stealer | Your innovative tool in the world of cyberspace"`（“ShadowVault - macOS 窃密器 | 您在网络空间中的创新工具”）

![阶段 1 实景（报告原图）：Guardz 披露的暗网 XSS 论坛贴文截图，显示威胁行为者开价 5 万美元悬赏可绕过 Chrome 下载告警的 macOS 窃密器](../../../../assets/report_screenshots/p2_cred/guardz-com-913f5bb34a_219e43b7.png)

#### 阶段 2：规避下载拦截与端侧执行边界（信源核验说明）

* **行为序列与强迫交互**：
  1. 依据悬赏帖设定，该类 macOS 窃密器的投递环节重点针对浏览器下载校验环节（即试图规避 Chrome 拦截告警），但 Guardz 报告未披露具体诱导下载的网页文案或伪装应用样本。
  2. Objective-See 在《The Mac Malware of 2023》年度报告中针对 Guardz 披露的 `hVNC` 与 `ShadowVault` 作出专项核验说明：截至报告发布时，这两款仅现身于暗网售卖帖的样本**尚未在野实际观测到，也未经过安全研究人员的实样逆向分析**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段在野投递话术或具体诱导文案。

#### 阶段 3：后台静默运行与敏感凭据/钱包采集（暗网功能宣称）

* **行为序列与强迫交互**：
  1. 根据 Guardz 对 `ShadowVault` 暗网技术概览广告的披露，该程序被设计为在受感染的 macOS 设备后台静默运行（`"silently works in the background of compromised macOS devices"`）。
  2. 其核心采集目标涵盖登录凭据（Login IDs & Credentials）、密码、个人身份信息（PII）、财务数据以及加密货币钱包数据；需说明的是，Guardz 与 Objective-See 均未公开该样本任何实测截图、弹窗脚本（如 `osascript` 文案）或具体的端内强迫交互弹窗原话。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互弹窗或界面话术。

#### 阶段 4：加密外泄与业务/资产收割（暗网功能宣称）

* **行为序列与强迫交互**：
  1. 依据 Guardz 捕获的技术特性界面，ShadowVault 广告中标榜支持对窃取的密码、加密货币钱包及敏感数据执行加密外传（`"encryption options, password and crypto wallet exfiltration"`）。
  2. 若成功落地执行，窃取的登录 ID、财务数据、PII 与钱包资产可用于后续接管企业系统账号、盗刷资金或侵害个人隐私；但如 Objective-See 所指出，在缺乏在野样本实证的情况下，其实际传播规模与真实代码实现尚无法由公开报告独立证实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ShadowVault Malware: Protect Your macOS Devices - Guardz](https://guardz.com/blog/guardz-uncovers-a-new-threat-targeting-macos-shadowvault)
  * [The Mac Malware of 2023 - Objective-See](https://objective-see.org/blog/blog_0x77.html)
