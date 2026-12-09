# [sample] macOS_CryptoDrainer_AppleVerified_ARM64Go_f0062f7e（CryptoDrainer 仿苹果系统组件名 com.apple.verified ARM64 Go 窃密与钱包清空实样）

* **攻击类型**：高危权限诱导与隐蔽窃密 · 冒充苹果系统组件标识的静默后台收割（Keychain 钥匙串提取 + 浏览器凭据解密 + 剪贴板钱包地址劫持与链上清扫）
* **活跃时间与地区**：原文未披露具体活跃起止时间、受影响国家地区及定量受害规模（Objective-See 收录样本）
* **涉事软件与样本**：
  * **伪装文件名 / 进程名**：`com.apple.verified`（冒充受信任 Apple 系统服务命名）
  * **恶意家族**：`CryptoDrainer-macOS`
  * **载荷形态与运行时**：`ARM64` 架构 `Mach-O` 64 位 Go + Objective-C 编译二进制（`36,364,178` 字节 / 约 36.4 MB）
  * **代码签名状态**：旧版档案记录为 Ad-Hoc 临时签名（`id=a.out`），本地元数据核验显示 `bin_certs` 为空（无有效 Apple 官方签名证书链），且无 App Bundle / `Info.plist`
  * **硬编码 C2 端点**（旧版档案静态节选记录）：`hxxp://138[.]124[.]118[.]69:8133`
  * **关键链接框架与符号**：`Security.framework`、`AppKit`、`Foundation`、`CoreFoundation`、`generalPasteboard`、cgo `sqlite3` 全家族函数；旧版档案另记录 `KeychainFile`、`DrainEnabled`、`KeychainRecordBrowserPayload`、`LocalState`、`HistoryEntry` 等 Go 结构体字段
  * **SHA-256 哈希**：
    * 主载荷（`com.apple.verified`）：`f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0`
    * 原始加密归档包（`CryptoDrainer.zip`）：`be20f00420e81143ea78d1726b1c437f00cc46a84eb5af11979b57835f7e2bec`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/CryptoDrainer-macOS_f0062f7e70e6_CryptoDrainer.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/CryptoDrainer-macOS_f0062f7e70e61493.verified`（另存解包实体：`诱骗类调研wiki/corpus/samples/unpacked/f0062f7e70e61493/com.apple.verified`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充系统标识分发与侧载绕过

* **行为序列与强迫交互**：
  1. 攻击者编译生成面向 Apple Silicon（`arm64`）的 36.4 MB Go 裸 Mach-O 二进制，并将其命名为 `com.apple.verified`，打包为 `CryptoDrainer.zip`（同族常见经恶意广告或假钱包站点渠道投递，本样本二进制内无安装器分发字符串）。
  2. 因无有效 Apple 开发者公证与签名证书，且无 App Bundle 结构，首次执行需依赖用户手动放行（如右键「打开」/ 隐私设置点击「仍要打开」，或在终端通过 `chmod +x` 强制启动以绕过 Gatekeeper）。
* **真实诱骗原话 / 界面文案**：本地实样符号与字符串中无任何弹窗文案，仅在文件名及进程表层以 `com.apple.verified` 冒充苹果系统组件身份。

#### 阶段 2：无主窗口静默潜伏与剪贴板监控准备

* **行为序列与强迫交互**：
  1. 样本以裸 Mach-O 形态运行，不携带 `Info.plist` 与图形界面容器，符号表中 `objc_classes` 为空（不存在 `NSAlert`、`NSWindow` 等 UI 弹窗类），因此不在 Dock 栏显示图标，也不弹出任何前台提示框。
  2. 通过 Objective-C 桥接调用 `generalPasteboard` 读写系统剪贴板（`NSPasteboard`），为监控并替换受害者复制的加密货币钱包地址做准备。
* **真实诱骗原话 / 界面文案**：样本本地字节实测无任何自绘对话框或诱骗文本（采用「不弹出窗口 + 假冒系统文件名」的隐身策略）。

#### 阶段 3：高仿系统身份下的敏感权限与凭据访问

* **行为序列与强迫交互**：
  1. 当以 `com.apple.verified` 进程名在后台运行时，若触发系统钥匙串（Keychain）读取或敏感目录访问，其高仿 `com.apple.*` 前缀的名称极易在权限列表或系统密码框中误导用户放行。
  2. 载荷链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security` 接口，用于访问 macOS 系统钥匙串凭据库。
