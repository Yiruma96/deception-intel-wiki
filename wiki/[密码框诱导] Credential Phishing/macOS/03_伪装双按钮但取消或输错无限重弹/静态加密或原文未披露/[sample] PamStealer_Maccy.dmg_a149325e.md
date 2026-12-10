# [sample] PamStealer 伪装开源剪贴板工具 Maccy 借原生 NSAlert 与 libpam 进程内验密窃密案

* **攻击类型**：密码框诱导 · 仿冒开源生产力工具分发、Gatekeeper 侧载绕过与进程内原生 `NSAlert` + `libpam` 无子进程假系统认证口令窃取
* **活跃时间与地区**：2026-07 首次捕获归档 · 主要面向 macOS 桌面端用户（Objective-See / Jamf Threat Labs 收录样本）
* **涉事软件与样本**：伪装应用 `Maccy`（知名开源 macOS 剪贴板管理工具，归档内包含 `PamStealer/Maccy.dmg`、`PamStealer/Maccy` 与 `readme.txt`）；恶意家族 `PamStealer`；仿冒分发站示例 `maccyapp.com`；签名状态为 ad-hoc 临时签名（`signing_id=avenger_agent-bacc7f3ef1dfcbdb`，无开发者证书链与 entitlements）；归档包 `PamStealer.zip`（834,233 字节）SHA-256 `a149325ec7771f578278fe4503d33ead3687854d095f508f7f618e40ce97ff44`，样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PamStealer_a149325ec7771f57.zip`（原始磁盘路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PamStealer.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿开源工具下载站投毒与 DMG 分发

* **行为序列与强迫交互**：
  1. 攻击者借助搜索引擎广告与高仿站点（如 `maccyapp.com` 一类仿冒域名）冒充热门开源剪贴板工具 `Maccy`，诱导正在检索效率工具的 macOS 用户下载恶意磁盘映像 `Maccy.dmg`（压缩成员体积 `307,332` 字节）。
  2. 该磁盘映像内嵌定制背景图（`has_bg_image=true`），但内部不包含任何安装脚本、plist 配置或额外 Mach-O 载荷，以此呈现与常规拖拽安装应用一致的外观并降低安全扫描警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：DMG 拖拽引导与 Gatekeeper 侧载放行

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `Maccy.dmg` 后，窗口依托内置背景图引导用户将伪造的 `Maccy` 应用拖入 `Applications` 目录。
  2. 由于内层 `Maccy` 可执行体（`942,880` 字节 arm64 Mach-O）仅采用 ad-hoc 临时签名且无苹果官方公证，首次运行会受到 Gatekeeper 拦截；安装引导或外围页面借此诱导用户通过右键「打开」或在系统「隐私与安全性」设置中点击「仍要打开」主动放行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 经由 DMG 背景图及外围安装指引，引导用户将伪装 `Maccy` 应用拖入应用程序目录，并通过右键「打开」或系统设置中的「仍要打开」放行未公证应用。

#### 阶段 3：进程内原生 `NSAlert` 假系统认证框与 `libpam` 循环逼密

* **行为序列与强迫交互**：
  1. 恶意程序 `Maccy` 启动后不提供正常剪贴板主业务界面，而是直接在自身进程内链接 AppKit 框架以原生 `NSAlert` 渲染高仿 macOS 系统认证弹窗（规避派生 `osascript` 子进程带来的命令行审计暴露），并结合 `PamStealer` 家族标志性的“双弹窗”节奏连续索取系统登录密码。
  2. 初次弹窗模仿系统 `SecurityAgent` 授权框样式保留「Cancel / OK」双按钮与锁形图标以降低戒心，但点击取消或留空提交会被拦截并立即重弹。
  3. 当用户输入口令后，程序不派生 `dscl . authonly` 或 `sudo` 子进程，而是直接调用动态链接的 `libpam.2`（`_pam_start`、`_pam_authenticate`）在当前进程内存内验证开机口令真伪；若口令错误则切换为递进报错提示框并在 1 秒内循环重弹，直至获取真实管理员开机密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族公开动态行为参考，本二进制静态明文已剥离）】**
> * 以系统授权与生产力工具运行初始化口吻，要求用户在带密码掩码的输入框中提交本机「登录密码 / 开机密码」，主确认按钮为「好 / 继续」，次按钮为「取消」；输入错误后提示密码不正确并要求重新输入，直至校验通过。

![阶段 3 实景（同行为序列真实系统/机制界面参照）：初态保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗示例，锁图标旁提示组件请求更改并要求输入用户密码允许操作](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同行为序列真实系统/机制界面参照）：本地验密失败后的递进报错重输提示框示例，显示「Incorrect password. Please try again. (4/10)」并附蓝色边框密码框与 Continue 按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：剪贴板与 SQLite 数据库数据窃取及外传

* **行为序列与强迫交互**：
  1. 恶意程序通过导入 `_NSPasteboardTypeString` 与 `_NSPasteboardTypeFileURL` 接口直接读取系统剪贴板中的敏感文本（如助记词、口令、加密货币地址）与文件 URL。
  2. 借助静态链接的完整 `sqlite3` 接口族遍历并批量抽取本地应用与浏览器 SQLite 数据库中的存储记录（在 PamStealer 家族报告中用于收割浏览器凭据、钥匙串及桌面钱包数据）。
  3. 通过 `_posix_spawnp` 及标准输入输出重定向接口派生子进程或经由加密存储的网络通道将窃取到的口令与本地数据打包外传（具体 C2 域名/地址在编译期加密或剥离，静态未直接暴露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **归档容器与载体实测**：`PamStealer.zip` 总计 `834,233` 字节，解包包含 `Maccy`、`Maccy.dmg` 与 `readme.txt` 共 3 个成员；其中 `PamStealer/Maccy.dmg` 为 `307,332` 字节（内含背景图 `has_bg_image=true`，无安装脚本、plist 或嵌套可执行体）。
* **Mach-O 结构与 ad-hoc 签名特征**：内层 `PamStealer/Maccy` 为 `942,880` 字节 64 位 arm64 Mach-O（magic `cffaedfe`），采用 ad-hoc 临时签名（`adhoc=true`，`signing_id=avenger_agent-bacc7f3ef1dfcbdb`，`certs=[]`，`entitlements=[]`），无合法 Apple Developer ID 与公证信息。
* **进程内无子进程 PAM 验密导入链**：
  * 动态库与框架依赖包含 `AppKit`、`Security.framework` 与 `libpam.2`；
  * 符号表显式导入 `_pam_start` 与 `_pam_authenticate`，证实其在自身进程内存中完成本机口令验证，无需触发 `osascript`、`dscl` 或 `sudo` 子进程。
* **窃密与子进程派生能力锚点**：
  * 剪贴板读取符号：`_NSPasteboardTypeString`、`_NSPasteboardTypeFileURL`；
  * 数据库抽取符号：完整 `_sqlite3_*` 符号集（含 `_sqlite3_open`、`_sqlite3_column_blob`、`_sqlite3_column_text` 等）；
  * 进程派生与管道控制：`_posix_spawnp`、`_posix_spawn_file_actions_init`、`_posix_spawn_file_actions_adddup2`、`_posix_spawn_file_actions_destroy`、`_posix_spawnattr_*` 以及 `pthread_mutexattr_*`；
  * 字符串隐藏边界：二进制中 `objc_classes`、`objc_methods`、明文字符串列表与 URL 列表均为空，弹窗逐字文案与 C2 地址在编译期做了剥离或加密处理。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See](https://objective-see.org/malware.html)
* **真实下载样本**：
  * 完整 SHA-256：`a149325ec7771f578278fe4503d33ead3687854d095f508f7f618e40ce97ff44`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PamStealer_a149325ec7771f57.zip`
