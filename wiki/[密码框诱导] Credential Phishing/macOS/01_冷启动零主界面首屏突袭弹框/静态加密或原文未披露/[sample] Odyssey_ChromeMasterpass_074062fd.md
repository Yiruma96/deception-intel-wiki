# [sample] Odyssey_ChromeMasterpass_074062fd（2026-10 Odyssey 伪装 Chrome 二进制暴露 `chrome_masterpass`、`telegram` 符号与 `filesystem` 批量复制链案）

* **攻击类型**：密码框诱导 / macOS 仿冒浏览器组件假密码框与文件系统批量凭据收割
* **活跃时间与地区**：2026-10-19（MalwareBazaar 捕获收录；具体受害地区与感染总量未在样本档案中披露）
* **涉事软件与样本**：伪装文件名 `chrome`（冒充 Google Chrome 浏览器或浏览器数据组件）；恶意家族 `Odyssey`（`OdysseyStealer`）；Mach-O Universal Fat 双架构二进制（`x86_64` + `arm64`，408,368 字节）；CodeDirectory Ad-Hoc 签名 `commandbuild-55554944915f0f69d4b1307c9084938e887bed04`（无 Google LLC 官方签名证书与公证）；关键导出/内部符号 `chrome_masterpass`、`telegram`、`std::__fs::filesystem` 目录遍历复制原语及 `_popen` / `_system`；SHA-256 `074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_074062fdc2db_074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_074062fdc2db8eb3.macho`（已解包本地实样路径 `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\074062fdc2db8eb3\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `chrome` 浏览器二进制投递与 `commandbuild` 临时签名伪装

* **行为序列与强迫交互**：
  1. 攻击者以 `chrome` 为文件名投递 408,368 字节的 Universal Fat 可执行体（兼容 `x86_64` 与 `arm64` 双架构），借 Chrome 浏览器升级、组件修复或数据同步名义诱骗用户运行。
  2. 该二进制仅携带有 Ad-Hoc 临时签名 `commandbuild-55554944915f0f69d4b1307c9084938e887bed04`，以命令行构建工具类身份淡化异常感，但完全没有 Google LLC 官方开发者证书。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：经 `_popen`/`_system` 调起 `osascript` 前台假系统密码框

* **行为序列与强迫交互**：
  1. 二进制内不含任何 ObjC 类方法或图形 UI 框架链接，所有界面交互完全依托导入的 `_popen` 与 `_system` 原语在运行期调起外部脚本。
  2. 根据 Odyssey 家族同序列行为，启动后通过 `osascript` 在前台弹出仿 macOS 系统密码框，谎称需要用户开机密码以导入、验证浏览器数据或解锁 `Chrome Safe Storage` 钥匙串项。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为参照）】**
> * 弹窗以「需要你的密码以导入/验证浏览器数据」或浏览器安全组件修复为由索取 macOS 登录密码，输入栏隐藏字符，提供「OK / Cancel」双按钮（注：本样本静态可打印字符率仅 `0.001`，原文未在静态字符串中暴露）。

![阶段 2 实景（同行为序列真实权限弹窗参照）：灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：`std::filesystem` 批量目录遍历与 `chrome_masterpass` / `telegram` 凭据收割

* **行为序列与强迫交互**：
  1. 在取得口令或运行后，程序调用静态链接导入的 C++ `std::__fs::filesystem` 原语（包含 `directory_iterator::__increment`、`__symlink_status`、`__create_directories`、`__copy_file`、`__filename`、`__parent_path`），对本地应用配置与用户数据目录实施批量枚举和文件复制。
  2. 符号表未完全剥离的 C++ 函数名 `7chrome_masterpassRKNSt3__112basic_string...` 与 `telegramRKNSt3__112basic_string...` 分别对应 Chrome 主密钥/密码库提取模块与 Telegram 会话抓取模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密打包外传与前台假“版本不兼容”报错退场掩护

* **行为序列与强迫交互**：
  1. 收集完成的 Chrome 凭据库与 Telegram 会话数据经脚本或内建外传通道回传攻击者服务器（静态二进制中无明文 URL 与高价值字符串，C2 目的地不可静态直证）。
  2. 后台窃密完成后，同行为序列样本在前台弹出伪造的“版本不兼容/缺少组件”错误提示，假装软件无法打开并提示启动兼容性向导安装缺失组件，以此打消受害者疑虑。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错界面文案】**
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the 'Compatibility Wizard' with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（同序列参照页文案：谎称文件因缺少组件或扩展导致兼容性问题无法打开，诱导按键启动向导）

![阶段 4 实景（同行为序列真实退场报错页参照）：白底提示页面顶部提示点击按钮继续，正文称文件因兼容性问题无法打开、缺少组件或扩展，并诱导按快捷键启动 Compatibility Wizard](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 封装与签名特征**：
  * 本地实样 `074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho` 体积 `408,368` 字节，Magic 为 `cafebabe`（Universal Fat 双架构 `x86_64` + `arm64`），`ncmds=18`、`sym_count=115`。
  * CodeDirectory 标识 `commandbuild-55554944915f0f69d4b1307c9084938e887bed04`（`adhoc=true`、`certs=[]`）。
* **C++ 符号表与文件系统批采原语**：
  * 符号表保留 C++ 修饰符号 `7chrome_masterpassRKNSt3__112basic_string...` 与 `telegramRKNSt3__112basic_string...`，同时导入 `_popen` 与 `_system` 执行原语。
  * 导入完整 C++ 标准库目录操作与复制符号：`__ZNSt3__14__fs10filesystem11__copy_fileE...`、`__create_directories`、`directory_iterator::__increment`、`__symlink_status`、`__filename`、`__parent_path`，实证跨应用配置目录枚举与文件搬运能力。
* **静态可见性边界说明**：
  * 整个二进制的静态可打印字符率仅 `0.001`，明文 URL 与交互弹窗文本在静态字符串提取中均为空；部分截断式字符串扫描器仅能捕获极少数截断 C++ 修饰符号，因而弹窗逐字文案与外传 C2 地址均归入同族动态行为参考。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为本地样本库单包逆向实证档案，关联专题：`[密码框诱导] Credential Phishing` / `Odyssey` 与 `MacSync` macOS 窃密器案）
* **真实下载样本**：
  * 核心载荷 SHA-256：`074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_074062fdc2db_074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip`
  * 样本总库载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_074062fdc2db8eb3.macho`
  * 本地已解包实样路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\074062fdc2db8eb3\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho`
