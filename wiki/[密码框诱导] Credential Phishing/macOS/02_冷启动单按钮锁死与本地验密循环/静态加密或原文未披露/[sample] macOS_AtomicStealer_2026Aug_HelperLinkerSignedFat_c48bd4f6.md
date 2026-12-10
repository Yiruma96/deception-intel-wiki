# [sample] macOS_AtomicStealer_2026Aug_HelperLinkerSignedFat_c48bd4f6（2026-08-09 AtomicStealer helper 实样：链接器 Ad-Hoc 签名与 298 KB 双架构窃密 Mach-O）

* **攻击类型**：密码框诱导 · 伪造系统辅助程序（`helper`）与无取消键死循环假系统密码框窃密（`AtomicStealer` / `AMOS` 家族）
* **活跃时间与地区**：首次捕获时间 `2026-08-09`（样本来源池 `MalwareBazaar_Live_2026`）；原文未披露具体受害地区及感染量、涉案金额等定量指标。
* **涉事软件与样本**：
  * 伪装应用 / 交付文件名：`helper`（冒充 macOS 系统或安装辅助进程）
  * 恶意家族：`AtomicStealer`（`AMOS`）
  * 签名标识与状态：CodeSign ID `setup-55554944b320f5469db13eaaab284373f37ec9aa`（`Ad-Hoc` 临时签名，`signed = true`、`adhoc = true`，无证书链、无 entitlements、未通过 Apple 公证；`55554944` 为 ASCII `UUID` 前缀，系 Xcode/ld64 链接器自动生成的临时签名指纹）
  * 载荷形态与体积：Universal Fat Mach-O（`x86_64` + `arm64`，`magic = cafebabe00000002`），`297,968` 字节（约 298 KB）
  * 样本哈希与本地归档：
    * 主载荷 SHA-256：`c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69`
    * 归档包 SHA-256：`3bb1302bcefa7610e20c19a4ee46bdc62b03ae35b909570b8bf6707685a4ac88`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer_c48bd4f678a4_c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer_c48bd4f678a498b9.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统辅助进程投递与入口放行

* **行为序列与强迫交互**：
  1. 攻击者分发名为 `helper` 的 297,968 字节双架构 Universal Fat Mach-O（兼容 `x86_64` 与 `arm64`）。该文件未经过 Apple 公证，无证书链与权限声明，仅携带链接器自动生成的 `setup-55554944b320f5469db13eaaab284373f37ec9aa` Ad-Hoc 临时签名。
  2. 在 `AtomicStealer`（`AMOS`）家族典型投递链中，此类 `helper` 载荷通常配合假 DMG 安装包或 ClickFix 剪贴板终端命令诱导用户在本地放行执行，并以「setup helper」语义降低受害者对辅助进程的戒心。
* **真实诱骗原话 / 界面文案**：原样本经过编译期符号剥离与字符串隐藏，静态字节层未保留本阶段引导原话。

#### 阶段 2：端内无取消键单按钮死循环假系统密码框索密

* **行为序列与强迫交互**：
  1. 根据 `AtomicStealer`（`AMOS`）家族同行为序列动态实测特征，载荷执行后通过 `osascript` 或原生 AppKit `NSAlert` 弹窗伪装成 macOS `System Preferences`（系统偏好设置），以「安装辅助程序（helper）/ 系统更新」需要系统授权为由索要开机登录密码。
  2. 弹窗刻意剥离 `Cancel`（取消）按钮，界面仅保留单一的蓝色 `Continue` 或 `OK` 按钮与空白密码输入框；一旦输入为空、操作超时或未通过本地口令校验（同序列常用 `dscl . -authonly`），弹窗即以 `0ms` 间隔原位重弹同款单按钮模态框，形成死循环阻断直至用户交出真实系统密码。
  3. 需客观说明静态边界：本单包实样体积仅 298 KB，内部明文字符串与符号表均在编译期剥离，上述弹窗文案与交互链条源自 `AtomicStealer` 家族同序列参照，而非由该二进制明文静态直出。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `AtomicStealer` 家族在同序列行为中冒充 `System Preferences`（系统偏好设置），以「安装 helper / 系统更新需要管理员权限」为由弹出无取消按钮的模态窗口索取设备密码。
