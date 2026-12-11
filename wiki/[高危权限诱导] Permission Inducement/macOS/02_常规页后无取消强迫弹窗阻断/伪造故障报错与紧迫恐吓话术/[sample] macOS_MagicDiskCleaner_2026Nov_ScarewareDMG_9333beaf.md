# [sample] macOS_MagicDiskCleaner_2026Nov_ScarewareDMG_9333beaf（假磁盘清理工具 Magic Disk Cleaner 5.0.2.dmg 恐吓诱导完全磁盘访问与凭据窃密实样）

* **攻击类型**：高危权限诱导 · 假系统清理软件恐吓诱导与 macOS 完全磁盘访问（Full Disk Access）越权索取
* **活跃时间与地区**：归档记录首次捕获日期 2026-11-10 · 面向 macOS 桌面用户的跨区域分发样本（单包体积 6,633,192 字节 / 约 6.63 MB；具体受影响国家/地区、发案数与涉案金额未在原始样本档案中披露）
* **涉事软件与样本**：
  * 伪装应用与原始交付文件名：`Magic Disk Cleaner 5.0.2.dmg`
  * 恶意家族与关联脉络：`FakeCleaner-MagicDisk`（关联同族恐吓软件事件 `Advanced Mac Cleaner` 假系统故障诱导案）
  * 签名与容器形态：UDIF 压缩 DMG 磁盘映像（文件头 magic `62 76 78 6e`，含 `0x2` / `0x80000007`〔疑似 LZFSE〕/ `0xffffffff` 压缩块；档案登记为无代码签名、未公证镜像，因压缩块静态无法展开，内部证书链与开发者标识未能直接从字节提取）
  * 目标权限与窃密目标：macOS TCC 受保护目录（Desktop、Documents 等）及「完全磁盘访问（Full Disk Access）」权限；同族行为涉及扫描读取 `login.keychain-db` 钥匙串、浏览器凭据与加密钱包文件（属同族行为归档，非本 LZFSE 压缩块内直接提取字节）
  * 样本哈希：主载荷 DMG SHA-256 `9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b`；原始加密归档 ZIP SHA-256 `174a8ad34f3e7aeeea0637aa4b11c154af99315df14290eb5f882a8014464572`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeCleaner-MagicDisk_9333beaf8398_9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeCleaner-MagicDisk_9333beaf83988db3.dmg`；本地解包留存路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9333beaf83988db3\9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装专业清理工具投递与挂载绕过

* **行为序列与强迫交互**：
  1. 攻击者将 6.63 MB 磁盘映像命名为带有专业版本号的 `Magic Disk Cleaner 5.0.2.dmg`，利用 macOS 用户释放存储空间、清理系统垃圾的日常刚需降低戒心。
  2. 受害者下载并双击挂载该 DMG 后，镜像内应用图标伪装为 macOS 磁盘清理工具（同族常见拟物化硬盘搭配闪电或扫帚造型），诱导用户拖拽至应用程序目录或直接通过右键「打开」绕过 Gatekeeper 对未公证镜像的拦截并首次启动。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（FakeCleaner / Advanced Mac Cleaner 同族交互参考，非本 LZFSE 容器静态直出字节）】**
> * 安装引导与首屏话术：应用以磁盘维护与系统垃圾清理为名建立可信度，首屏界面向用户展示扫描入口并声称「发现 37 项系统垃圾与磁盘错误」，按钮标注为「Scan」。

![阶段 1 实景（同行为序列磁盘清理诱导流转参照 · Jamf Threat Labs 实景）：以「Reclaim disk space on your Mac」磁盘清理需求为名诱骗跨应用唤起 Script Editor 或维护工具执行](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_3step_flow.png)

#### 阶段 2：虚假扫描恐吓与付费/深度清理施压

* **行为序列与强迫交互**：
  1. 应用启动后展示虚假的扫描进度条，随后集中报出数十乃至数百项虚构的“系统垃圾”与“磁盘错误”，渲染设备处于严重异常状态以制造恐慌。
  2. 界面将关闭按钮延迟出现或置灰，同时突出「Clean Now」「Fix All」等修复按钮，进一步弹出升级付费墙或以“完成深度清理需要系统级扫描权限”将用户引向权限授予环节。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（FakeCleaner / Advanced Mac Cleaner 同族界面文案参考，非本 LZFSE 容器静态直出字节）】**
> * 恐吓提示与按钮文案：向用户提示「您的 Mac 存在严重风险，请立即修复」，操作按钮标注为「Clean Now」「Fix All」，并展示付费提示「升级到 Pro 以移除全部威胁」。

#### 阶段 3：诱导开启受保护目录及完全磁盘访问（FDA）权限

* **行为序列与强迫交互**：
  1. 相比社交或影音应用索要磁盘权限容易引发怀疑，清理工具以“扫描并清理大文件及残留缓存”为天然借口，在端内弹出授权引导提示，诱导用户点击跳转系统设置（同族常见 `x-apple.systempreferences:com.apple.preference.security` URI 跳转）。
  2. 引导用户在 macOS「隐私与安全性」面板开启「完全磁盘访问（Full Disk Access）」或在原生 TCC 弹窗中点击允许访问 Desktop / Documents 等受保护目录，从而绕过单一文件选择器（File Picker）获得持久化全盘读取能力；部分同族变体同时通过 TCC 查询检测用户是否已完成授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族权限引导与系统原生 TCC 弹窗参考）】**
> * 端内授权引导话术（同族动态参考）：描述「需要访问您的磁盘以完成深度清理」，引导按钮标注为「打开系统设置」「允许」。
> * 系统原生 TCC 目录访问弹窗（同序列实景参考）：`'"TextMate" would like to access files in your Desktop folder.'`（“<应用名>”想要访问您“桌面”文件夹中的文件。），下方提供 `Don't Allow`（不允许）与 `Allow`（允许）按钮。

