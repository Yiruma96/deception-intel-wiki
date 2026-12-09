# [事件] EURECOM基于28380枚macOS恶意样本实证研究Gatekeeper非公证诱骗放行与Launch Item持久化检测特征

* **攻击类型**：macOS 恶意软件分发与持久化实证研究（Gatekeeper 非公证程序社工绕过放行、`.dmg`/`.zip` 归档投递、Launch Item / Login Item 持久化与越权 Entitlements/系统 API 滥用）
* **活跃时间与地区**：论文于 2026-06-02 发布（`arXiv:2606.03218v1 [cs.CR]`，EURECOM / SAP / GenDigital 研究团队 Biagio Montaruli、Andrea Oliveri、Savino Dambra、Davide Balzarotti；核心样本采自 2023-07-01 至 2023-11-13，另有 2024-09 至 2024-11 真实在野验证集与 2024-12-02 证书过期校验基线） · 欧洲与北美（论文援引 macOS 已覆盖 76% 的美国大型企业终端，预计 2030 年成为企业终端主导系统，2023 年披露 17 个 macOS 零日漏洞） · 实证数据集总规模 **41,129 枚** Mach-O 可执行文件（含 **29,716 枚恶意样本** 与 **11,413 枚良性样本**，其中主恶意集 28,380 枚来自 VirusTotal ≥5 引擎检出，其余来自 VirusShare 2,910 枚、Objective-See 180 枚、Virus Samples Team 103 枚、MalwareBazaar 90 枚），外加 **9,000 枚**（4,500 良性 + 4,500 恶意）时间后移真实测试集
* **涉事软件与样本**：涵盖 Mach-O `x86-64`、`arm64` 及 `fat`（Universal）多架构可执行文件；主数据集占比 ≥1% 的八大恶意家族依次为 `bundlore`（9,484 枚，33.84%）、`adload`（7,131 枚，25.44%）、`pirrit`（2,934 枚，10.47%）、`jailbreak`（582 枚，2.08%）、`evilquest`（464 枚，1.66%）、`lador`（454 枚，1.62%）、`genieo`（438 枚，1.56%）、`stealer`（415 枚，1.48%）；文内还分析 `Kitm`、`NetWire`、`WindTail`（登录项持久化），`AppleJeus`、`DazzleSpy`、`EvilQuest`（启动项 `.plist` 持久化），以及 `oRat`、`IPStorm`、`ZuRu`、`Coldroot`、`OceanLotus`（UPX 加壳混淆）；公开数据集仓库 `https://github.com/eurecom-s3/macos-malware-dataset`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：企业高普及环境下的归档载荷投递与多架构适配

* **行为序列与强迫交互**：
  1. 鉴于 macOS 已进入 76% 的美国大型企业终端，攻击者通过 `.dmg` 磁盘映像或 `.zip` 压缩包格式向终端投递包含恶意 Mach-O 主可执行文件的应用程序包（App Bundle）或独立二进制。
  2. 随着 Apple Silicon 普及，恶意软件作者除继续主攻 `x86-64`（主数据集占 92%，即 27,339 枚）外，已显著转向原生 `arm64` 与兼顾多 CPU 架构的 `fat` 通用二进制——在 2024 年 9–11 月新鲜样本集中，恶意样本的 `arm64` 占比由 6% 升至 16%（715 枚），`fat` 占比由 2% 升至 15%（695 枚）。
  3. 仅约 6% 的 VirusTotal 恶意 Mach-O 样本保留指向所属 App Bundle 的元数据，恶意二进制常依赖包外脚本或动态库协同执行，以加大静态与动态分析难度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：社工诱骗用户手动覆盖 Gatekeeper 默认拦截（放行未公证应用）

* **行为序列与强迫交互**：
  1. macOS 原生安全链由代码签名（Developer ID 证书）、Apple 公证（Notarization，针对整个 App Bundle 扫描并装订公证票据）与 Gatekeeper 共同构成；默认情况下，Gatekeeper 仅允许经过有效 Developer ID 签名、通过 Apple 公证且未遭篡改的应用执行。
  2. 实证统计显示，**83.44%** 的恶意样本根本不包含任何证书链（`nocert`，良性样本仅 14.65%），仅有 **2.87%** 的恶意样本持有经 Apple 根证书验证且未过期/未吊销的完整有效证书链（良性样本达 65.17%），另有 4.32% 恶意样本证书已被吊销、5.66% 过期且未经 Apple 验证。
  3. 由于未公证程序默认会被 Gatekeeper 拦截，攻击者必须依赖社工欺骗手段诱导受害者主动覆盖系统拦截策略（voluntarily allow any non-notarized app to run），手动放行未公证或无有效签名的恶意程序运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（论文以机制实证为主，仅指出恶意软件制作者会欺骗用户主动允许未公证应用运行）。

#### 阶段 3：伪装更新器与后台服务写入 Login Item / Launch Item 建立持久化

