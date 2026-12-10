# [sample] macOS 2026-12 AmosStealer 723 KB 全加密 C++ 胖二进制（内嵌 Apple PropertyList 声明与目录遍历窃密实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS C++ 编译期全加密 Mach-O 窃密器（实用工具伪装 + 内嵌 Plist 规范化伪装 + 假系统密码弹窗 + 递归文件遍历窃密）
* **活跃时间与地区**：2026-12-02（首次捕获） · 全球（macOS 桌面端） · 单包实样大小 `723,072` 字节（`723 KB`，原始文件名 `amos_npdobmmptp4f1a27.macho`；同日产线还生成 `amos_gfirnuju57umlktk.macho` 等多态哈希变种）
* **涉事软件与样本**：
  * **伪装载体**：假冒实用工具 DMG / 假下载页 / ClickFix 终端粘贴引导（如系统清理、格式转换工具等）
  * **恶意家族**：`AmosStealer-Cpp-FatMachO`（`AMOS / AtomicStealer`）
  * **内嵌 Plist 与特权声明**：`<!DOCTYPE plist ... PropertyList-1.0.dtd>`（引用 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`）、`com[.]apple[.]security[.]get-task-allow`、`temporary-exception[.]files[.]absolute-path[.]read-only`、`mach-lookup[.]global-name`
  * **情报标签**：`AMOS, AmosStealer, Mach-O, machO, macOS, MioLab, stealer`
  * **SHA-256**：`eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-Cpp-FatMachO_eb858336090d_eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-Cpp-FatMachO_eb858336090d83a9.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪装实用工具与 ClickFix 投递）

* **行为序列与强迫交互**：
  1. 自动化编译产线批量生成随机命名与多态哈希的 `723 KB` C++ 胖二进制（如本包 `amos_npdobmmptp4f1a27.macho` 及同日 `amos_gfirnuju57umlktk.macho`）。
  2. 攻击者通过假下载页、伪装实用工具 DMG 镜像或 ClickFix 终端粘贴指令诱导受害者在 macOS 上落地并执行该 Mach-O 文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：编译期加密对抗与 Plist 元数据伪装

* **行为序列与强迫交互**：
  1. 样本采用静态链接 C++ 实现，对敏感字符串与 C2 地址实施编译期全量加密，且不包含 Objective-C 类或方法符号，规避传统字符串规则与 ObjC 运行时符号检测。
  2. 同时在 Mach-O `__TEXT,__info_plist` 段内嵌标准 Apple `PropertyList-1.0.dtd` XML 及特权声明，伪装成规范的桌面应用元数据，随后在运行期于内存中解密所需路径与指令模板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与前置模态假密码框索密

* **行为序列与强迫交互**：
  1. 按照 `AmosStealer` 同族动态行为链，程序启动后在展示正常功能界面之前弹出仿 macOS 系统设置或伪装工具安装校验的模态密码框（配备系统锁/工具图标及「好 / 取消」按钮），诱导受害者输入开机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【同族动态参考弹窗文案（注：本样本静态表仅含 C++ 文件系统原语，无 UI 字符串明文，以下为同族参考文案，非本包字节直出）】**
> * 「请输入密码以继续」
> * 「需要验证您的身份以完成安装」
>
> **【同序列参照弹窗界面文案（来自参照实图）】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。键入密码以允许此操作。”）

![阶段 3 实景（同序列真实参照）：启动或安装前置模态索密态，灰色系统风格弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：递归文件遍历窃密、痕迹清理与退场掩护

* **行为序列与强迫交互**：
  1. 窃密引擎直接调用 C++17 标准库 `std::__fs::filesystem` 原语（`recursive_directory_iterator`、`copy_file`、`basic_ifstream` / `basic_ofstream`）递归遍历用户目录，读取并复制暂存敏感数据（同族目标包括钥匙串、浏览器凭据与加密货币钱包）。
  2. 完成文件收集并外传后，调用 `remove_all` 清理本地暂存痕迹。
  3. 在同序列退场掩护阶段，前端弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」报错弹窗，诱导受害者主动推出映像结束交互。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错弹窗文案（来自参照实图）】**
> * `"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出磁盘映像。）

![阶段 4 实景（同序列真实参照）：凭据窃密完成后弹出的伪造损坏警告尾窗，深色系统弹窗配黄色警告三角，提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与基础链接**：
  * 载体为通用胖二进制 Mach-O，魔数 `0xcafebabe`，文件大小 `723,072` 字节；静态解析字段显示 `macho.arch=x86_64`，`ncmds=18`，`sym_count=267`。
  * 基础动态库仅暴露 `libc++.1.dylib` 与 `libSystem.B.dylib`，可打印字符比例仅 `0.001`，本地仅提取 `987` 条字符串。
* **内嵌 Apple PropertyList 与权限声明**：
  * `__TEXT,__info_plist` 段保留合法 `<!DOCTYPE plist ... PropertyList-1.0.dtd>` 结构（含 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`），并静态检出 `com[.]apple[.]security[.]get-task-allow`、`temporary-exception[.]files[.]absolute-path[.]read-only` 与 `mach-lookup[.]global-name` 声明片段。
* **C++17 文件遍历与销毁符号实证**：
  * 在 `267` 个符号中直接实证如下 `std::__1::__fs::filesystem` 窃密与清理原语：
    * 递归目录遍历：`__ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv`（及 `__increment` 系列）
    * 文件复制暂存：`__ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE`
    * 痕迹清理删除：`__ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE`
    * 本地文件读写：`__ZNSt3__114basic_ifstreamIcNS_11char_traitsIcEEEC1B8ne200100INS_4__fs10filesystem4pathEvEERKT_j` 与 `basic_ofstream` 构造符号
* **静态与动态边界**：
  * 上述文件遍历/复制/读写/清理符号与内嵌 Plist 为本地字节实证；样本中全部 C2 URL、`osascript`/`dscl` 明文及假密码弹窗文案均经编译期加密而静态不可见，假密码框与外传链条按 `AmosStealer` 同族动态行为参考标注。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增独立外部网页 URL（关联父事件专题：`[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]`）。
* **真实下载样本**：
  * **样本来源**：MalwareBazaar 在野捕获实样（首次捕获：`2026-12-02`）
  * **SHA-256**：`eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c`
  * **样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-Cpp-FatMachO_eb858336090d_eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-Cpp-FatMachO_eb858336090d83a9.macho`
  * **本地语料路径**：[eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/eb858336090d83a9/eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho) ｜ [eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip)