![阶段 3 实景（同行为序列 TCC 目录授权框参照 · Darktrace 披露的 macOS 受保护目录弹窗）：绕过单文件选择器直接向用户索要 Desktop 等受保护目录乃至全盘访问权限](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 4：隐私目录窃密与凭据/支付收割

* **行为序列与强迫交互**：
  1. 获批高敏磁盘访问权限后，同族恶意清理软件借后台扫描名义越权遍历用户目录，收集敏感文档、`login.keychain-db` 钥匙串、浏览器保存密码与加密钱包文件。
  2. 同时部分分支结合恐吓弹窗诱导输入管理员密码提权或提交支付信息以“解锁修复”。由于本样本 DMG 采用未受开源解包器支持的 LZFSE 压缩块封装，其具体 C2 域名与回传路径未能从本地静态磁盘镜像字节中直接还原，需在可原生挂载该镜像的 macOS 环境中动态运行验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器身份与本地字节核验**：
  * 磁盘留存实体 `9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.dmg` 实测大小 `6,633,192` 字节，SHA-256 与归档记录完全一致。
  * 文件头 magic 字节为 `62 76 78 6e`（UDIF 压缩块特征）。
* **LZFSE 压缩块静态对抗边界**：
  * 本地跨平台解包检测返回状态 `unsupported_compression:['0x2','0x80000007','0xffffffff']`，解压字节数为 `0`，`fs_info` 为空（`0x80000007` 对应 Apple LZFSE 压缩块格式）。
  * 因容器内层文件系统未能在离线环境下展开，`plists`、`scripts`、`inner_machos` 与 `dmg_strings` 均为空，内部 Mach-O 签名链、Entitlements、具体弹窗字符及 C2 域名均超出纯静态解包边界；上述交互链路系依据 `FakeCleaner` / `Advanced Mac Cleaner` 同族动态分析情报还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附独立外部网页报告链接（本篇依据 MalwareBazaar 样本归档元数据与本地实样静态检验整理；关联同族母事件为 `[事件] Advanced Mac Cleaner借虚假系统故障诱导安装并故意报出数百项虚构风险恐吓用户付费解锁案`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_MacLocal`（原始交付文件名 `Magic Disk Cleaner 5.0.2.dmg`，标签 `dmg`，首次捕获 `2026-11-10`）
  * 完整 SHA-256（DMG 主载荷）：`9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b`
  * 原始加密归档 ZIP SHA-256：`174a8ad34f3e7aeeea0637aa4b11c154af99315df14290eb5f882a8014464572`
  * 本地 `样本总库_All_Samples` 路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeCleaner-MagicDisk_9333beaf8398_9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeCleaner-MagicDisk_9333beaf83988db3.dmg`
  * 本地辅助留存路径：
    * [9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9333beaf83988db3/9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.dmg)
    * [9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/9333beaf83988db3f419449ffe60f112b0c46f133add07e6c946fa37b38ccb7b.zip)
