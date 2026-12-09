# [sample] macOS_AMOS_2026Dec_KextToolNimUniversalFat_48ef6835（2026-12-06 AMOS 伪装 kext-tool-2.0.177 内核扩展工具双架构实样）

* **攻击类型**：密码框诱导（macOS 假系统模态密码框）· 系统内核扩展工具伪装 + 编译期字符串加密双架构窃密木马
* **活跃时间与地区**：2026-12-06 首次捕获 · 面向 macOS Intel (`x86_64`) 与 Apple Silicon (`arm64`) 双架构用户 · 实测样本大小 `5,103,680` 字节（5.10 MB；未披露具体感染量与涉案金额）
* **涉事软件与样本**：
  * **原始交付文件名**：`macho_48ef6835a267.bin`（5,103,680 字节，单文件 Universal Fat Mach-O，无 DMG 外壳）
  * **恶意家族**：`AMOS`（`Atomic macOS Stealer`）
  * **签名与伪装标识**：Ad-Hoc 临时签名，`CodeDirectory signing_id = "kext-tool-2.0.177"`（`adhoc = true`、`certs = []`、`entitlements = []`，无 Apple Developer ID 与公证链）
  * **链接框架与接口**：链接 `CoreGraphics`、`CoreServices`；导入 `_system` 命令执行符号
  * **编码对抗特征**：底层由 Nim/Clang 编译并对关键指令与配置实施编码混淆，数据段仅残存未解码疑似 Base64 编码块（如 `2xtq/8jZ...DsCL2HIkgnT8...tg6RFz`）
  * **样本 SHA-256**：`48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52`
  * **归档包 SHA-256**：`e4c784923994bb3f08eea19cdab9305ee6416e9ea82387241940d40ff68c2c05`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_48ef6835a267_48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_48ef6835a2672bdd.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统驱动工具伪装投递

* **行为序列与强迫交互**：
  1. 攻击者通过压缩包或网盘投递无 DMG 镜像封装的 5.10 MB 单文件 Universal Fat Mach-O 载荷。
  2. 将工具名与内部标识伪装为 macOS 内核扩展维护工具 `kext-tool-2.0.177`，诱导具备运维或开发背景的目标用户运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Ad-Hoc 伪造标识与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 程序使用 Ad-Hoc 临时签名写入 `signing_id = "kext-tool-2.0.177"`，试图在进程树与系统信息中混充合法内核扩展工具，但实际 `certs=[]`、`entitlements=[]`。
  2. 面对 Gatekeeper 的未签名/未公证拦截提示，诱导用户点击「仍要打开」手动放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前置系统模态假密码框强迫索密

* **行为序列与强迫交互**：
  1. 运行后通过 `_system` 派生 shell 拉起 `osascript`（`display dialog ... with hidden answer`）或原生系统风格弹窗，结合 `CoreGraphics` / `CoreServices` 界面支撑能力伪装系统授权上下文。
  2. 依据 `AMOS` 同家族行为，在未提供真实内核工具界面前直接弹出模态密码框，谎称安装或运行内核扩展工具需要管理员口令，输入内容以密文形式回显并被窃密脚本截获。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹出伪装为系统更新/系统设置或 `kext` 安装授权的隐藏回显模态密码框，要求用户输入管理员登录口令以继续（因编译期字符串加密，本样本静态层面无逐字文案可读，以下配图为同家族序列真实系统权限密码框界面参照）。
>
> **【同家族序列参照界面文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 3 实景（同家族序列真实界面参照）：AMOS 在展示任何真实应用主界面之前先行弹出灰色系统样式模态口令框，附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为隐藏回显密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：解码执行与钥匙串/浏览器凭据窃密外传

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族动态窃密行为，程序在运行期解码内置编码块，结合所获管理员口令通过 `dscl` 验密并读取 `login.keychain-db` 钥匙串、浏览器凭据库及加密钱包数据。
  2. 打包收集结果后回传至 C2 服务器（C2 地址因编译期加密在静态层不可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：假「应用已损坏建议推出映像」报错尾窗退场掩护

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族退场掩护序列，在凭据收割完成后主动弹出伪造的损坏警告框，提示软件已损坏且无法打开、建议推出磁盘映像。
  2. 诱导用户中止排查，掩盖后台窃密与外传已完成的事实。
* **真实诱骗原话 / 界面文案**：

> **【同家族序列参照界面文案（参照样本 TinkaOTP 实拍）】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image. This item is on the disk image “TinkaOTP.dmg”. Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（“‘TinkaOTP’已损坏且无法打开。你应该推出该磁盘映像。此项目位于磁盘映像‘TinkaOTP.dmg’中。Chrome 于今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。”）

![阶段 5 实景（同家族序列真实界面参照）：深色系统警告弹窗，附黄色叹号三角图标，伪造提示应用已损坏且无法打开并建议推出磁盘映像，底部提供 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 双架构格式**：Universal Fat Mach-O（魔数 `0xcafebabe00000002`），`archs = [x86_64, arm64]`，总体积 `5,103,680` 字节，`ncmds = 19`，`LC_SYMTAB sym_count = 56`。
* **伪装签名与系统框架**：`CodeDirectory signing_id = "kext-tool-2.0.177"`，`adhoc = true`，`certs = []`，`entitlements = []`；链接 `CoreGraphics` 与 `CoreServices`。
* **非 ObjC 与编译期加密混淆**：`objc_classes = []`、`objc_methods = []`（外部情报归因 Nim/Clang 编译），`LC_SYMTAB` 导入符号仅见 `_system`；`high_value_strings = []`、`urls = []`、`text_preview = []`，完全隐匿了早期 AMOS 变体常见的 `display dialog` 与 `dscl` 明文关键词。
* **残存编码块锚点**：静态行为区检出 1 条未解码的疑似 Base64 编码块（片段：`2xtq/8jZ...DsCL2HIkgnT8...tg6RFz`），显示其通过高强度字符串编码对抗静态扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地捕获样本与 MalwareBazaar 情报归档整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[AMOS `48ef6835a2672bdd` 样本页](https://bazaar.abuse.ch/sample/48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52/)
  * 样本 SHA-256：`48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52`（加密归档包 SHA-256：`e4c784923994bb3f08eea19cdab9305ee6416e9ea82387241940d40ff68c2c05`）
  * 本地总库加密包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_48ef6835a267_48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.zip`
  * 本地总库解包载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_48ef6835a2672bdd.macho`
