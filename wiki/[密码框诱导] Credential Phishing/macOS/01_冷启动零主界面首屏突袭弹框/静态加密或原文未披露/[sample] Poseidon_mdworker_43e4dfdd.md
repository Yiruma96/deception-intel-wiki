# [sample] Poseidon 伪装 Spotlight 系统进程 mdworker_shared 的双架构 Mach-O 窃密载荷剖析

* **攻击类型**：密码框诱导 · 系统守护进程名称冒充、Universal Fat ad-hoc 签名绕过与运行时解密拉起 `osascript` 前置假系统密码框窃密
* **活跃时间与地区**：2026-07-14 MalwareBazaar 捕获 · 面向 macOS 桌面用户
* **涉事软件与样本**：伪装文件名与进程名 `mdworker_shared`（冒充 macOS Spotlight 核心索引服务）；恶意家族 `Poseidon`（`PoseidonStealer`）；Universal Fat 双架构 Mach-O（`x86_64` + `arm64`，体积 `431,696` 字节）；ad-hoc 临时签名（`flags=0x2`，`signing_id=payload-55554944f302d4343fb43b1ea8707724b594bb3f`，无证书链与 entitlements）；动态导入 `_dlopen`、`_popen`、`_system`；二进制 SHA-256 `43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b`，样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_43e4dfdd3c12_43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_43e4dfdd3c1295e5.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统 Spotlight 索引进程落地与双架构执行

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷命名为 `mdworker_shared`（与 macOS `/System/Library/Frameworks/CoreServices.framework/.../mdworker_shared` 官方 Spotlight 工作进程同名），以混淆活动监视器与基础进程审计。
  2. 载荷封装为兼顾 Intel 与 Apple Silicon 设备的 Universal Fat 双架构二进制（`431,696` 字节），采用无开发者证书链的 ad-hoc 临时签名绕过常规身份校验并在用户态静默启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：运行时解密脚本并经 `_popen` / `_system` 弹前置模态假密码框

* **行为序列与强迫交互**：
  1. 静态逆向显示该样本未链接 `AppKit` 等原生界面框架，所有敏感行为字符串与命令均在编译期加密或剥离，运行期解密后通过导入的 `_system` 与 `_popen` 符号执行外部 Shell / `osascript` 命令。
  2. 依 Poseidon 家族公开动态行为，程序在展示任何正常应用界面之前即强制弹出仿冒 macOS `System Preferences` 样式的单确认键（`OK`）模态密码框，借系统组件授权、安装初始化或索引服务配置等名义诱骗用户输入本机管理员登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Poseidon 家族同源动态行为参考，本二进制静态明文已加密剥离）】**
> * 以系统需要验证密码以完成 Spotlight 索引、系统更新或安全组件配置为由，弹出仅含单个「好 / Continue」确认按钮的模态密码输入窗口，要求用户输入登录密码以继续。

![阶段 2 实景（同行为序列真实系统/机制界面参照）：启动/安装前置弹出的 System Preferences 风格模态密码框，提示「System Preferences wants to make changes. Type your password to allow this.」，底部仅设单个 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：口令校验、钥匙串及浏览器凭据收割与后台外传

* **行为序列与强迫交互**：
  1. 受害者输入的口令通过 `_popen` 管道回传至恶意主进程，结合 `security` 等系统命令行工具与本机路径遍历解锁读取钥匙串凭据、浏览器保存密码与加密钱包配置。
  2. 窃密与数据打包完成后，经由运行期解密的 C2 通信模块或命令行工具将凭据与本地敏感数据外传至攻击者服务器（具体域名因编译期加密未在静态字节中明文暴露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：弹出假「应用已损坏建议推出映像」报错尾窗退场掩护

* **行为序列与强迫交互**：
  1. 依 Poseidon 家族典型的退场掩护模式，在后台静默窃密结束后主动弹出伪造的 macOS 系统警告框，谎称应用已损坏无法打开并建议用户点击推出磁盘映像（`Eject Disk Image`）。
  2. 受害者误以为下载软件本身损坏而手动卸载 DMG 并放弃排查，从而掩盖后台已完成凭据收割与外传的事实。
* **真实诱骗原话 / 界面文案**：

> **【同族退场掩护弹窗参考样式】**
> * `"\"<AppName>\" is damaged and can't be opened. You should eject the disk image."`（““<应用名>”已损坏且无法打开。您应该推出该磁盘映像。”）

![阶段 4 实景（同行为序列真实系统/机制界面参照）：窃密完成后用于掩护退场的假「应用已损坏建议推出磁盘映像」系统警告尾窗，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat 容器与双架构头信息**：
  * 实测文件体积 `431,696` 字节，文件头 magic 为 `cafebabe00000002`（Universal Fat Mach-O），同时包含 `x86_64` 与 `arm64` 两个架构切片；单个切片加载命令数 `ncmds=17`，符号数 `sym_count=50`。
* **ad-hoc 临时签名指纹**：
  * 签名属性 `signed=true`、`adhoc=true`、`flags=0x2`、`signing_id=payload-55554944f302d4343fb43b1ea8707724b594bb3f`，`certs=[]`、`entitlements=[]`（无任何 Apple 开发者证书链与合法授权声明）。
* **极简动态链接与字符串静态剥离边界**：
  * 仅链接系统基础运行时库 `libSystem.B.dylib` 与 `libc++.1.dylib`，`frameworks=[]`、`runtimes=[]`、`objc_classes=[]`、`objc_methods=[]`，确认其不直接通过 AppKit/ObjC 渲染界面。
  * 导入表符号仅暴露 `_dlopen`、`_popen`、`_system`（具备动态加载隐匿模块与通过 Shell/管道拉起外部 `osascript` 弹窗及执行窃密命令的能力）。
  * 二进制静态提取中 `high_value_strings=[]`、`urls=[]`、`bin_beh=[]`，所有诱导弹窗逐字文案与 C2 外传地址均在编译期加密或剥离，静态不可直接明文还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地实测样本（来源 MalwareBazaar）整理的独立逆向剖析档案，未附外部网页报告链接。
* **真实下载样本**：
  * 完整 SHA-256：`43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_43e4dfdd3c12_43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_43e4dfdd3c1295e5.macho`
