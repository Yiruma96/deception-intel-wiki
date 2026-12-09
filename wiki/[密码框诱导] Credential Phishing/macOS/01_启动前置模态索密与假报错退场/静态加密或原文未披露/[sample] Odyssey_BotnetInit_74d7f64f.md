# [sample] Odyssey_BotnetInit_74d7f64f（Odyssey 206 KB 轻量 Universal Fat 载荷：`botnet-5555` 临时签名与 `_popen` 加密脚本执行案）

* **攻击类型**：密码框诱导 / macOS 轻量级加密加载器调用 `_popen` 拉起假密码框与信息窃密
* **活跃时间与地区**：2025-05-12（MalwareBazaar 捕获收录；具体受害地区与感染总量未在样本档案中披露）
* **涉事软件与样本**：原始样本名 `init`（伪装系统初始化/安全组件）；恶意家族 `Odyssey`（`OdysseyStealer`）；Mach-O Universal Fat 双架构二进制（`x86_64` + `arm64`，206,128 字节）；CodeDirectory Ad-Hoc 签名暴露构建标识 `botnet-555549440a17737a33cb353cb53d88a9955232a0`（`adhoc=True`，无正式证书与 entitlements）；导入符号 `_popen`（仅链接 `libSystem.B.dylib` 与 `libc++.1.dylib`）；SHA-256 `74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_74d7f64fa318_74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_74d7f64fa3185f77.macho`（已解包本地实样路径 `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\74d7f64fa3185f77\74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.macho`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：轻量级 `init` 双架构载荷投递与初始化组件伪装

* **行为序列与强迫交互**：
  1. 攻击者将体积仅 206,128 字节的 Universal Fat 载荷 `init` 作为 Odyssey 攻击链的初始化或二阶段加载器下发执行，同时支持 `x86_64` 与 `arm64` 架构以实现全机型覆盖。
  2. 二进制使用临时 Ad-Hoc 签名，其 CodeDirectory 暴露构建名 `botnet-555549440a17737a33cb353cb53d88a9955232a0`（无正式证书与 entitlements），在终端引导或伪装初始化组件执行场景下被触发启动。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照终端安装引导与弹窗文案】**
> * 引导页面步骤文案参照：`"Installation via Terminal command: 1. Copy the installation command above. 2. Open the terminal on your device and paste the command, then press the 'Return' button. 3. Enter your device password and confirm the installation."`（参照页引导话术：诱导用户复制命令粘贴至终端回车，并输入设备密码确认）
> * 弹窗提示参照：`"Installer wants to make changes. Enter your password to allow this."`（“安装程序想要进行更改，请输入您的密码以允许此操作”）

![阶段 1 实景（同行为序列终端/命令行安装诱导参照）：深色终端窗口执行 Base64 管道命令，上方叠加黄色警告三角的 Installer 密码弹窗，页面下方列出三步终端安装引导](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：编译期解密拼装并经 `_popen` 拉起 `osascript` 假系统密码框

* **行为序列与强迫交互**：
  1. 该紧凑二进制仅链接 `libSystem.B.dylib` 与 `libc++.1.dylib`，全量 80 个符号中包含编译期解密/拼装逻辑与 `_popen` 导入，未在静态字符串表留下明文诱导话术或 URL。
  2. 运行时在内存中解密还原执行脚本后，通过 `_popen` 派生子进程调起 `osascript`（`display dialog ... with hidden answer`），在前台呈现无应用图标装饰的仿系统原生密码弹窗。
  3. 与只调用 `_system` 的变体不同，本样本利用 `_popen` 的标准输出管道将受害者在假密码框中输入的口令直接实时读回父进程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为参照）】**
> * 弹窗以「系统初始化 / 安全组件需要输入登录密码以继续」语义要求用户输入登录口令，采用隐藏字符输入框与「OK / Cancel」双按钮；逐字弹窗原文经编译期加密未落入静态明文表。

![阶段 2 实景（同行为序列真实权限弹窗参照）：灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：凭据回传、二段加载与假损坏弹窗退场掩护

* **行为序列与强迫交互**：
  1. 父进程经 `_popen` 读取用户口令后，按 Odyssey 同族流程窃取钥匙串、浏览器凭据与钱包信息并回传 C2，或由上游继续拉取下一阶段恶意模块（静态字节中 `urls=[]`，C2 端点不可静态直证）。
  2. 同行为序列样本随后在前台弹出伪造的“应用已损坏建议推出磁盘映像”警告窗口，诱使受害者自行退出磁盘镜像掩盖失窃事实。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错弹窗界面文案】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（参考警示框文案：“应用已损坏且无法打开，建议推出磁盘映像”，底部提供 `"Eject Disk Image"` 与 `"Cancel"` 按钮）

![阶段 3 实景（同行为序列真实退场报错弹窗参照）：深色系统警告弹窗配黄色感叹号三角图标，提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 双架构封装与构建指纹**：
  * 本地核验实体 `74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.macho` 体积 `206,128` 字节，Magic 为 `cafebabe00000002`（Universal Fat 双架构 `x86_64` + `arm64`），`ncmds=17`、`sym_count=80`。
  * CodeDirectory 签名标识泄露 `botnet-555549440a17737a33cb353cb53d88a9955232a0`（`adhoc=true`、`certs=[]`、`entitlements=[]`），为高辨识度家族构建器指纹。
* **极简导入面与静态取证边界**：
  * 仅链接 `libSystem.B.dylib` 与 `libc++.1.dylib`，符号表中存在 `_popen`（命令执行并读取子进程 stdout 输出），其余行为字符串与域名在静态表中均为空（`urls=[]`）。
  * 静态边界说明：全二进制静态可见层高度不透明，通用字符串扫描无可读明文；`_popen` 管道读取与 `botnet-` CodeDirectory 标识由 Mach-O 符号与签名结构直接证实，具体 `osascript` 命令与二段加载流程来源于 `Odyssey` 家族行为参考。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为本地样本库单包逆向实证档案，关联专题：`[密码框诱导] Credential Phishing` / `Odyssey` 与 `MacSync` macOS 窃密器案）
* **真实下载样本**：
  * 核心载荷 SHA-256：`74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_74d7f64fa318_74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.zip`
  * 样本总库载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_74d7f64fa3185f77.macho`
  * 本地已解包实样路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\74d7f64fa3185f77\74d7f64fa3185f775a9816003e5c33487dcc68f92e4fd81310144922271f103a.macho`
