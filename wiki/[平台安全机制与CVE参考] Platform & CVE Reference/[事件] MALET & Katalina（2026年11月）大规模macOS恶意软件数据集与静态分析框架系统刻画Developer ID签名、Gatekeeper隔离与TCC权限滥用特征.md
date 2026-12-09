# [事件] MALET & Katalina（2026年11月）大规模macOS恶意软件数据集与静态分析框架系统刻画Developer ID签名、Gatekeeper隔离与TCC权限滥用特征

* **攻击类型**：高危权限诱导（macOS 代码签名信任链滥用、Gatekeeper 隔离绕过与用户态凭证窃取）
* **活跃时间与地区**：2026年11月发布（预印本日期 2026-11-24；覆盖横跨十余年的在野采集样本至 2025–2026 年）· 全球 macOS 生态 · 构建 `89,255` 个去重 Mach-O 二进制样本集（恶意 `44,804` 份、VirusTotal 零检出未检出集 `44,457` 份，其中高置信度良性 `25,835` 份）；揭示 `93.0%`（`41,655` 份）恶意样本无签名、`28.4%`（`816` 份）CA 签名恶意样本证书已被吊销、`1,628` 份样本滥用 `osascript`、提取出 `3,290` 种独立 Entitlements（其中 `65` 种仅出现于恶意样本）。
* **涉事软件与样本**：
  * **核心家族与分类（AVClass2 标注 17 类、212 个家族）**：窃密器占恶意样本 `32.8%`（`14,712` 份，代表家族 `AMOS` `13,950` 份及被误标为 AMOS 的 `Banshee` 簇 `85` 份）、勒索软件占 `29.5%`（`13,204` 份，如 `EvilQuest` `12,532` 份、`KeRanger` `652` 份）、后门占 `14.5%`（`6,477` 份，如 `Flashback`、`Nukesped` `31` 份）、灰件占 `7.8%`（如 `Adload`）、矿工占 `7.1%`（`3,200` 份）。
  * **滥用身份与签名特征**：假冒招聘或软件分发伪装样本（如冒充 Google 招聘者分发的 `thomas.parfums`，关联 C2 域 `franceparfumes.org`、TeamID `J97GLQ5KW9`、证书序列号 `187aa9a8c296210c`）；盗用或被吊销证书代表 TeamID `AGN79H7MTU`（“Ruth Hall”，Lazarus 关联）、`264HFWQH63`、`2C4CB2P247`、`94KSDA266A`（“TMRG, Inc.”）、`3GUHMVK4XV`（“Alina Balaban”，曾通过 Apple 公证）。
  * **核心研究产物与关键样本（MD5）**：数据集 `MALET`（Zenodo 17877273）、开源静态分析工具 `Katalina`（Go 语言实现）；文中具名分析样本包括 AMOS/窃密样本 `09be60c161ed0404b730fd906b178635`、`ee718b4b50d46a5c9fd5b94fc0b344d4`、`a8b54bc4b2d3723b11666fc5fe646cdb`（CDHash `be2ae0a004f0a8803a5b576855697bed2df3b91f`），Banshee 样本 `a6cfd4597855fb766348731e081a4edb`，Lazarus 关联样本 `b91729abc87fffbcc1be075ec57307e1`，以及跨架构检出分裂样本 `7f49e4d8d658c0b2535b0f605f0711ea`（ARM64，14 引擎检出）与 `fcf35ef387f9175cbd1806e5ff718529`（x86_64，0 检出）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者针对企业与个人 Mac 用户对平台原生安全性的信任盲区，通过伪装破解应用、伪造安装器或定向社工（如冒充 Google 招聘人员诱导应聘者运行带有合法商业应用外观的 `thomas.parfums` 工程）投递 DMG、PKG、ZIP 或应用程序包（`.app`）。
  2. 为规避人工审查与平台拦截，部分恶意家族（如 AMOS 与 Nukesped 关联样本）在分发前盗用或申请有效 Developer ID 证书签名，甚至预先提交并骗取 Apple 自动化公证（Notarization）票据；多架构 Universal 二进制与跨架构构建还导致同一恶意逻辑在 x86_64 与 ARM64 间出现杀毒引擎漏报差异。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导进入与绕过 Gatekeeper 检查