* **真实诱骗原话 / 界面文案**：本地二进制未包含自定义弹窗文字；以下提供同系列「高仿 `com.apple.*` 系统服务名诱导授权与控制权限」的系统界面参照。

![阶段 3 实景（同序列真实界面参照）：冒充 `com.apple.audio.driver2` 系统服务请求密码授权的系统弹窗（`com.apple.audio.driver2 wants to make changes. Enter your password to allow this.`）](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列真实界面参照）：macOS「Security & Privacy → Privacy → Accessibility」列表中勾选允许高仿系统组件控制电脑](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：本地数据库解析、钥匙串/钱包收割与 C2 外传

* **行为序列与强迫交互**：
  1. 二进制内嵌 cgo SQLite3 完整调用族（`sqlite3_open_v2`、`sqlite3_step_internal`、`sqlite3_backup_step`、`sqlite3_create_function` 等），用于打开并收割本地浏览器配置、历史记录及加密钱包数据库文件。
  2. 依据原档案静态逆向还原，样本内含 `KeychainFile`、`DrainEnabled`、`KeychainRecordBrowserPayload`、`LocalState`、`HistoryEntry` 等结构体字段，集系统钥匙串提取、浏览器密码解密与链上钱包资产清扫于一体。
  3. 收割到的凭据与钱包数据通过硬编码 C2 端点 `hxxp://138[.]124[.]118[.]69:8133` 外传至攻击者服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 头部与签名实测**：
  * 本地落盘文件 `com.apple.verified` 实测体积为 `36,364,178` 字节，magic 为 `cffaedfe0c000001`（ARM64 架构 64 位 Mach-O 可执行体），`ncmds = 23`，`sym_count = 724`。
  * 文件名 `com.apple.verified` 冒充苹果系统组件；代码签名实测 `bin_certs` 为空（旧档案亦记载其 Ad-Hoc 签名标识仅为粗陋的 `a.out`，与系统前缀命名形成明显矛盾）。
* **链接框架与符号表实证**：
  * **动态框架**：`AppKit`、`CoreFoundation`、`Foundation`、`Security`（`/System/Library/Frameworks/Security.framework/Versions/A/Security`）、`libobjc.A`。
  * **Objective-C 桥接**：`objc_classes` 为空（确认无 GUI 弹窗类）；`objc_methods` 仅检出 `generalPasteboard`（剪贴板劫持）。
  * **cgo 内嵌 SQLite3 符号**：`__cgo_39a0643e1213_Cfunc__sqlite3_open_v2`、`sqlite3_step_internal`、`sqlite3_backup_step`、`sqlite3_create_function`、`sqlite3_commit_hook`。
* **业务结构体与 C2 记录（来自原档案分析，本地自动化元数据扫描因 Go 静态链接截断未完整复现）**：
  * 硬编码 C2：`hxxp://138[.]124[.]118[.]69:8133`
  * 核心业务结构体字段：`KeychainFile`、`DrainEnabled`、`KeychainRecordBrowserPayload`、`LocalState`、`HistoryEntry`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页 URL（样本源自 Objective-See macOS 恶意软件样本库）。
* **真实下载样本**：
  * **样本池来源**：Objective-See macOS Malware Collection（`CryptoDrainer.zip`，归档密码 `infect3d`）
  * **主载荷 SHA-256**：`f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0`
  * **归档包 SHA-256**：`be20f00420e81143ea78d1726b1c437f00cc46a84eb5af11979b57835f7e2bec`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/CryptoDrainer-macOS_f0062f7e70e6_CryptoDrainer.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/CryptoDrainer-macOS_f0062f7e70e61493.verified`
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] 伪造验证落地页定向投递macOS架构适配载荷冒充com.apple.trustd目录剥离隔离属性盗刷钱包案.md`）：`5bad988affc1094f12b8b8bed659ef55b20e2988eb25441e1c1b34dd03b3eb52`、`619a99ba4ee9d7f33db8045c7e03c4265424977993fe8a53b0f45157c5abd3e5`、`b43a909a01e954d6549558f2f7e9bb58e34959a0ae229f340d61091ab726bbd3`
* [Wallet-Depleting macOS Malware Spoofs com.apple.trustd & Strips Gatekeeper Bit via Fake CAPTCHA - Huntress](https://www.huntress.com/blog/mac-crypto-draining-malware)
