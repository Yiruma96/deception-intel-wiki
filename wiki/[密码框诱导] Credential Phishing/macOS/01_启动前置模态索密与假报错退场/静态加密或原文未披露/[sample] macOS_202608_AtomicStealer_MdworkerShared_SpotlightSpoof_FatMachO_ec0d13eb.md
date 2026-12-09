# [sample] macOS 2026-08 AtomicStealer 冒充系统守护进程 mdworker_shared 实样分析

* **攻击类型**：密码框诱导 · 冒充 macOS Spotlight 守护进程触发假系统密码弹窗窃密
* **活跃时间与地区**：2026-08-03 首次捕获（MalwareBazaar 在野样本，标签 `AMOS, AtomicStealer, ClickFix, InstallFix, machO, macOS`；原始档案未披露具体受影响国家/地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族 / 样本标识**：`AMOS (AtomicStealer)` / `AtomicStealer-MdworkerSpoof`
  * **伪装进程名与形态**：冒充 macOS Spotlight 索引守护进程名 `mdworker_shared`（568,368 字节 Universal Fat Mach-O，`x86_64` + `arm64`）
  * **签名与证书**：无开发者证书（`certs` 为空），采用临时自签名（`adhoc=true`，`signing_id`：`payload-55554944a658456919723d3a89ef5cf278c1314b`，无 entitlements）
  * **C2 / 外联域名**：二进制全字符串加密，静态未提取到明文 URL 或 C2 地址
  * **SHA-256 哈希**：`ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098`
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer-MdworkerSpoof_ec0d13eb92a2_ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.zip`
    * 解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer-MdworkerSpoof_ec0d13eb92a22465.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClickFix / InstallFix 终端命令投递与落盘伪装

* **行为序列与强迫交互**：
  1. 攻击者借助 ClickFix、InstallFix 终端粘贴安装脚本或假 DMG 释放方式，将 568,368 字节的双架构胖二进制文件投递至受害者 Mac，并在非 `/System/Library/Frameworks/CoreServices.framework/` 的系统保护路径之外以 `mdworker_shared` 命名执行。
  2. 由于正常 macOS 活动监视器中常驻数十个合法 Spotlight 索引进程 `mdworker_shared`，该进程名伪装用于混入正常系统进程群，降低用户与运维人员排查时的警觉性。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照 ClickFix / 终端安装引导页文案】**
> * `"Installation via Terminal command"`（通过终端命令安装）
> * `"1. Copy the installation command above."`（1. 复制上方的安装命令。）
> * `"2. Open the terminal on your device and paste the command, then press the \"Return\" button."`（2. 打开设备上的终端并粘贴命令，然后按下「Return」键。）
> * `"3. Enter your device password and confirm the installation."`（3. 输入您的设备密码并确认安装。）

![阶段 1 实景（同家族/同序列真实界面参照）：浏览器打开仿冒命令行安装引导页面，下方列出复制命令、终端粘贴回车与输入设备密码三步引导，前方终端窗口正在执行 base64 解码管道命令并叠加弹出黄色感叹号 Installer 密码框](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：静默内存解密与 shell / 动态库执行

* **行为序列与强迫交互**：
  1. 样本仅携带 `adhoc` 临时签名且无任何苹果平台签名与权限声明，运行时在内存中解密全部隐藏字符串与控制流。
  2. 静态导入表确认二进制仅保留 `_dlopen`、`_popen`、`_system` 三个动态执行入口，用于通过 shell 派生 `osascript` 命令或动态加载载荷模块。
* **真实诱骗原话 / 界面文案**：二进制静态无明文 UI 文本，本阶段为后台解密准备过程。

#### 阶段 3：前置仿系统模态密码框套取登录密码（同家族行为序列参照）

* **行为序列与强迫交互**：
  1. 依据 AtomicStealer 家族动态行为模式，程序在启动后立即通过 `osascript` `display dialog`（带 `hidden answer` 掩码）或原生模态框弹出高仿 `System Preferences` 的密码输入界面。
  2. 弹窗伪装成系统设置变更、Spotlight 组件或系统更新请求，诱导受害者输入 macOS 登录密码（注：因样本字符串全量加密，弹窗逐字文案依据 AtomicStealer 同家族动态参考归档）。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考假系统密码框文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（「系统偏好设置」想要进行更改。请输入密码以允许此操作。）

![阶段 3 实景（同家族/同序列真实界面参照）：灰色模态系统弹窗，左上角附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串与钱包窃密外传及假损坏报错退场（同家族行为序列参照）

* **行为序列与强迫交互**：
  1. 获取开机密码后，AtomicStealer 在后台收集 macOS 钥匙串、浏览器凭据与加密货币钱包数据并外传至 C2 服务器。
  2. 窃密完成后，前台弹出伪造的「应用已损坏建议推出磁盘映像」警告框，诱骗用户点击推出映像并忽视此前授权操作。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考退场掩护弹窗文案（示例载体名 TinkaOTP）】**
> * `"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（「“TinkaOTP”已损坏，无法打开。您应该推出磁盘映像。」）

![阶段 4 实景（同家族/同序列真实界面参照）：深色系统警告弹窗，左侧附黄色感叹号三角图标，正文提示应用已损坏且无法打开并建议推出磁盘映像，下方提供 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat Mach-O 结构与导入表**：
  * 样本为 568,368 字节双架构胖二进制（魔数 `0xcafebabe`，支持 `x86_64` 与 `arm64`），包含 `ncmds=16`、`sym_count=104`。
  * 仅链接 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/libc++.1.dylib`，`LC_SYMTAB` 关键导入符号仅 `_dlopen`、`_popen`、`_system` 三个动态执行入口，无 Objective-C 类与方法（`objc_classes=[]`、`objc_methods=[]`）。
* **签名异常与零明文对抗**：
  * CodeDirectory 为 ad-hoc 签名：`signing_id=payload-55554944a658456919723d3a89ef5cf278c1314b`，`certs=[]`、`entitlements=[]`，无 `Apple Software Signing` 平台签名。
  * `printable_ratio` 仅 `0.001`，共 1,099 条字符串但高价值行为字符串、UI 文本与 URL 全部为空，属编译期全加密不透明二进制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为基于实样静态逆向的独立样本档案；院内关联事件页为 `[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发`）。
* **真实下载样本**：
  * MalwareBazaar 收录实样（SHA-256：`ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098`）
  * 本地样本总库原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer-MdworkerSpoof_ec0d13eb92a2_ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.zip`
  * 本地样本总库解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer-MdworkerSpoof_ec0d13eb92a22465.macho`
  * 语料归档本地路径：[ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ec0d13eb92a22465/ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.macho) / [ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ec0d13eb92a22465/ec0d13eb92a22465723e904b2ace56ddf20489810971f3b437197fdc78d10098.zip)
