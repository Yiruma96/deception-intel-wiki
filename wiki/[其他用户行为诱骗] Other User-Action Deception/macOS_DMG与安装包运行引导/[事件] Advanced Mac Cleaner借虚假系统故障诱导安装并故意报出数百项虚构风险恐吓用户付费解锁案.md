# [事件] Advanced Mac Cleaner借虚假系统故障诱导安装并故意报出数百项虚构风险恐吓用户付费解锁案

* **攻击类型**：高危权限诱导 / 恐吓式系统清理流氓软件（Scareware / Potentially Unwanted Program, PUP）
* **活跃时间与地区**：2018 年 5 月被 Malwarebytes 专题披露并持续活跃于全球 macOS 终端；关联在野伪装磁盘清理 DMG 实样（`FakeCleaner-MagicDisk`）于 2026 年 11 月 10 日（归档记录）在 MalwareBazaar 捕获，文件体积 `6,633,192` 字节（约 6.63 MB）
* **涉事软件与样本**：
  * **涉事软件**：`Advanced Mac Cleaner`（Malwarebytes 检出名 `PUP.Advanced Mac Cleaner`）
  * **关联在野 macOS DMG 实样**：`Magic Disk Cleaner 5.0.2.dmg`（归属家族 `FakeCleaner-MagicDisk`），SHA-256 `9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeCleaner-MagicDisk_9333beaf8398_9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeCleaner-MagicDisk_9333beaf83988db3.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以“系统优化/磁盘清理”假象诱骗下载安装

* **行为序列与强迫交互**：
  1. 依据 Malwarebytes 威胁分析，此类所谓“系统优化工具”（`PUP.Advanced Mac Cleaner`）通常是在虚假借口（false pretences）下由用户自行下载并安装至 macOS 终端的（常见途径包括网页虚假系统告警或与其他安装包捆绑诱导）。
  2. **关联本地 DMG 实样（`9333beaf8398`）**：以带明确版本号的专业化工具命名（`Magic Disk Cleaner 5.0.2.dmg`）封装为约 6.63 MB 磁盘映像分发，利用 Mac 用户清理磁盘存储空间的日常刚需降低戒心并诱导挂载打开。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Malwarebytes 对 PUP.Advanced Mac Cleaner 披露）】**
> * 安装诱导阶段以虚假借口（`"under false pretences"`）将程序包装为正规 macOS“系统优化器（system optimizer）”诱使用户自行完成安装。

#### 阶段 2：后台驻留与全盘扫描诱导

* **行为序列与强迫交互**：
  1. 安装完成后，Advanced Mac Cleaner 在 macOS 上启动系统扫描流程，向用户展示类似专业诊断仪表盘的扫描界面，并据此索取系统级扫描与清理所需的高敏感文件访问/执行权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面逐字话术。

#### 阶段 3：故意制造误报（Intentional False Positives）制造系统危急恐慌

* **行为序列与强迫交互**：
  1. 扫描结束后，程序**故意使用蓄意误报（intentional false positives）**手法，将设备上的正常系统状态或常规文件渲染为严重的系统问题与威胁数量，使 Mac 用户确信自己的电脑正面临严重故障。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Malwarebytes 对 PUP.Advanced Mac Cleaner 披露）】**
> * 这类所谓“系统优化器”利用蓄意误报（`"intentional false positives"`）向 Mac 用户声称其系统存在严重问题（`"convince users that their systems have problems"`）。

#### 阶段 4：以“清除问题”为名诱导付费购买软件

* **行为序列与强迫交互**：
  1. 当被恐吓的用户试图清理扫描结果中显示的“问题”时，Advanced Mac Cleaner 随即向用户推销并要求付费购买其软件授权，声称唯有购买后方可清除前述虚假报出的系统问题。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Malwarebytes 对 PUP.Advanced Mac Cleaner 披露）】**
> * 在制造恐慌后，软件向用户推销付费版本，宣称购买该软件即可清除这些扫描出的问题（`"try to sell you their software, claiming it will remove these problems"`）。

---

### 真实样本静态逆向与代码对抗特征

* **本地关联 macOS DMG 实样（`9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b`）容器级字节实证**：
  * 本地落盘 DMG 实体大小为 `6,633,192` 字节，SHA-256 经校验与档案一致。
  * 文件头魔数（magic）为 `62 76 78 6e`（UDIF 压缩块），内部采用 **LZFSE** 压缩块（`unsupported_compression: ['0x2', '0x80000007', '0xffffffff']`），导致通用离线解包器无法直接提取内部 `.app` 文件系统镜像（`decompressed_bytes=0`、`plists`、`scripts`、`inner_machos` 与 `dmg_strings` 均为空）。
  * **静态边界说明**：受限于 LZFSE 压缩块封装，该实样的内层 Mach-O 符号表、代码签名状态及应用内弹窗逐字字符串无法在无 macOS `hdiutil` 挂载环境下纯静态还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PUP.Advanced Mac Cleaner Malwarebytes Threat Analysis](https://www.malwarebytes.com/blog/detections/pup-advanced-mac-cleaner)
* **真实下载样本**：
  * MalwareBazaar 在野样本（`FakeCleaner-MagicDisk` / `Magic Disk Cleaner 5.0.2.dmg`）：SHA-256 `9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b` · 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeCleaner-MagicDisk_9333beaf8398_9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip` · 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeCleaner-MagicDisk_9333beaf83988db3.dmg`
