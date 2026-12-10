# [sample] MacStealer_AppleAppOsascript_c802c94d（785 KB Universal Fat 伪造 AppleApp 临时签名调用 osascript 假密码框窃密样本）

* **攻击类型**：密码框诱导 · macOS 原生二进制结合 `osascript` 假系统密码弹窗与编译期字符串加密窃密
* **活跃时间与地区**：2025–2026 年 · 跨地区在野分发（MalwareBazaar 收录样本；原档案未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-AppleApp`（归属 Atomic macOS Stealer / MacStealer 生态）
  * **身份伪装与签名**：`Mach-O Universal Fat`（`x86_64` + `arm64`，`785,424` 字节）；Ad-Hoc 临时签名标识符为 `AppleApp-55554944e1c39825c0b73c5eb392cc62f56da7c9`（伪造 `AppleApp` 命名，实际无任何 Apple 开发者证书链与 Entitlements 授权）
  * **核心载荷 SHA-256**：`c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a`
  * **外层归档 SHA-256**：`65f19df7270ca159e45e3a23ac713a07f716e7d1ad27b3778efc90243289765d`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-AppleApp_c802c94d0836_c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.zip`；解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-AppleApp_c802c94d0836039a.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装投递

* **行为序列与强迫交互**：
  1. 攻击者以双架构 `Universal Fat Mach-O`（同时兼容 Intel `x86_64` 与 Apple Silicon `arm64`，体积 `785,424` 字节）封装窃密载荷，关联 2025–2026 年 AMOS/MacStealer 家族经伪造安装镜像、终端命令行引导（ClickFix 类终端粘贴链）或开发辅助工具名义进行的分发活动。
  2. 样本在临时代码签名标识符中填入 `AppleApp-55554944e1c39825c0b73c5eb392cc62f56da7c9`，借 `AppleApp` 字样伪装苹果原生组件，但其证书链与权限声明均为空，不具备真实 Apple 公证身份。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体诱骗话术（外层投递网页或磁盘镜像文案未随单包 Mach-O 载荷留存）。

![阶段 1 实景（同家族行为序列参照 · 面向终端/开发场景的命令行与组件修复引导）：展示同序列常见的终端指令粘贴引导页与前置警示弹窗，深色终端窗口执行解码管道后叠出黄色警告三角“Installer wants to make changes. Enter your password to allow this.”弹窗，页面下方列出复制安装命令、终端粘贴回车与输入设备密码三步引导](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：启动运行与编译期字符串解密

* **行为序列与强迫交互**：
  1. 载荷启动后执行 C++ 主逻辑（符号表中保留 `_nemain`、`ChronosMasiter`、`starting` 等函数名），全程无任何真实应用程序主界面或良性功能窗口。
  2. 为规避静态规则扫描与字符串提取，样本在运行期通过内联 `decryptor` 匿名函数（符号表中存在大量 `$_*clEvE9decryptor`）逐段解密核心命令、路径与外传目标地址，随后交由 `_popen` 与 `shellermy` 执行系统管道命令。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术。

#### 阶段 3：调用 `osascript` 弹出前置模态假密码框

* **行为序列与强迫交互**：
  1. 载荷通过唯一明文残留的脚本执行入口 `osascript -e '` 结合 C++ 符号 `getpassword(int, std::string)` 与 `getpw` 拉起模态密码输入对话框，在展示任何正常功能界面前先行向用户索取 macOS 登录密码。
  2. 同家族行为序列中，此类弹窗通常在标题、图标与提示语上高度仿冒 `System Preferences`（系统设置）或系统组件安装授权界面，并校验输入口令的有效性。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本样本自有的逐字弹窗文案（相关字符串在编译期加密，静态明文仅可见 `osascript -e '` 调用前缀）。

![阶段 3 实景（同家族行为序列参照 · 启动前置 `System Preferences` 模态密码框）：同序列在展示任何应用界面前先行弹出灰色系统风格模态密码框，附橙色挂锁图标及“System Preferences wants to make changes. Type your password to allow this.”提示，下方仅设单密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：静默凭据收割、数据外传与报错退场掩护

* **行为序列与强迫交互**：
  1. 获取明文开机密码后，载荷通过 `grab_this_nahuy`、`grab_this_folder_nahuy`、`read_dir`、`pathfox` 等采集例程遍历用户目录、浏览器凭据与敏感配置文件。
  2. 采集数据经 `sentdata(char const*, long, char const*)`（结合二进制内残留的 `HTTP/1.1` 协议特征）向远端回传；同家族在完成窃密收割后，常在前台弹出伪造的“应用已损坏、建议推出磁盘映像”系统警告框，诱导用户自行推出 DMG 并认为程序未能运行，从而掩盖后台已完成的静默窃密。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术（收尾报错窗口属于同家族典型退场掩护模式，具体文案受限于编译期加密未在静态字节明文留存）。

![阶段 4 实景（同家族行为序列参照 · 窃密完成后的假“应用已损坏”退场掩护弹窗）：同序列在后台收割完成后弹出深色系统警告弹窗，以黄色三角图标提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮，借此消除受害者疑虑](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与伪造标识**：`785,424` 字节 `Mach-O Universal Fat`（含 `x86_64` 与 `arm64` 双架构切片），签名区带有 Ad-Hoc 标识串 `AppleApp-55554944e1c39825c0b73c5eb392cc62f56da7c9`，无任何真实 Apple 证书链或 Entitlements。
* **编译期字符串加密与符号表残留**：样本几乎将全部业务逻辑字符串（包括弹窗正文、目标文件路径与 C2 URL）在编译期加密，静态字符串中仅暴露 `osascript -e '`、`HTTP/1.1` 与 `/usr/lib/libSystem.B.dylib`；但未剥离部分 C++ 符号表（总计 `991` 个符号），可直接观测以下关键符号与编译期解密器结构：
  * 命令管道与异常处理：`_popen`、`__ZNSt3__120__throw_system_errorEiPKc`（libc++ `std::system_error`）
  * 密码采集与校验相关符号：`__Z13getpassworditNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE`、`__Z5getpwNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEES5_`、`__Z13haha_check_cvNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEES5_`
  * 文件采集、目录遍历与外传符号：`__Z15grab_this_nahuyNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEES5_`、`__Z22grab_this_folder_nahuyNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEES5_`、`__Z8read_dirPKc`、`__Z7pathfoxNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE`、`__Z8sentdataPKclS0_`、`__Z9shellermyPKc`
  * 编译期局部字符串解密 lambda：`__ZZZ13getpasswordit...ENK3$_6clEvE9decryptor`、`__ZZZ8sentdataPKclS0_ENK4$_89clEvE9decryptor`、`__ZZZ6nemainvENK5$_120clEvE9decryptor` 等数十组分段解密器。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇基于 MalwareBazaar 在野捕获实样及关联事件 `Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发` 逆向整理）。
* **真实下载样本**：
  * 核心载荷 SHA-256：`c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a`（外层归档 SHA-256：`65f19df7270ca159e45e3a23ac713a07f716e7d1ad27b3778efc90243289765d`）
  * 本地归档与载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-AppleApp_c802c94d0836_c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-AppleApp_c802c94d0836039a.macho`