>
> **【同行为序列实景参照界面英文文案】**
> * `"Required Application Helper. Please enter password for continue."`（需要应用程序辅助程序，请输入密码以继续。）
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置”想要进行更改。键入您的密码以允许此操作。）

![图 1：步骤 1（核心密码框序列1 · 剥离取消键的单按钮 `System Preferences` 死循环索密框）：仅保留单一蓝色 `Continue` 按钮（无 `Cancel` 键），附橙色系统挂锁与 `Required Application Helper. Please enter password for continue.` 话术；一旦超时或未通过 `dscl . -authonly` 校验即 `0ms` 原位重弹同款单按钮窗口直至拿到真实开机密码（画面实景：System Preferences 灰色弹窗，橙色挂锁图标，提示 Required Application Helper. Please enter password for continue.，下方空白密码输入框与蓝色 Continue 按钮。）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![图 2：步骤 2（同序列1 单按钮无退路变体对照 · 单 `OK` / 单 `Continue` 模态框）：同属剥离 `Cancel` 取消按钮的 `osascript` / 原生模态死循环索密模板，控件树（UTG）均可检出「非系统认证宿主 + 零取消按钮 + 密码框」强信号（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方密码输入框与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：钥匙串、浏览器凭据与加密钱包窃密外传

* **行为序列与强迫交互**：
  1. 在 `AtomicStealer` 家族既定攻击链中，获取用户开机密码后随即用于解锁并读取 macOS 钥匙串（Keychain）、浏览器存储的凭据与 Cookie，以及本地加密钱包数据，打包压缩后外传至攻击者控制端。
  2. 按家族关联能力记录，部分链路亦伴随索取全盘访问权限及利用冷启动假报错引导跳转权限设置页的后续交互；本单包静态字节因剥离处理，未直接提取出具体 C2 域名或外传协议字符串。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat Mach-O 基础结构**：
  * 文件头魔数：`cafebabe00000002`（`nfat_arch = 2`），同时包含 `x86_64` 与 `arm64` 两个架构切片，总大小 `297,968` 字节。
  * Load Commands 与符号表：`ncmds = 17`，`sym_count = 17`；未包含常规 Objective-C 类表或明文 API 符号（`api_symbols = []`、`objc_methods = []`）。
* **跨家族 `-55554944` 链接器 Ad-Hoc 签名簇指纹**：
  * 代码签名元数据：`signing_id = setup-55554944b320f5469db13eaaab284373f37ec9aa`，`signed = true`、`adhoc = true`，`certs = []`、`entitlements = []`、`LSUIElement = false`。
  * `55554944` 为 ASCII 字符 `UUID` 的十六进制编码前缀，系 Xcode/ld64 链接器自动签发的临时标识。与同期捕获的 `Poseidon`（`payload-55554944...`）及 `Odyssey`（`File-55554944...`）具有一致的极简 C++ `libc++` 双架构 Mach-O（168–356 KB）与链接器签名特征。
* **静态对抗与可观测边界**：
  * 该样本在编译期经过彻底的符号剥离与字符串隐藏，静态字节层无明文弹窗脚本、C2 地址或钱包路径留存，常规基于明文字符串的静态规则无法直接命中其载荷语义。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地独立单包实样分析档案，原始归档未附外部网页报道链接（库内关联主事件：`[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密`）。
* **真实下载样本**：
  * 样本来源池：`MalwareBazaar_Live_2026`
  * 主载荷 SHA-256：`c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69`
  * 归档包 SHA-256：`3bb1302bcefa7610e20c19a4ee46bdc62b03ae35b909570b8bf6707685a4ac88`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer_c48bd4f678a4_c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer_c48bd4f678a498b9.macho`
  * 本地解包实体路径：[c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c48bd4f678a498b9/c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.macho)
  * 本地加密归档包（密码 `infected`）：[c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c48bd4f678a498b9/c48bd4f678a498b9173353d8fd400093541326e6b40a1a99c9a15fd28721ed69.zip)
