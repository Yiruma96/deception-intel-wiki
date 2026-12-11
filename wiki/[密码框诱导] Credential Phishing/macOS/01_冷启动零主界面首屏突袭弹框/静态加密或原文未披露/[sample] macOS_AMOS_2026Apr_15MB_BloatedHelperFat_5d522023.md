# [sample] macOS_AMOS_2026Apr_15MB_BloatedHelperFat_5d522023（2026-04-07 AMOS 15.55 MB 超级膨胀双架构实样 helper）

* **攻击类型**：密码框诱导（macOS 假系统模态密码框）· `helper` 组件伪装 + 30 倍体积膨胀与 `posix_spawn` 管道喂密窃密
* **活跃时间与地区**：2026-04-07 首次捕获 · 面向 macOS Intel (`x86_64`) 与 Apple Silicon (`arm64`) 双架构用户 · 实测样本大小 `15,545,496` 字节（15.55 MB，较 479 KB 常规变体膨胀 30 倍以上；未披露具体感染量与涉案金额）
* **涉事软件与样本**：
  * **伪装交付文件名**：`helper`（15,545,496 字节，Universal Fat Mach-O）
  * **恶意家族**：`AMOS`（`Atomic macOS Stealer` / `AmosStealer`）
  * **伪装标识与标签**：外部情报标注其 Ad-Hoc 伪装 `CodeSign ID` 为 `setup`；MalwareBazaar 情报标签：`amos`、`AmosStealer`、`macho`、`macos`
  * **签名状态**：静态解析无有效开发者证书与公证信息（`signed = false`、`adhoc = false`、`certs = []`、`entitlements = []`）
  * **高危能力与 API**：导入全套子进程创建与标准流重定向接口（`_posix_spawn`、`_posix_spawn_file_actions_init`、`_posix_spawn_file_actions_adddup2`、`_posix_spawn_file_actions_addclose`、`_posix_spawn_file_actions_destroy`），实现「前台弹框取密 → 管道喂送子进程」结构
  * **样本 SHA-256**：`5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4`
  * **归档包 SHA-256**：`766d5eeb2434bf34b425296c570e93394c7604cab0e70b338fb3750b55f6f278`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_5d52202388cd_5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_5d52202388cde639.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通用辅助组件伪装与超大膨胀体投递

* **行为序列与强迫交互**：
  1. 攻击者以通用后台/辅助组件名称 `helper` 投递体量达 `15,545,496` 字节（15.55 MB）的双架构 Mach-O 可执行文件。
  2. 相比同家族 479 KB 基线样本（`d266c16e`），体量被人为填充膨胀超过 30 倍，专门规避基于小体积 Mach-O 的静态扫描规则与哈希特征库。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无签名载荷侧载与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 二进制完全无签名与公证链（`signed = false`、`certs = []`、`entitlements = []`）。
  2. 借助 `helper` 命名降低受害者戒备，并诱导用户通过右键「打开」或去除隔离属性绕过 Gatekeeper 后运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前置系统模态假密码框强迫索密

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族动态行为链，程序运行初期即弹出伪装系统偏好设置/辅助组件授权的原生隐藏回显密码框。
  2. 以「安装 `helper` 组件需要授权」为借口骗取 macOS 登录密码，实现弹框采集与子进程消费分离。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹出系统风格隐藏回显密码框，围绕安装 `helper` 组件需管理员授权名义索取用户登录密码（本样本因 15.5 MB 填充与字符串加密，静态无明文可读，以下配图为同家族序列真实系统权限密码框界面参照）。
>
> **【同家族序列参照界面文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 3 实景（同家族序列真实界面参照）：AMOS 在展示任何真实应用主界面之前先行弹出灰色系统样式模态口令框，附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为隐藏回显密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：`posix_spawn` 标准流重定向喂密与窃密外传

* **行为序列与强迫交互**：
  1. 恶意程序通过 `_posix_spawn` 配合 `_posix_spawn_file_actions_init`、`_posix_spawn_file_actions_adddup2`、`_posix_spawn_file_actions_addclose` 与 `_posix_spawn_file_actions_destroy` 创建子进程并重定向 `stdin`/`stdout`/`stderr`。
  2. 将采集到的登录口令经管道喂送给 `osascript`、`sudo` 或 `security` 等子进程，完成身份校验并读取 macOS 钥匙串、浏览器 `Login Data`/`Cookies` 及加密货币钱包目录。
  3. 依据同家族行为，收集数据压缩后通过 HTTPS POST 外传至 C2 或 Telegram Bot，并可部署 `LaunchAgent` 持久化后门。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：假「应用已损坏建议推出映像」报错尾窗退场掩护

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族退场掩护序列，在后台完成凭据与钱包收割后，前台故意弹出伪造损坏警告，提示应用已损坏且无法打开、建议推出磁盘映像。
  2. 引导用户主动结束异常排查，掩盖后台窃密已完成的事实。
* **真实诱骗原话 / 界面文案**：

> **【同家族序列参照界面文案（参照样本 TinkaOTP 实拍）】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image. This item is on the disk image “TinkaOTP.dmg”. Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（“‘TinkaOTP’已损坏且无法打开。你应该推出该磁盘映像。此项目位于磁盘映像‘TinkaOTP.dmg’中。Chrome 于今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。”）

![阶段 5 实景（同家族序列真实界面参照）：深色系统警告弹窗，附黄色叹号三角图标，伪造提示应用已损坏且无法打开并建议推出磁盘映像，底部提供 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 双架构与体量**：Universal Fat Mach-O（魔数 `0xcafebabe00000002`），含 `x86_64` 与 `arm64` 双架构切片，实测体积 `15,545,496` 字节，`ncmds = 15`，`LC_SYMTAB sym_count = 29`。
* **子进程与流重定向 API 硬证据**：`api_symbols` 明确检出以下 5 个关键 POSIX 进程控制与文件描述符重定向符号：
  * `_posix_spawn`
  * `_posix_spawn_file_actions_init`
  * `_posix_spawn_file_actions_adddup2`
  * `_posix_spawn_file_actions_addclose`
  * `_posix_spawn_file_actions_destroy`
* **签名与静态遮蔽**：`signed = false`、`adhoc = false`、`certs = []`、`entitlements = []`；15 MB 主体由膨胀填充构成，`high_value_strings = []`、`urls = []`、`objc_classes = []`、`objc_methods = []`，弹窗文案与 C2 地址在静态侧完全不可见。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地捕获样本与 MalwareBazaar 情报归档整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[AMOS `5d52202388cde639` 样本页](https://bazaar.abuse.ch/sample/5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4/)
  * 样本 SHA-256：`5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4`（加密归档包 SHA-256：`766d5eeb2434bf34b425296c570e93394c7604cab0e70b338fb3750b55f6f278`）
  * 本地总库加密包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_5d52202388cd_5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.zip`
  * 本地总库解包载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_5d52202388cde639.macho`
