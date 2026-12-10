# [sample] macOS 平台 `notnullOSX` 伪装系统客户端 `com.system.client` 窃密后门样本分析

* **攻击类型**：密码框诱导 · 仿冒系统组件 `com.system.client` 模态口令框窃取开机密码与加密钱包
* **活跃时间与地区**：2024–2026 年 macOS 在野窃密周期 · 面向 Intel（`x86_64`）与 Apple Silicon（`arm64`）双架构 macOS 终端；具体发案数与涉案金额原归档未披露
* **涉事软件与样本**：
  * 恶意家族：`notnullOSX`（Universal Fat Go 窃密后门）
  * 伪装身份与签名标识：Ad-Hoc 临时签名（`signed=true`、`adhoc=true`、`certs=[]`），代码签名标识 `com.system.client`（冒充系统客户端组件 `System Client`）
  * 载荷形态与体积：`Universal Fat` Mach-O（`x86_64` + `arm64`），29,108,560 字节（29.1 MB）
  * 核心 SHA-256：`ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9`
  * 归档包 SHA-256：`95328f6b1136e01b06a3e9d7fd9597b13d03badef4c86bdd3e3dd969d21d34fe`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/notnullOSX_ff7f0c39aa90_notnullOSX.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/notnullOSX_ff7f0c39aa90ed8f.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：载荷投递与 Gatekeeper 绕过引导

* **行为序列与强迫交互**：
  1. 攻击者分发 29.1 MB 的双架构 Universal Fat Mach-O 窃密后门 `notnullOSX`，覆盖 `x86_64` 与 `arm64` 两类 Mac 硬件平台。
  2. 由于样本仅使用 Ad-Hoc 临时签名且无 Apple 公证与开发者证书链（`certs=[]`），直接双击运行时会受系统 Gatekeeper 拦截；同序列攻击通常配合终端安装命令引导或开发者辅助工具修复页面，诱导用户通过右键打开或终端命令执行载荷。
* **真实诱骗原话 / 界面文案**：原文未提取到本单样本静态内嵌的投递页文字；同序列终端/开发者场景引导页面常用命令复制与执行三步提示（见下方参照截图）。

![阶段 1 实景（同序列界面参照）：面向开发与终端场景的命令行安装引导与密码弹窗触发界面，页面列出复制安装命令、终端粘贴回车、输入设备密码三步，终端窗口上叠加黄色警告三角弹窗](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：伪装系统客户端身份启动

* **行为序列与强迫交互**：
  1. 载荷启动后，进程以 Ad-Hoc 签名标识 `com.system.client` 伪装成 macOS 系统客户端组件（`System Client`），并利用 `_sysctl` / `_sysctlbyname` 探测宿主系统环境。
  2. 调用 `_ptrace` 等反调试机制保护运行过程，同时通过 `_execve` 拉起后续子进程准备凭据采集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前置模态密码框强迫索密

* **行为序列与强迫交互**：
  1. 在未呈现任何正常应用主界面前，先行拉起仿 macOS 原生样式的认证模态密码框，无应用图标或使用系统齿轮/挂锁观感，以 `System Client` 需要权限继续操作为由要求用户输入本地登录密码。
  2. 在同家族行为流程中，用户输入密码点击确认后，后台调用 `dscl` 对口令进行本地有效性校验，确保密码准确可用后再进入下一步窃密。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为参照）】**
> * 诱骗界面以系统级客户端组件身份提示“System Client 需要您的密码才能继续”，附带隐藏输入的密码框与“好 / 取消”按钮（注：本样本静态二进制字符串区无明文弹窗文案，该话术口径来源于同家族已知动态行为归档）。

![阶段 3 实景（同序列界面参照）：仿 macOS 系统偏好设置模态密码框，显示橙色挂锁图标及提示 "System Preferences wants to make changes. Type your password to allow this."，下方提供密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：系统侦察、钥匙串与钱包窃密及退场掩护

* **行为序列与强迫交互**：
  1. 获取并校验用户密码后，载荷依托所链接的 `Security.framework` 与 `CoreFoundation` 框架访问系统钥匙串，在同家族关联行为中执行 `sw_vers` 系统信息侦察、遍历加密货币钱包数据并打包为 `.tar.gz` 归档外传。
  2. 为掩盖后台静默窃密、防止用户察觉异常，同序列 macOS 窃密器常在收割完成后于前台弹出伪造的「应用已损坏且无法打开、建议推出磁盘映像」系统警告框，诱导用户主动退出与清理运行现场。
* **真实诱骗原话 / 界面文案**：原文未提取到本单样本静态退场报错文案；同序列退场掩护弹窗常见格式见下方参照截图。

![阶段 4 实景（同序列界面参照）：窃密完成后的假损坏退场掩护弹窗，黄色三角警告图标提示应用已损坏且无法打开、建议推出磁盘映像，并提供 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **双架构 Go 编译骨架**：本地二进制实测为 29,108,560 字节的 Universal Fat Mach-O（头部魔数 `cafebabe00000002`），同时包含 `x86_64` 与 `arm64` 切片，符号表共 104 项，具备 Go 语言大型交叉编译与静态链接特征（29–40 MB 体积区间）。
* **伪系统标识与零证书链**：代码签名检测为 `signed=true`、`adhoc=true`、`signing_id="com.system.client"`，证书数组 `certs=[]`，无任何受信任开发者或 Apple 公证证书链。
* **导入符号与系统框架**：静态符号表直接导入反调试函数 `_ptrace`、系统环境探测函数 `_sysctl` 与 `_sysctlbyname`、以及进程执行函数 `_execve`；动态链接库引入 `/System/Library/Frameworks/Security.framework/Versions/A/Security` 与 `CoreFoundation`。
* **静态不透明边界**：该 Go 二进制在静态字符串层面高度不透明，直接提取的高价值明文串与硬编码 URL 为空；`dscl` 本地验密、`sw_vers` 侦察、`.tar.gz` 打包及加密钱包路径等属于同家族关联动态行为特征，未以明文形式暴露于单包静态节区中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报告 URL；关联事件档案：`[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包`；来源池：`ObjectiveSee_Local`
* **真实下载样本**：
  * 实样 SHA-256：`ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9`（归档 `notnullOSX.zip` SHA-256：`95328f6b1136e01b06a3e9d7fd9597b13d03badef4c86bdd3e3dd969d21d34fe`）
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/notnullOSX_ff7f0c39aa90_notnullOSX.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/notnullOSX_ff7f0c39aa90ed8f.bin`
  * 本地语料解包路径：`corpus/samples/unpacked/ff7f0c39aa90ed8f/ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9`