* **行为序列与强迫交互**：
  1. 对于占 MALET 恶意集 `93.0%` 的无签名二进制，攻击者依赖社会工程学诱导用户在 Gatekeeper 拦截提示后手动放行执行；而携带有效 CA 签名或公证票据的恶意程序（如在 2025 年 7 月获得公证、直到 8 月才首次上库并被吊销的窃密样本）则可平滑跳过常规弹窗警告。
  2. 初次运行后，以 AMOS 为代表的样本将自身复制到隐藏目录并调用系统 `xattr` 工具剥离下载文件的扩展隔离属性（quarantine flag），使系统将其视为本地安全创建文件，从而彻底绕过后续 Gatekeeper 校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内假弹窗诱导与权限滥用

* **行为序列与强迫交互**：
  1. 不同于 Windows/Linux 恶意软件直接读取内存凭证的做法，macOS 窃密器大量借助原生脚本接口 `osascript`（共计 `1,628` 份样本，占恶意集 `3.63%`）弹出高仿系统设置身份验证对话框，谎称系统偏好设置更新需要密码授权。
  2. 恶意程序后台接入 macOS 目录服务（Directory Services / `dscl`）实时校验用户输入口令的真伪；若密码错误则循环重弹伪造框，强迫受害者输入真实开机管理员口令。
  3. 同步滥用静态绑定于代码签名中的高危 Entitlements 能力（如允许调试器附加与代码注入的 `com.apple.security.get-task-allow` 在恶意样本中占比 `3.2%`，显著高于未检出集的 `1.3%`；恶意样本平均仅携带 `1.6` 项高危权限却精准指向隐私、绕沙箱与系统级访问），并结合诸如利用 `storagekitd` 绕过 SIP（`CVE-2024-44243`）及利用 `FileProvider` 绕过 TCC 访问控制等机制突破系统纵深防御。
* **真实诱骗原话 / 界面文案**：

> **【AppleScript 伪造“系统偏好设置”口令采集弹窗（AMOS / Banshee 典型界面文案）】**
> * 弹窗标题：`"System Preferences"`（系统偏好设置）
> * 提示正文：`"MacOS wants to access System Preferences"`（macOS 想要访问系统偏好设置，配系统警告图标与掩码密码输入框）

#### 阶段 4：持久化驻留与敏感资产收割

* **行为序列与强迫交互**：
  1. 验证捕获明文口令并解锁钥匙串与特权上下文后，恶意样本向用户级 `LaunchAgents` 写入持久化启动项，确保系统重启后自动恢复执行。
  2. 脚本与原生逻辑自动化扫描常见目录，批量收割浏览器凭据（Chrome/Edge/Firefox）、加密钱包（`.wallet`）、私钥（`.key`）及文本秘密（`.txt`）并回传 C2。
  3. 研究同时揭示证书吊销与病毒库同步存在显著滞后：吊销平均耗时 `161` 天（90 分位达 `576` 天），个别关联 DPRK 的证书（TeamID `AGN79H7MTU`）在公开发布后逾 `15` 个月才获首报并吊销，极端案例（`94KSDA266A`）甚至在公开检出后继续有效达 `9.7` 年。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构解析与多维静态指纹架构（Katalina）**：
  * 从通用二进制与压缩容器（DMG/PKG/ZIP）中依据 `Info.plist` 的 `CFBundleExecutable` 定位主执行体，解析段/节布局、动态库依赖（`LC_LOAD_DYLIB`）、CMS 签名块内嵌 XML/DER 权限声明（Entitlements）以及 OCSP 证书吊销状态。
  * 基于 `LC_UUID`、外部与全量符号哈希及 Objective-C/Swift 类与方法名哈希（`ObjcClassHash` / `ObjcMethodHash`）构建跨架构稳定结构指纹，识别出 `145` 个跨检出状态的代码复用簇（含 `2,890` 份零检出与 `247` 份已知恶意样本），并揭示传统静态规则易将独立家族 `Banshee`（含 `AntiVM`、`Wallets`、`isRussianLanguageInstalled` 等类方法）误归类为 `AMOS`。
* **高层次对抗特征与端侧缓解**：
  * 行为集中体现于权限提升与凭据访问（Credential Access）、持久化（Persistence）与防御规避（Defense Evasion）。
  * **防御要点**：端侧安全代理应联合检查签名证书 TeamID 声誉与实时 OCSP 状态、拦截非可信进程调用 `xattr` 抹除隔离标记以及 `osascript` 唤起带隐藏输入域的伪造系统弹窗，并利用高危 Entitlements 稀疏高权组合与跨架构结构哈希提升前瞻拦截率。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MALET & Katalina: A Large-Scale Dataset and Static Analysis of macOS Malware - ResearchGate](https://www.researchgate.net/publication/418317015_MALET_Katalina_A_Large-Scale_Dataset_and_Static_Analysis_of_macOS_Malware)
