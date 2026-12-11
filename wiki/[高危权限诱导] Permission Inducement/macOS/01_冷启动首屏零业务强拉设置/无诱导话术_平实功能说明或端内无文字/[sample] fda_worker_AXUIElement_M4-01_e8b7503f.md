# [sample] macOS fda_worker（cloudsync_impl）借 AXUIElement 自动化级联自授全盘权限并解密钥匙串剖析（e8b7503f40fb）

* **攻击类型**：高危权限诱导 · macOS 辅助功能（`Accessibility`）到全盘访问（`Full Disk Access`）级联自授权与内存直解钥匙串
* **活跃时间与地区**：2026 年捕获（MalwareBazaar 实测样本 `fda_worker.sample`） · 地区与具体感染规模原样本档案未披露
* **涉事软件与样本**：伪装命名空间与组件标识 `cloudsync_impl`（云同步/效率组件，`permission_helper` 子模块） · 捕获文件名 `fda_worker.sample`（6,348,160 字节，Universal Fat Binary `arm64` + `x86_64`，整体熵 `5.164`） · 链接框架 `ApplicationServices`（`AXUIElement`）、`CoreGraphics`（`CGEvent`）、`AppKit`、`Cocoa`、`Security`、`CoreVideo`、`QuartzCore`、`IOKit`、`Carbon`、`CFNetwork`、`libsqlite3.dylib` · SHA-256 `e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/fda_worker_e8b7503f40fb_e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/fda_worker_e8b7503f40fbcc41.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装云同步组件并探测辅助功能信任状态

* **行为序列与强迫交互**：
  1. 样本以 6.35 MB 双架构通用 Mach-O 二进制（`arm64` + `x86_64`）投递，内部 C++ 命名空间伪装为云同步组件 `cloudsync_impl`，未自绘高仿弹窗或假密码框。
  2. 运行后先调用 `AXIsProcessTrusted` / `AXIsProcessTrustedWithOptions` 探测自身是否已获得 macOS `Accessibility`（辅助功能）信任；若尚未授权，则避免直接同步索要全盘访问、录屏与管理员口令，而是先以较低威胁的辅助功能作为前置突破口引导用户在系统设置中放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本在磁盘静态字节中可打印字符占比仅 `0.001`，无自绘 UI 弹窗文案，而是直接驱动真实的 macOS「系统设置」原生面板）。

#### 阶段 2：借 `AXUIElement` 自动化遍历系统设置并级联自授全盘访问（FDA）与防撤权

* **行为序列与强迫交互**：
  1. 一旦获得 `Accessibility` 控制权，样本内的 `cloudsync_impl::permission_helper` 模块通过 `AXUIElementCreateSystemWide` 与 `AXUIElementCreateApplication` 直接挂载并驱动 macOS 原生「系统设置 › 隐私与安全性」面板，利用 `AXUIElementCopyAttributeValue`、`AXUIElementCopyActionNames`、`AXUIElementGetPid` 与 `AXUIElementGetTypeID` 遍历控件树并读取开关状态。
  2. 据样本逆向与关联符号记录，模块中通过 `run_accessibility_grant`、`run_tcc_flip_grant`、`run_tcc_flip_batch`（以及原分析记录中的 `waitForPasswordField(__AXUIElement const*, int)` 与 `handleAuthOnly(__AXUIElement const*, NSString*)`）等待系统认证密码框出现，利用合成点击或前置口令自动完成授权确认并批量翻转 TCC 条目，将自身勾选进 **Full Disk Access（全盘访问）**。
  3. 同时，样本包含 `unlock_system_preferences_authdb` 符号，用于解锁系统设置授权数据库并持续监控面板状态，当用户尝试关闭或撤销授权时自动回填开启，构成“一权换全权”的级联自授权与防撤权机制。
* **真实诱骗原话 / 界面文案**：本阶段不渲染第三方诱导话术，攻击面直接寄生于 macOS 系统原生「系统设置 › 隐私与安全性」与 TCC 授权确认弹窗。

![阶段 2 实景（macOS TCC 目录访问授权原生弹窗参照，Darktrace 公开研究示例）：对应本样本撬动受保护目录与全盘文件访问权限时涉及的 macOS 系统原生 TCC 授权交互形态](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 3：纯内存 SQLite 直解钥匙串与浏览器/钱包凭据收割

* **行为序列与强迫交互**：
  1. 取得全盘访问权限（FDA）后，样本绕开传统的 `security` 命令行子进程调用，直接链接 `libsqlite3.dylib` 与 `Security.framework`，在进程内存内执行 `cloudsync_impl::sync::keychain_v2::dump`（含调用 `tmutil` 与 APFS 快照名称解析以恢复历史钥匙串副本；原分析亦记录 `KeychainParser::decrypt_db_blob` 与 `decrypt_symmetric_keys()`）。
  2. 本地完成 `login.keychain-db` 对称密钥解密并导出全部加密记录块（网站口令、Wi-Fi 密钥、证书私钥、企业 VPN 凭据）。
  3. 同步调用 `safari` / `firefox` / `chromium` 模块下的 `grab_raw_files` 与 `chromium::grab_wallet_extensions`，全盘收割浏览器原始数据库与加密货币钱包扩展数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **通用二进制结构与静态低可读性边界**：
  * 文件头为 `cafebabe`（Universal Fat Binary，`nfat_arch=2`，含 `arm64` 与 `x86_64`），大小 `6,348,160` 字节，包含 `34` 个 load commands 与 `1,114` 个符号，整体熵值为 `5.164`。
  * 磁盘原始字节的可打印字符占比仅 `0.001`（静态明文串约 `2,463` 条，含 `/System/Library/Frameworks/Security.framework/Versions/A/Security` 与 `~ tccaw` 等标识），无硬编码 URL 或自绘界面诱导文案。
* **关键 C++ 命名空间与系统框架符号锚点**：
  * **系统框架链接（共 18 项，核心高敏项）**：`ApplicationServices`、`CoreGraphics`、`AppKit`、`Cocoa`、`Security`、`IOKit`、`Carbon`、`CoreVideo`、`QuartzCore`、`CFNetwork`、`libsqlite3.dylib`。
  * **辅助功能探测与系统面板自动化**：`_AXIsProcessTrusted`、`_AXIsProcessTrustedWithOptions`、`_AXUIElementCreateSystemWide`、`_AXUIElementCreateApplication`、`_AXUIElementCopyAttributeValue`、`_AXUIElementCopyActionNames`、`_AXUIElementGetPid`、`_AXUIElementGetTypeID`。
  * **TCC 自授权与授权库解锁**：`cloudsync_impl::permission_helper::run_accessibility_grant`、`run_tcc_flip_grant`、`run_tcc_flip_batch`、`unlock_system_preferences_authdb`（原分析中亦记载 `waitForPasswordField(__AXUIElement const*, int)` 与 `handleAuthOnly(__AXUIElement const*, NSString*)`）。
  * **无子进程钥匙串与浏览器收割**：`cloudsync_impl::sync::keychain_v2::dump`（含 `tmutil` + APFS 快照解析；原分析中亦记载 `KeychainParser::decrypt_db_blob(std::string const&)` 与 `decrypt_symmetric_keys()`）、`safari/firefox/chromium::grab_raw_files`、`chromium::grab_wallet_extensions`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附公开外部研究网页链接（源自 2026 年 MalwareBazaar 在野捕获实样逆向归档）。
* **真实下载样本**：
  * SHA-256：`e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/fda_worker_e8b7503f40fb_e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/fda_worker_e8b7503f40fbcc41.macho`
