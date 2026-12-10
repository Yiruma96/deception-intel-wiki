# [事件] MALET与Katalina大规模macOS恶意软件实证揭示1628例osascript假系统设置弹窗与吊销证书xattr拆盾规律案

* **攻击类型**：高危权限诱导（原生脚本假系统弹窗诱骗口令、证书吊销滞后滥用与 Gatekeeper 隔离剥离）
* **活跃时间与地区**：2026年11月发布（`arXiv:2611.31949v1`，2026-11-24；涵盖跨年度在野样本至 2025 年公证记录）· 全球 macOS 样本实证基线（`89,255` 份独立 Mach-O 二进制，含 `44,804` 份恶意样本与 `44,457` 份零检出样本）· 统计发现 **`1,628` 份（`3.63%`）恶意样本调用 `osascript`** 实施诱骗与采集；CA 签名恶意样本中 **`28.4%`（`816` 份）使用随后被苹果吊销的证书**，857 张涉案吊销证书从签发到吊销平均历时 `161` 天（90 分位 `576` 天）；加壳样本仅占 `1.36%`（`610` 份，全部使用 UPX）。
* **涉事软件与样本**：
  * **主力诱骗与窃密家族**：`AMOS`（`13,950` 份，占恶意样本 `31.1%`）、`Banshee`（含 `85` 份被杀毒引擎误归为 AMOS 的独立样本簇）、`EvilQuest`（`12,532` 份，勒索软件）、`Nukesped`（`31` 份，占吊销证书子集 `3.8%`，与 Lazarus Group 关联）。
  * **滥用证书与标识**：TeamID `AGN79H7MTU`（“Ruth Hall”，证书存活 `721` 天后吊销）、`264HFWQH63` 与 `2C4CB2P247`（Nukesped 集群复用 TeamID）、`94KSDA266A`（“TMRG, Inc.”，存活 `4,367` 天、公开检出 `3,537` 天后方被吊销）、`3GUHMVK4XV`（“Alina Balaban”，携带有效 Apple 公证票据）、`J97GLQ5KW9`（“THOMAS BOULAY DUVAL”，证书序列号 `187aa9a8c296210c`，对应包名 `thomas.parfums` 与 C2 域 `franceparfumes.org`）。
  * **具名实证样本（MD5）**：AMOS 伪装弹窗样本 `09be60c161ed0404b730fd906b178635`、无签名诱导样本 `ee718b4b50d46a5c9fd5b94fc0b344d4`、公证窃密样本 `a8b54bc4b2d3723b11666fc5fe646cdb`、Banshee 代表样本 `a6cfd4597855fb766348731e081a4edb`、吊销证书样本 `7aa48149d86b3c756e2bbe618f12929c` / `e258a2d3addcc9e2f2218b83d7bf838a` / `b91729abc87fffbcc1be075ec57307e1`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装投递

* **行为序列与强迫交互**：
  1. 恶意软件伪装为破解版应用、工具安装程序或定向社工项目文件，通过 DMG、PKG、ZIP 或 `.app` 捆绑形态向 macOS 终端分发；随 Apple Silicon 普及，跨 `x86_64`（`60.3%`）与 `ARM64`（`33.4%`）的双架构编译亦被用来制造检出盲区（如同一应用仅因架构差异在 VirusTotal 上从 14 个引擎报毒变为 0 检出）。
  2. 攻击者利用苹果证书吊销机制的长尾延迟窗口持续签名分发恶意样本；部分窃密器样本（如 MD5 `a8b54bc4b2d3723b11666fc5fe646cdb`）甚至在首次出现于安全库前一个多月即通过自动化检测取得合法 Apple 公证票据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Gatekeeper 绕过与 `xattr` 隔离剥离