* **行为序列与强迫交互**：
  1. 恶意载荷获准执行后，常仿冒软件更新器（software updaters）、后台进程或系统守护进程，利用 macOS 两大原生自启机制建立跨重启持久化。
  2. **登录项（Login Items）**：针对 `Kitm`、`NetWire`、`WindTail` 等家族，调用系统 API 将应用注册为随用户登录在桌面会话权限下自动启动（全样本中恶意登录项共 311 枚，其中 262 枚集中于 `x86-64`）。
  3. **启动项（Launch Items）**：针对 `AppleJeus`、`DazzleSpy`、`EvilQuest` 等家族，在运行时动态向 `/Library/LaunchAgents`、`/LaunchAgents`（用户级代理）或 `/Library/LaunchDaemons`（开机前以 `root` 权限运行的无交互守护进程）写入属性列表（`.plist`）文件并设置 `<key>RunAtLoad</key>` 为 `true`。实证数据显示启动项明显倾向恶意用途：**588 枚**恶意样本使用启动项持久化，而良性样本仅 41 枚。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统命令执行、钥匙串窃密与加壳对抗

* **行为序列与强迫交互**：
  1. 与良性应用大量调用 `AppKit` 和标准 `Kernel` 高层界面接口不同，恶意样本高频调用 `CoreFoundation` 与 `Security` 框架底层 API。
  2. 实证对比表明，**33.78%** 的恶意样本导入 `system` API 直接执行系统命令（良性样本仅 1.02%），并广泛使用 `SecItemExport`（访问系统钥匙串 Keychain 窃取凭据）与 `SecEncryptTransformCreate`（执行加密操作）。
  3. 部分样本（如 `EvilQuest`、`oRat`、`IPStorm`、`ZuRu`、`Coldroot`、`OceanLotus`）还会采用 UPX 加壳或高熵分段（主数据集约 14% 即 4,069 枚恶意样本疑似加壳）以及隐藏内嵌 `.plist` 的混淆方式逃避传统静态特征提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 静态结构与平台过滤指标**：
  * 论文构建了 **4,578 维**静态特征向量（含 **62 个** macOS 领域专属特征），基于 `LIEF` 解析 Mach-O 头部（32 字节）、Load Commands（重点解析 `LC_BUILD_VERSION` 剔除 iOS/WatchOS 二进制，统计 50 类常见加载命令及 Code Signature 命令）、常见段（`__TEXT`、`__DATA`、`__PAGEZERO`、`__OBJC`、`__IMPORT`、`__LINKEDIT`）及节（`__text`、`__data`、`__bss`、`__dylb`、`__cstring`、`__const`、`__la_symbol_ptr`、`__literal4`、`__literal8`、`__jump_table`、`__pointers`）。
  * **加壳特征**：检测 UPX 相关节名（`__XHDR`、`UPX_DATA`、`upxTEXT`）或超过 20% 的段呈现高熵数据（熵值 $> 7$）；主集检测到 4,069 枚疑似加壳恶意样本（其中 3,917 枚含高熵段 `x86-64` 二进制，21 枚含可疑节名）。
* **持久化与权限逆向信号（关键 API、Plist 与 Entitlements）**：
  * **Login Items 关键 API**：`LSSharedFileListCreate`、`LSSharedFileListInsertItemURL`、`SMLoginItemSetEnabled`、`registerAndReturnError`。
  * **Launch Items 关键路径与字段**：运行时向 `/Library/LaunchAgents`、`/LaunchAgents`、`/Library/LaunchDaemons` 写入包含 `<key>RunAtLoad</key>` 且设为 `true` 的 `.plist` 文件（部分家族如 `EvilQuest` 会混淆隐藏内嵌 `.plist` 字符串）。
  * **证书链 5 维状态特征**：`cert_present`（是否存在证书链）、是否过期（以 2024-12-02 为基准）、是否自签名、是否吊销、`cert_validated`（根证书是否由 Apple Root CA 签发）。在 `multi-arch` 与 `fat` 模型中，`cert_validated` 与 `cert_present` 位列 XGBoost 总增益最重要特征前茅。
  * **Entitlements 分布反差**：评估 55 项权限键值后发现，良性样本在 Hardened Runtime 安全权限上占比远高于恶意样本——如 `allow-jit` 在主集良性样本占 **32.6%**（`arm64` 良性高达 99.13%，但在 2024 年末新集已漂移降至 5%）而恶意样本仅 **1.8%**；`allow-unsigned-executable-memory` 良性占 **32.3%** 而恶意仅 **1.1%**。
  * **实证检测收益**：结合上述 62 维领域特征的 XGBoost 检测器在 1% FPR 下于主数据集达到 **98.50% TPR**（较现有最佳静态/字节方案平均提升 16.56%），在 2024 年 9–11 月新鲜在野集上达到 **99.50% TPR**（较现有 SOTA 提升 **50.03%**；对带签名恶意样本检出率达 96.25%，若剔除 macOS 领域特征则检出率平均暴跌 **15.92%**）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Role of Domain-Specific Features in Malware Detection: A macOS Case Study - arXiv:2606.03218](https://arxiv.org/pdf/2606.03218)
