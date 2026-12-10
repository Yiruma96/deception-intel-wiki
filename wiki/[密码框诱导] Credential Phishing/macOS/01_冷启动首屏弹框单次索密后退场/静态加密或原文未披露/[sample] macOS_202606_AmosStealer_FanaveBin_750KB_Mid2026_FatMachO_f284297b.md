# [sample] macOS 2026-06 AmosStealer 年中迭代体 Fanave.bin 实样分析

* **攻击类型**：密码框诱导 · 全加密 C++ 通用胖二进制假密码弹窗与文件替换窃密
* **活跃时间与地区**：2026-06-17 首次捕获（MalwareBazaar 在野样本，标签 `AMOS, AmosStealer, ClickFix, Mach-O, machO, macOS, MioLab`；同日另见 723 KB `Dezuboh.bin`，并与 2026-12 `eb858336` 构成纵向迭代对照；原始档案未披露具体受影响国家/地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族 / 样本标识**：`AMOS (AtomicStealer)` / `AmosStealer-Cpp-FatMachO`
  * **伪装名称 / 载荷形态**：`Fanave.bin`（750,400 字节 Universal Fat Mach-O，`x86_64` + `arm64`）
  * **内嵌权限声明（Entitlements）**：`get-task-allow`、`temporary-exception.files.absolute-path.read-only`、`mach-lookup.global-name`
  * **C2 / 外联域名**：二进制全字符串加密，静态除 Apple Plist DTD 声明外未提取到明文域名或 C2
  * **SHA-256 哈希**：`f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281`
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-Cpp-FatMachO_f284297b7bf5_f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip`
    * 解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-Cpp-FatMachO_f284297b7bf55161.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装工具软件与 ClickFix 分发投递

* **行为序列与强迫交互**：
  1. 攻击者以虚假工具软件名 `Fanave.bin`（常见于假会议软件、假浏览器更新或 ClickFix 引导下载链）诱导受害者在 macOS 上获取并执行该 750,400 字节胖二进制文件。
  2. 二进制采用纯 C++ 编译实现，`objc_classes` 与 `objc_methods` 均为空，且对全部业务字符串实施编译期加密（`printable_ratio` 仅 `0.001`），以绕过 Gatekeeper 与静态特征检测。
* **真实诱骗原话 / 界面文案**：原文未披露本样本具体前置下载页或 ClickFix 引导原话。

#### 阶段 2：启动后前置仿系统模态密码框索密（同家族行为序列参照）

* **行为序列与强迫交互**：
  1. 样本在运行期解密核心逻辑并执行前置授权诱导（注：由于二进制字符串全加密，本阶段与阶段 3 的弹窗文案及网络外传细节依据 AMOS 同家族已知动态行为归档）。
  2. 按照 AMOS 2026 加密 C++ 变体行为模式，程序在后台静默执行前通过 `osascript` 或系统模态对话框弹出伪造 `System Preferences` 密码框，以「需要密码以完成安装/更新」或浏览器/安全组件修复为名要求输入登录密码，被拒或超时后重复弹窗。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考假系统密码框文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（「系统偏好设置」想要进行更改。请输入密码以允许此操作。）

![阶段 2 实景（同家族/同序列真实界面参照）：灰色模态系统弹窗，左上角附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：文件系统递归遍历、钱包替换与假兼容性报错退场

* **行为序列与强迫交互**：
  1. 静态符号表实证该样本密集导入 C++ `std::filesystem` 文件系统操作接口：通过 `recursive_directory_iterator` 递归遍历目标目录，按路径与扩展名筛选文件，执行 `__copy_file` 复制与 `basic_ofstream` 写入，并调用 `__remove_all` 删除原目录或文件，形成完整的「收集 → 替换 → 清理」文件操作链。
  2. 参照 AMOS 家族典型流程，在打包钥匙串、浏览器凭据/Cookie 及加密钱包数据外传 C2、并完成应用/钱包替换后，前台故意弹出伪造的「版本不兼容/缺少组件」报错提示页面，谎称文件因兼容性问题无法打开，消除受害者怀疑。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考假兼容性报错页文案】**
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing."`（由于兼容性问题，无法打开该文件。这通常发生在缺少必需组件或扩展时。）
> * `"Launching the \"Compatibility Wizard\" with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（使用 ▶（或 ⌘+R）启动「兼容性向导」将解决此问题。它将自动安装最新组件和所需扩展。）

![阶段 3 实景（同家族/同序列真实界面参照）：白底兼容报错提示页面，顶部提示点击顶栏按钮继续，正文称文件因缺少必需组件或扩展存在兼容性问题无法打开，并引导按 ⌘+R 启动兼容性向导](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **通用胖二进制与内嵌 Entitlements**：
  * 载体为 750,400 字节 Universal Fat Mach-O（魔数 `0xcafebabe`，双架构 `x86_64` + `arm64`），`printable_ratio` 仅 `0.001`，共 987 条字符串。
  * 可见明文仅含内嵌 Apple Entitlements Plist（`get-task-allow`、`temporary-exception.files.absolute-path.read-only`、`mach-lookup.global-name`）及 Apple DTD 声明（`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`）。
* **C++ 文件系统密集符号表实证（`sym_count=267`）**：
  * 样本静态无 Objective-C 类与方法，直接通过标准 C++ 文件系统库实施目录递归遍历、文件复制、写盘与递归删除：
    ```text
    __ZNSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv
    __ZNSt3__14__fs10filesystem28recursive_directory_iterator11__incrementEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE
    __ZNSt3__114basic_ofstreamIcNS_11char_traitsIcEEEC1B8ne200100INS_4__fs10filesystem4pathEvEERKT_j
    __ZNKSt3__14__fs10filesystem4path11__extensionEv
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为基于实样静态逆向的独立样本档案；院内关联事件页为 `[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发`）。
* **真实下载样本**：
  * MalwareBazaar 收录实样（SHA-256：`f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281`）
  * 本地样本总库原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-Cpp-FatMachO_f284297b7bf5_f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip`
  * 本地样本总库解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-Cpp-FatMachO_f284297b7bf55161.macho`
  * 语料归档本地路径：[f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f284297b7bf55161/f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.macho) / [f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f284297b7bf55161/f284297b7bf551617553a9c19f101b3aa55f94e3fb60cab2e596e4c287908281.zip)