* **行为序列与强迫交互**：
  1. 对于占比高达 `93.0%` 的无签名样本，攻击者通过社工话术诱使受害者手动覆写 Gatekeeper 拦截提示完成初次执行；携带未及时吊销之 CA 签名或公证记录的样本则直接免警告运行。
  2. 一旦获得初次执行时机，以 AMOS 为代表的样本迅速将自身复制至隐藏路径，并调用 macOS 原生扩展属性管理工具 `xattr` 移除文件上的互联网下载隔离属性（`com.apple.quarantine`），使副本被系统视作本地可信创建文件，彻底消解后续 Gatekeeper 校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：MALET 全量 89,255 份 Mach-O 二进制跨年份 CPU 架构分布趋势（展示 x86_64 向 Apple Silicon ARM64 演进及跨架构分析需求）](../../../../assets/report_screenshots/p1_perm/arxiv-org-1bdc5a3bfd_24c04a74.png)

#### 阶段 3：`osascript` 假系统设置弹窗与密码回环校验

* **行为序列与强迫交互**：
  1. 落地后，高达 `1,628` 份恶意样本（集中于 `AMOS` 与 `Banshee` 等窃密家族）拉起系统原生开放脚本架构执行器 `osascript`（内联模式），在桌面环境伪造标准系统警告对话框。
  2. 弹窗以系统更新或访问系统偏好设置为由，要求受害者在掩码输入栏填入本机开机密码；后台随即调用 macOS 目录服务接口（Directory Services / `dscl`）核验口令有效性，若校验失败则自动重弹对话框形成强迫闭环，直至骗取正确凭据。
* **真实诱骗原话 / 界面文案**：

> **【osascript 内联伪造“系统偏好设置”授权密码弹窗（AMOS / Banshee 高频原话）】**
> * 弹窗标题：`"System Preferences"`（系统偏好设置）
> * 弹窗正文：`"MacOS wants to access System Preferences"`（macOS 想要访问系统偏好设置，挂载 `caution` 黄色警告图标与掩码密码输入栏）

#### 阶段 4：`LaunchAgent` 驻留与本地文件收割

* **行为序列与强迫交互**：
  1. 取得有效用户口令后，恶意进程在用户配置目录写入 `LaunchAgent` plist 实现跨重启自动启动，同时利用苹果部分涉案证书长达数百日乃至数年的未吊销窗口期持续更新变种与复用 TeamID。
  2. 除诱骗口令外，恶意脚本同步借助 `osascript` 与原生接口枚举桌面、文稿等常见目录，检索 `.wallet`、`.txt`、`.key` 等敏感文件及主流浏览器（Chrome/Edge/Firefox）凭据并加密外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **原生接口与抗检测特征统计**：
  * **Scripting & UI 欺骗**：`osascript` 作为 macOS 双用途工具被深度武器化，通过内联 AppleScript 对话框结合隐藏输入标志与目录服务验证 API 构建口令钓鱼循环；`Banshee` 簇逆向还确认其包含环境检测类（`AntiVM`）、地区规避方法（`isRussianLanguageInstalled`）与钱包/浏览器窃取方法（`collectWalletData`、`setChromePath`）。
  * **Gatekeeper 拆盾与低加壳特征**：恶意样本普遍依赖系统自带 `xattr` 剥离隔离标记配合 `LaunchAgent` 驻留；与 Windows 不同，仅 `1.36%` 恶意样本使用常规加壳器（且全部为 UPX），大量样本直接以明文或跨架构变体对抗签名引擎，导致 `185` 份结构相同恶意样本在多达 `77.2%` 的案例中出现引擎检出不一致。
* **高层次战术映射与端侧缓解**：
  * 核心手法对应凭据访问（Credential Access）、持久化（Persistence）与防御规避（Defense Evasion）。
  * **端侧防御建议**：针对非管理进程通过 `osascript` 唤起带隐藏输入域且标题仿冒 `System Preferences` / `System Settings` 的对话框实施硬拦截；严密监控非特权进程调用 `xattr` 清除 `com.apple.quarantine` 属性与向 `LaunchAgents` 写入持久化配置的行为；将 TeamID 关联聚类与结构哈希纳入签名后置复检。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MALET & Katalina: A Large-Scale Dataset and Static Analysis of macOS Malware (1,628 osascript Samples & xattr Bypass) - arXiv](https://arxiv.org/html/2611.31949)
