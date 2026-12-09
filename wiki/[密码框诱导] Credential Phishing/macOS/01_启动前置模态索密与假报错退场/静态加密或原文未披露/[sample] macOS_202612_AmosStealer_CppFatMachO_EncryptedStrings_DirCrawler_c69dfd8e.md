# [sample] macOS 2026-12 AmosStealer C++ 通用胖二进制 Mach-O（全编译期字符串加密与递归目录爬取窃密实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 原生 C++ 胖二进制 Mach-O 窃密器（假安装包/ClickFix 投递 + 全编译期字符串加密 + 假系统密码弹窗 + `std::filesystem` 递归遍历窃密）
* **活跃时间与地区**：2026-12-02（首次捕获） · 全球（macOS 桌面端） · 单包实样大小 `723,072` 字节（`723 KB`，原始文件名 `amos_e0stmozypv2fv7xs.macho`）
* **涉事软件与样本**：
  * **伪装载体**：盗版/破解软件、假安装包或 ClickFix 终端粘贴诱饵（无外层 DMG 包装，直接分发胖 Mach-O 诱导双击执行）
  * **恶意家族**：`AmosStealer-Cpp-FatMachO`（`AMOS / AtomicStealer`）
  * **内嵌 Plist 权限声明片段**：`com[.]apple[.]security[.]get-task-allow`、`temporary-exception` / `plist`
  * **情报标签**：`AMOS, AmosStealer, Mach-O, machO, macOS, MioLab, stealer`
  * **SHA-256**：`c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-Cpp-FatMachO_c69dfd8e46eb_c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-Cpp-FatMachO_c69dfd8e46ebea02.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（盗版/假安装包直接投递）

* **行为序列与强迫交互**：
  1. 攻击者以破解/盗版软件、假安装包或 ClickFix 终端引导形式分发 `723 KB` 通用胖二进制 `amos_e0stmozypv2fv7xs.macho`（无 DMG 包装），诱导受害者赋予执行权限或双击直接运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：编译期字符串全加密对抗

* **行为序列与强迫交互**：
  1. 与早期明文 AppleScript 版 `AMOS` 不同，该原生 C++ 变体在编译期对全部敏感路径、URL 与脚本模板实施全量加密，静态提取中 `osascript`、`keychain`、`display dialog`、`curl` 与 `http` 等字面量全部归零。
  2. 二进制运行后于内存中动态解密所需敏感目录路径与辅助脚本模板，使纯静态关键字扫描规则失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与假系统密码框索密

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 家族动态行为链，程序常无 Dock 图标或伪装为系统进程，在安装/更新/验证界面弹出伪造的 macOS 系统级密码对话框（配隐藏回显的密码输入框及「好 / 取消」按钮），套取受害者系统登录密码。
* **真实诱骗原话 / 界面文案**：

> **【同族动态参考弹窗文案（注：本样本因编译期字符串加密无法静态直读弹窗文案，以下为 AMOS 同族惯用提示，非本包字节直出）】**
> * 「macOS 需要你的密码才能继续」
>
> **【同序列参照弹窗界面文案（来自参照实图）】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。键入密码以允许此操作。”）

![阶段 3 实景（同序列真实参照）：启动或安装前置模态索密态，灰色系统风格弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：C++17 递归目录爬取窃密、清理与退场掩护

* **行为序列与强迫交互**：
  1. 程序调用 C++17 标准库 `std::filesystem` 接口（`recursive_directory_iterator` 结合路径扩展名筛选 `__extension`）直接遍历 `$HOME/Library/` 等本地目录树，并通过 `basic_ifstream` / `basic_ofstream` 与 `copy_file` 筛选、读取、复制并写出窃密产物（同族目标涵盖浏览器配置与凭据、加密钱包、钥匙串及本地文档）。
  2. 打包外传至 C2 后，调用 `remove_all` 清除本地临时窃密痕迹。
  3. 同行为序列在收尾退场时弹出伪造「应用已损坏且无法打开，建议推出磁盘映像」警告窗口，掩盖后台窃密事实。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错弹窗文案（来自参照实图）】**
> * `"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出磁盘映像。）

![阶段 4 实景（同序列真实参照）：凭据窃密完成后弹出的伪造损坏警告尾窗，深色系统弹窗配黄色警告三角，提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **双架构胖二进制头与静态体征**：
  * 文件大小 `723,072` 字节，魔数 `0xcafebabe`（头部十六进制魔数 `cafebabe000000020100000700000003` 表明为双架构通用胖 Mach-O；解析字段 `arch=x86_64`，`ncmds=18`，`sym_count=267`）。
  * 可打印字符比例仅 `0.001`，二进制总字符串 `987` 条，静态仅见 `libc++.1.dylib` 链接及零星 Apple 权限声明片段（`com[.]apple[.]security[.]get-task-allow`、`temporary-exception/plist`），`urls` 与密码框明文均为空。
* **C++17 文件系统遍历与窃密引擎符号**：
  * 样本符号表直接暴露以下用于本地目录递归爬取、筛选、复制与删除清理的核心 C++17 原语：
    * 递归目录遍历与深度控制：`__ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv`、`__ZNKSt3__14__fs10filesystem28recursive_directory_iterator5depthEv`
    * 扩展名筛选与文件写出：`__ZNKSt3__14__fs10filesystem4path11__extensionEv`、`__ZNSt3__114basic_ofstreamIcNS_11char_traitsIcEEEC1B8ne200100INS_4__fs10filesystem4pathEvEERKT_j`
    * 窃取文件复制与痕迹清理：`__ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE`、`__ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE`
* **静态与动态边界**：
  * 磁盘字节直接实证了胖二进制头、编译期加密导致的零明文字符串现状，以及 `std::filesystem` 递归遍历/筛选/复制/清理的窃密引擎；假密码弹窗调用与具体诱骗文案因加密封装无法静态直出，仅作为 `AMOS` 同族动态参考呈现。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增独立外部网页 URL（关联父事件专题：`[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]`）。
* **真实下载样本**：
  * **样本来源**：MalwareBazaar 在野捕获实样（首次捕获：`2026-12-02`）
  * **SHA-256**：`c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93`
  * **样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-Cpp-FatMachO_c69dfd8e46eb_c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-Cpp-FatMachO_c69dfd8e46ebea02.macho`
  * **本地语料路径**：[c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c69dfd8e46ebea02/c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.macho) ｜ [c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.zip)
