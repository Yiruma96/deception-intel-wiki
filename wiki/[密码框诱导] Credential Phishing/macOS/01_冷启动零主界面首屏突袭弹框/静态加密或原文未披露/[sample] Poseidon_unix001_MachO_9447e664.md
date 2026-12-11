# [sample] Poseidon 2026-08 双架构 C++ std::filesystem 进程内扫盘与 _system() 派生假密码框窃密 Mach-O 剖析

* **攻击类型**：密码框诱导 · 搜索广告仿冒工具分发、ad-hoc `commandbuild-*` 签名绕过、`_system()`/`_popen()` 派生假系统密码框与 C++17 `std::filesystem` 进程内批量文件窃密
* **活跃时间与地区**：2026-08-03 首次记录 · 面向 macOS 桌面端用户
* **涉事软件与样本**：独立 Mach-O 二进制载荷 `unix001.bin`（`393,280` 字节，Universal Fat `x86_64` + `arm64`）；恶意家族 `Poseidon`（`PoseidonStealer`）；ad-hoc 临时签名（`flags=0x2`，`signing_id=commandbuild-5555494465c158ecb94339e390ea441e3781d803`，无证书链与 entitlements）；关键导入符号含 `_system`、`_popen` 与 C++17 `std::__1::__fs::filesystem` 目录遍历/复制符号族；二进制 SHA-256 `9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1`，样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_9447e664c43c_9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_9447e664c43cb02e.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒工具下载投递与 ad-hoc 双架构载荷落地

* **行为序列与强迫交互**：
  1. 结合 Poseidon 家族分发渠道特征，攻击者通常依托搜索引擎广告冒充热门 macOS 工具诱导用户下载独立可执行载荷或安装包，将无 Developer ID、无公证的双架构 Mach-O（`x86_64` + `arm64`）落地至受害主机。
  2. 该样本采用 `commandbuild-5555494465c158ecb94339e390ea441e3781d803` 作为 ad-hoc 签名标识，在普通用户权限下直接运行，不尝试利用系统漏洞提权，而是转而通过社会工程弹窗骗取用户登录口令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无 ObjC UI 框架下经 `_system()` / `_popen()` 派生假系统密码框

* **行为序列与强迫交互**：
  1. 静态逆向证实该二进制为纯 C++/POSIX 实现（`objc_classes=[]`、`objc_methods=[]`），不包含任何原生 AppKit/Cocoa 窗体类，因此其诱骗界面通过 `_system` 与 `_popen` 派生 Shell 调起 `osascript` / AppleScript 系统级模态对话框实现。
  2. 依 Poseidon 家族公开动态行为，程序启动即在屏幕最前方弹出仿冒「系统偏好设置 / System Preferences」的模态口令框，阻断其他操作并谎称需要验证身份才能继续，诱使受害者输入本机登录密码并在点击确认后立即回传口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Poseidon 家族同源动态行为参考，本二进制静态明文可打印字符率为 0）】**
> * 弹窗标题冒充「系统偏好设置 / System Preferences」，正文提示需要验证身份才能继续，要求用户在密码遮蔽输入框中填入本机登录密码，按钮包含「好 / Continue」（及部分变体中的「取消」）。

![阶段 2 实景（同行为序列真实系统/机制界面参照）：Poseidon 系列前置弹出的 System Preferences 风格模态密码框参照，带橙色挂锁图标并提示「System Preferences wants to make changes. Type your password to allow this.」](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：进程内 `std::filesystem` 静默扫盘与浏览器/钱包数据拷贝

* **行为序列与强迫交互**：
  1. 与完全依赖外部 `cp` / `find` 命令行的早期脚本窃密器不同，本变体在 C++ 进程内直接调用 `std::filesystem::directory_iterator`、`__status` 与 `__symlink_status` 递归遍历本地目录，大幅减少命令行子进程噪音。
  2. 命中目标浏览器配置、加密货币钱包扩展及桌面敏感文档后，调用 `create_directories` 创建暂存目录并通过 `__copy_file` 批量复制归集，同时借助 `_popen` 配合 `security` 等命令读取钥匙串数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：打包外传与伪造损坏警告尾窗掩护退场

* **行为序列与强迫交互**：
  1. 暂存归集的凭据与配置文件经加密网络模块或外传指令发送至攻击者远端服务器（具体 C2 端点因编译期字符串处理在静态下不可见）。
  2. 依 Poseidon 家族典型收尾模式，窃密完成后向用户展示伪造的「应用已损坏且无法打开、建议推出磁盘映像」报错警告窗，诱导受害者主动清理载体并掩盖后台窃密行为。
* **真实诱骗原话 / 界面文案**：

> **【同族退场掩护弹窗参考样式】**
> * `"\"<AppName>\" is damaged and can't be opened. You should eject the disk image."`（““<应用名>”已损坏且无法打开。您应该推出该磁盘映像。”）

![阶段 4 实景（同行为序列真实系统/机制界面参照）：窃密完成后用于掩护退场的假「应用已损坏建议推出磁盘映像」系统警告尾窗，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat 容器与纯 C++/POSIX 结构**：
  * 文件体积 `393,280` 字节，magic 为 `cafebabe000000020100000700000003`，包含 `x86_64` 与 `arm64` 双架构切片，符号数 `sym_count=117`。
  * `objc_classes=[]`、`objc_methods=[]`，证实不含 Objective-C / AppKit 原生 UI 调用。
* **ad-hoc 临时签名特征**：
  * `adhoc=true`、`flags=0x2`、`signing_id=commandbuild-5555494465c158ecb94339e390ea441e3781d803`，`certs=[]`、`entitlements=[]`。
* **关键导入符号实测锚点**：
  * Shell 派生与管道回显：`_system`、`_popen`；
  * C++17 文件系统递归遍历与批量复制：`std::__1::__fs::filesystem::directory_iterator`（`__ZNSt3__14__fs10filesystem18directory_iteratorC1...`）、`__symlink_status`、`__status`、`__create_directories`、`__copy_file`。
* **字符串加密与静态可见性边界**：
  * 实测 `printable_ratio=0.0`、`high_value_strings=[]`、`interesting_strings=[]`、`urls=[]`，目标遍历路径、AppleScript 弹窗脚本原文与 C2 外传地址均在编译期剥离或加密处理，无法从静态字符串表直接明文读出。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地实测样本（来源归档标记为本地核验恶意样本库）整理的独立逆向剖析档案，未附外部网页报告链接。
* **真实下载样本**：
  * 完整 SHA-256：`9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_9447e664c43c_9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_9447e664c43cb02e.macho`
