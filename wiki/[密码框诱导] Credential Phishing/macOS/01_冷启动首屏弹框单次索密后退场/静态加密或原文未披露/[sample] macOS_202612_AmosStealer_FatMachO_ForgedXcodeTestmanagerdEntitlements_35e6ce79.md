# [sample] macOS 2026-12 AMOS Stealer 723 KB 通用 Fat Mach-O（内嵌 Apple Xcode 调试权限 Plist 实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 开发者工具与组件修复伪装投递、前置系统设置模态假密码框索密、钥匙串与桌面加密钱包窃取及假损坏尾窗掩护
* **活跃时间与地区**：2026 年 12 月 2 日（MalwareBazaar 实时捕获，同日并见同体积多态构建 `cd142734`） · macOS 桌面平台（未限定特定地区） · 原旧档案未披露具体感染数量与涉案总金额
* **涉事软件与样本**：原始载荷 `amos_gfirnuju57umlktk.macho`（`723,072` 字节 Universal Fat Mach-O，`0xcafebabe` / `cafebabe00000002`）；恶意家族 `AMOS`（`AtomicStealer` / `AmosStealer-XcodeEntitlements-MachO`）；无有效代码签名证书，静态记录曾检出挪用 Apple Xcode 调试组件的 XML Entitlements Plist 字段（`com.apple.application-identifier`、`com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only`、`com.apple.testmanagerd`、`com.apple.dt.testmanagerd.runner`、`com.apple.coresymbolicationd`）；SHA-256 `35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-XcodeEntitlements-Ma_35e6ce79109d_35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-XcodeEntitlements-Ma_35e6ce79109d7be3.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开发者/破解工具伪装投递与终端引导执行

* **行为序列与强迫交互**：
  1. 攻击者以伪装的开发者辅助工具、Xcode 相关组件或假破解 DMG 镜像为诱饵，并结合面向开发/终端场景的命令行修复引导（或 macOS 命令行粘贴脚本）将载荷落地并剥离系统隔离属性（quarantine）。
  2. 受害者运行 723 KB 双架构通用 Fat Mach-O 可执行文件 `amos_gfirnuju57umlktk.macho`；该样本在构建时内嵌标准 Apple PropertyList 声明及据既有静态分析记录所载的 Xcode 调试权限 Plist 标识（如 `get-task-allow` 与 `testmanagerd` 服务声明），借可信开发调试工具身份降低人工审查与终端用户的警觉。
* **真实诱骗原话 / 界面文案**：本样本核心行为字符串经过编译期加密，静态二进制中未直接暴露可提取的前置页面文本；面向开发者与终端场景的同类命令行及密码引导实景参见下方参照图。

> **【同行为序列参照界面实景文案（开发者终端安装引导场景，见图 1）】**
> * 页面标题：`"Installation via Terminal command"`（通过终端命令安装）
> * 引导步骤：
>   * `"1. Copy the installation command above."`（1. 复制上方的安装命令。）
>   * `"2. Open the terminal on your device and paste the command, then press the "Return" button."`（2. 打开设备上的终端并粘贴该命令，然后按“Return”键。）
>   * `"3. Enter your device password and confirm the installation."`（3. 输入您的设备密码并确认安装。）
> * 同步弹窗提示：`"Installer wants to make changes. Enter your password to allow this."`（安装程序想要进行更改。请输入您的密码以允许此操作。）

![阶段 1 实景（同行为序列参照）：面向开发/终端场景的命令行引导页面与叠加黄色警告三角的 Installer 密码弹窗](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：启动首屏前置系统设置模态假密码框索密

* **行为序列与强迫交互**：
  1. 恶意 Mach-O 在内存解密后，在展示任何正常应用主界面之前率先弹出冒充系统组件的高仿模态密码输入框，以初始化安装或安全组件授权校验为由索要 macOS 登录口令。
  2. 对话框隐藏输入字符并提供单确认按钮，迫使受害者键入本机开机密码并交由恶意进程校验和留存。
* **真实诱骗原话 / 界面文案**：本样本密码弹窗逐字文案因编译期加密无法从静态二进制直接读取；同家族前置 `System Preferences` 模态密码框实测界面文案参见下方参照图。

> **【同家族前置模态索密参照界面实景文案（见图 2）】**
> * 弹窗提示：`"System Preferences wants to make changes."`（系统偏好设置想要进行更改。）
> * 辅助说明：`"Type your password to allow this."`（键入您的密码以允许此操作。）
> * 输入框占位符与按钮：`"Password"`（密码） / `"OK"`（好）

![阶段 2 实景（同家族同行为序列参照）：灰色系统弹窗配橙色挂锁图标的 System Preferences 模态密码框](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：文件系统递归窃密、痕迹清理与假损坏尾窗退场掩护

* **行为序列与强迫交互**：
  1. 取得登录密码后，恶意程序利用 C++ `std::filesystem` 递归目录迭代器与文件流接口遍历用户敏感目录，收集 macOS 钥匙串（Keychain）、Chromium / Safari 浏览器凭据及 Cookie、桌面加密钱包等高价值资产并回传攻击者控制端，随后调用 `remove_all` 清理本地暂存痕迹。
  2. 为掩盖后台已完成静默窃密的事实，同系列样本在收割结束后于前台弹出伪造的“应用已损坏、建议推出磁盘映像”系统报错尾窗，诱导受害者主动点击推出镜像并误以为软件未能运行。
* **真实诱骗原话 / 界面文案**：本样本弹窗文本经编译期加密不可静态直读；同序列退场掩护假损坏报错窗实景文案参见下方参照图。

> **【同行为序列退场掩护参照界面实景文案（见图 3）】**
> * 报错主标题：`"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（“TinkaOTP”已损坏，无法打开。您应该推出磁盘映像。）
> * 辅助说明：`"This item is on the disk image “TinkaOTP.dmg”. Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（此项目位于磁盘映像“TinkaOTP.dmg”上。Chrome 于今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。）
> * 按钮选项：`"Eject Disk Image"`（推出磁盘映像） / `"Cancel"`（取消）

![阶段 3 实景（同行为序列参照）：伪造应用损坏与建议推出磁盘映像的系统警告尾窗](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat Mach-O 容器与批量构建特征**：本地落盘实样为 `723,072` 字节双架构通用 Fat Mach-O（魔数 `0xcafebabe` / `cafebabe00000002`），其中 `x86_64` 切片含 `18` 条加载命令（`ncmds=18`）与 `267` 个符号（`sym_count=267`），与同日捕获的另一同体积构建（`cd142734`）在体积与符号数上完全一致，显示出自同一 C++ 构建器批量生成的多态变体。
* **C++ `std::filesystem` 窃密与清理符号链**：符号表实测包含递归目录遍历、路径规范化、文件复制、文件读取流及痕迹清理原语：
  ```text
  __ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv
  __ZNSt3__14__fs10filesystem18__weakly_canonicalERKNS1_4pathEPNS_10error_codeE
  __ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE
  __ZNSt3__114basic_ifstreamIcNS_11char_traitsIcEEEC1B8ne200100INS_4__fs10filesystem4pathEvEERKT_j
  remove_all
  ```
* **Xcode 调试权限 Plist 记录与静态可见性边界**：
  * 既有静态分析记录显示该构建段关联以下 Apple Xcode 调试组件相关权限与服务字段：
    ```text
    com.apple.application-identifier
    com.apple.security.get-task-allow
    com.apple.security.temporary-exception.files.absolute-path.read-only
    com.apple.testmanagerd
    com.apple.dt.testmanagerd.runner
    com.apple.coresymbolicationd
    ```
  * 在对落盘二进制进行的直接字符串与证书提取校验中，证书数组为空（无有效 Apple Developer 签名证书），明文仅检出标准 Apple PropertyList DTD 声明（`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`）；核心行为字符串、假密码框逐字文案及外传 C2 均在编译期完成加密或封装，具体运行时 `osascript` / 弹窗调用与完整的 entitlements 结构需结合动态沙箱执行进一步印证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本归档（amos_gfirnuju57umlktk.macho）](https://bazaar.abuse.ch/sample/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd)
* **真实下载样本**：
  * MalwareBazaar 样本页：[https://bazaar.abuse.ch/sample/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd](https://bazaar.abuse.ch/sample/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd)
  * SHA-256：`35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-XcodeEntitlements-Ma_35e6ce79109d_35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-XcodeEntitlements-Ma_35e6ce79109d7be3.macho`
  * 本地归档实样路径：`corpus/samples/unpacked/35e6ce79109d7be3/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.macho`、`corpus/samples/raw/35e6ce79109d7be3/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.zip`
