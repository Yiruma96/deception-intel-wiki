# [sample] macOS_CoinMiner_FakeAdobeACC_fabe0b41（macOS 挖矿窃权样本 OSX.CoinMiner：伪造 Adobe Creative Cloud 标识诱导侧载运行）

* **攻击类型**：高危权限诱导 · Gatekeeper 侧载绕过与后台恶意挖矿（伪装生产力/商业软件安装器诱导手动放行未签名二进制并常驻后台）
* **活跃时间与地区**：原文未披露具体活跃时间线、地理分布及感染量/涉案金额定量指标（归档于 Objective-See macOS 恶意软件样本库，最初由 Trend Micro 公开披露）
* **涉事软件与样本**：
  * **伪装应用与标识**：`com.adobe.acc.localhost`（文件名模仿 Adobe Creative Cloud 官方安装器反域名标识；旧版分析亦记录其 `codesign_id` 伪造为 `com.adobe.acc.installer`，本地元数据实测未检出有效 Apple 开发者证书链）
  * **恶意家族**：`OSX.CoinMiner`
  * **载荷形态与体积**：`Mach-O x86_64` 可执行文件（`1,083,052` 字节 / 约 1.08 MB）
  * **高危权限与能力**：绕过 macOS Gatekeeper 侧载拦截、调用系统硬件探测接口（`_sysctl` / `_sysctlbyname`）及动态加载（`_dlopen`），同族样本关联后台持久化与开源挖矿/I2P 后台任务拉起
  * **SHA-256 哈希**：
    * 主载荷（`com.adobe.acc.localhost`）：`fabe0b41fb5bce6bda8812197ffd74571fc9e8a5a51767bcceef37458e809c5c`
    * 原始加密归档包（`CoinMiner.zip`）：`d3822e317c383afde363394eaf98527cb520985903713f5ac705a9197495e3da`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.CoinMiner_fabe0b41fb5b_CoinMiner.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.CoinMiner_fabe0b41fb5bce6b.localhost`（另存解包实体：`诱骗类调研wiki/corpus/samples/unpacked/fabe0b41fb5bce6b/com.adobe.acc.localhost`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装投递

* **行为序列与强迫交互**：
  1. 攻击者以伪装的 Adobe Creative Cloud 安装器或商业软件破解工具包（归档包名 `CoinMiner.zip`，内部载荷命名为 `com.adobe.acc.localhost`）作为诱饵进行分发。
  2. 利用高仿官方反域名命名（`com.adobe.acc.*`）降低开发者或普通用户的安全警惕，诱导用户下载并在本地解压执行该 1.08 MB 的二进制文件。
* **真实诱骗原话 / 界面文案**：本地实样内未包含明文诱骗弹窗字符串，原档案未披露其在野分发页面的具体逐字诱骗话术。

![阶段 1 实景（同序列真实界面参照）：macOS 终端命令安装引导与密码请求弹窗参照（页面列出复制命令、终端粘贴回车、输入设备密码三步引导，并叠加管理员密码弹窗）](../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：触发 Gatekeeper 侧载拦截与引导绕过

* **行为序列与强迫交互**：
  1. 该 Mach-O 二进制未携带有效 Apple Developer ID 公证与证书链（静态解析 `code_sig.signed = false`），在开启 Gatekeeper 的 macOS 设备上首次直接双击运行时，系统默认弹出「Not Opened」安全阻断提示，提示 Apple 无法验证该应用不含恶意软件。
  2. 攻击链依赖社交工程或安装向导引导用户绕过首道防线（例如引导右键「打开」或进入系统设置面板手动放行未知来源应用）。
* **真实诱骗原话 / 界面文案**：本地实样内未包含明文界面文案，原档案未披露具体指导绕过的文字内容。

![阶段 2 实景（同序列真实界面参照）：macOS Gatekeeper 阻断未公证应用告警弹窗（显示 `"Example App" Not Opened`，提示 Apple 无法验证其不含恶意软件，提供 `Done` 与 `Move to Trash` 按钮）](../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

#### 阶段 3：系统设置放行与提权准备

* **行为序列与强迫交互**：
  1. 用户按引导进入 macOS「系统设置 → 隐私与安全性（Privacy & Security）」面板，针对被阻断的未知来源应用点击「仍要打开（Open Anyway）」以解除 Gatekeeper 拦截。
  2. 载荷获得执行许可后，立即转向无前台主窗口的后台运行模式，并可进一步衔接系统授权或持久化操作。
* **真实诱骗原话 / 界面文案**：原档案及本地实样未披露本阶段施害方自绘弹窗文案。

![阶段 3 实景（同序列真实界面参照）：macOS 系统设置「Privacy & Security」面板中点击 `Open Anyway` 放行被阻止应用](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 4：硬件侦察、动态加载与后台资源劫持

* **行为序列与强迫交互**：
  1. 静态符号表实测显示，该载荷调用 `_sysctl` 与 `_sysctlbyname` 接口探测宿主机的 CPU 核心数与硬件环境参数。
  2. 调用 `_dlopen` 与多线程互斥原语（`_pthread_mutexattr_*`）在后台初始化工作线程，无前台主窗口。
  3. 依据 Trend Micro 对 `OSX.CoinMiner` 同族样本的公开披露，恶意软件在后台释放并拉起开源挖矿程序或 I2P 后台持久化任务，长期占用算力资源（注：本地静态分析未从该二进制直接提取出矿池域名或配置明文）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 文件头与架构特征**：
  * 本地落盘文件 `com.adobe.acc.localhost` 实测体积为 `1,083,052` 字节，文件头 magic 为 `cffaedfe07000001`，对应 64 位 Mach-O 可执行文件（`cputype = 0x01000007`，`x86_64`），`ncmds = 16`，`sym_count = 579`。
* **代码签名与命名伪装边界**：
  * 文件名采用 `com.adobe.acc.localhost` 冒充 Adobe Creative Cloud 安装器反域名命名规范（旧版记录亦提及 `codesign_id` 仿冒 `com.adobe.acc.installer`）。
  * 本地元数据提取显示 `code_sig.signed = false`、`bin_certs` 为空数组，即不携带有效的 Apple Developer ID 签名证书链，完全依赖用户手工绕过 Gatekeeper 放行。
* **Mach-O `LC_SYMTAB` 关键导入符号**：
  * 硬件环境探测：`_sysctl`、`_sysctlbyname`
  * 动态模块加载与并发控制：`_dlopen`、`_pthread_mutexattr_*`
* **静态可观测边界**：二进制内部未提取到明文弹窗字符串、矿池地址或嵌入式配置文件，挖矿与 I2P 持久化具体负载属同族公开报告行为归纳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页 URL（仅引用 Trend Micro 对 `OSX.CoinMiner` 的公开披露及 Objective-See 恶意样本数据集）。
* **真实下载样本**：
  * **样本池来源**：Objective-See macOS Malware Collection（`CoinMiner.zip`，归档密码 `infect3d`）
  * **主载荷 SHA-256**：`fabe0b41fb5bce6bda8812197ffd74571fc9e8a5a51767bcceef37458e809c5c`
  * **归档包 SHA-256**：`d3822e317c383afde363394eaf98527cb520985903713f5ac705a9197495e3da`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.CoinMiner_fabe0b41fb5b_CoinMiner.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.CoinMiner_fabe0b41fb5bce6b.localhost`
