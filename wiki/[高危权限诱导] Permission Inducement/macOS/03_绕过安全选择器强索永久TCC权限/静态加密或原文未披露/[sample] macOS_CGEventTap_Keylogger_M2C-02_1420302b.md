# [sample] macOS Objective-C 全局击键监听（CGEventTap）与管理员权限探测样本分析（1420302b）

* **攻击类型**：高危权限诱导 · macOS 底层全局键盘事件监听（Input Monitoring / Accessibility）与管理员提权探测（`macOS CGEventTap Keylogger`）
* **活跃时间与地区**：分析归档于 `2026-12-06`（MalwareBazaar 实测档案 `M2C-02`）；原始首次捕获时间、地区与感染规模未在档案中披露
* **涉事软件与样本**：
  * **恶意家族与归档标识**：`macOS CGEventTap Keylogger` / `Unattributed ObjC Keylogger`（档案编号 `M2C-02`）
  * **载体形态与架构**：`x86_64` Objective-C Mach-O（`8,395,698` 字节，整体熵值 `5.907`，magic `cffaedfe`，`ncmds=18`，`sym_count=0` 符号表已剥离）
  * **代码签名**：`code_sig.signed=false`、`adhoc=false`，无签名证书链与 Entitlements
  * **链接系统框架**：`CoreFoundation`、`CoreGraphics`、`Security`（含路径 `/System/Library/Frameworks/Security.framework/Versions/A/Security`）、`libSystem.B.dylib`
  * **档案记载关键接口与能力**：`CGEventTapCreate`（基于 `CoreGraphics` 框架的全局击键/鼠标监听钩子）、`system.privilege.admin`（基于 `Security` 框架的管理员提权权利）、`LaunchAgents` 持久化（注：因符号表已剥离，部分符号字符串在去符号二进制提取中不可直接复现）
  * **样本 SHA-256**：`1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS_CGEventTap_Keylogger_1420302b6b02_1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS_CGEventTap_Keylogger_1420302b6b023e7a.macho`
  * **本地解包实样路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1420302b6b023e7a\inner_extracted\1420302b_1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：未签名 Mach-O 投递与管理员身份环境探测

* **行为序列与强迫交互**：
  1. 样本以 `8.39 MB` 的 `x86_64` 裸 Mach-O 可执行文件形态（`signed=false`、无公证与 Entitlements）分发并触发运行，档案 `M2C-02` 将其对应为伪装功能工具（如游戏加速/音效辅助等场景）诱导手动执行。
  2. 根据原档案技术分析记录，程序启动后调用 `Security.framework` 查询当前登录用户的 `passwd` 记录与管理员组属性（内部日志字符串 `"Unable to get password entry for current user, assume current user is not admin."`），以此判断当前账户属于标准受限用户还是管理员用户，进而决定后续提权与授权分支。
* **真实诱骗原话 / 界面文案**：原文及本样本静态字节均未披露本阶段面向用户的前端诱骗话术（符号表已剥离，无明文 UI 文案可提取）。

![阶段 1 实景（同行为序列诱导场景参照）：面向开发者的终端命令行安装与授权引导页，展示工具类安装过程中诱导执行命令并放行系统权限的常见入口形态](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：借 `system.privilege.admin` 提权或诱导开启「输入监听 / 辅助功能」

* **行为序列与强迫交互**：
  1. 根据用户权限层级，样本一方面可通过 `Security.framework` 尝试请求 `system.privilege.admin` 管理员授权，另一方面诱导用户在「系统设置 → 隐私与安全性 → 输入监听（Input Monitoring） / 辅助功能（Accessibility）」中手动勾选放行该进程。
  2. 静态边界说明：在本地解包后的裸 Mach-O 二进制上，实测链接加载命令明确包含 `CoreFoundation`、`CoreGraphics` 与 `Security` 框架，但符号表与明文弹窗文案已被剥离或加密（`sym_count=0`），上述提权判定分支与 `system.privilege.admin` 字符串来自 `M2C-02` 档案记录，需动态运行确认具体弹窗触发条件。
* **真实诱骗原话 / 界面文案**：本样本静态字节未提取到前端弹窗诱骗原话。

![阶段 2 实景（同行为序列核心目标权限界面参照）：macOS「系统设置 → 隐私与安全性 → 输入监听（Input Monitoring）」设置页，诱导用户开启开关以允许目标进程在使用其他应用时全局监听键盘输入](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 3：`CGEventTapCreate` 全局击键截获与 `LaunchAgents` 驻留

* **行为序列与强迫交互**：
  1. 获得输入监听或相应系统权限后，样本借助实测链接的 `CoreGraphics` 框架调用 `CGEventTapCreate` 注册全局键盘与鼠标事件钩子。与仅针对单一网页或特定应用覆盖密码框的手法不同，全局事件钩子可跨全桌面无差别捕获用户在浏览器登录框、网银页面、SSH 终端及密码管理器中输入的所有账号与口令。
  2. 原档案分析记录指出样本通过写入 `~/Library/LaunchAgents` 实现登录自启持久化，并将击键缓冲聚合后外传；由于去符号二进制的静态字符串提取仅命中系统框架路径且未检出明文 C2 域名，具体外传端点在静态层不可见。
* **真实诱骗原话 / 界面文案**：原文及本样本静态字节未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 静态结构与去符号对抗**：
  * 磁盘解包实样为 `8,395,698` 字节（约 `8.39 MB`）的 64 位小端 `x86_64` Mach-O（magic `cffaedfe`），整体熵值 `5.907`，加载命令数 `ncmds=18`。
  * 符号表计数 `sym_count=0`（符号表被完全剥离），代码签名状态 `code_sig.signed=false`、`adhoc=false`，无开发者证书与 Entitlements。
* **链接系统框架与实测字符串**：
  * Load Commands 实测链接框架：`CoreFoundation`、`CoreGraphics`、`Security`、`libSystem.B.dylib`。
  * 实测提取到的明文系统路径字符串：`/System/Library/Frameworks/Security.framework/Versions/A/Security`。
* **档案 `M2C-02` 关联逆向特征与静态边界**：
  * 档案分析记录指出其导入 `@_CGEventTapCreate` 全局击键钩子、`system.privilege.admin` 提权权利、`LaunchAgents` 持久化及 1 处高熵加密配置段（区段熵 `7.035`、`decrypt` 解密例程）与检测串 `"Unable to get password entry for current user, assume current user is not admin."`。
  * 在本地去符号二进制的静态字符串扫描中，`urls`、`certs` 与 `high_value_strings` 均为空，上述加密配置段解密内容及具体 C2 通信端点需依赖动态沙箱或人工反汇编进一步还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告链接（本篇为本地落盘恶意样本静态逆向分析档案；原始情报来源池为 `MalwareBazaar` 实测档案 `M2C-02`，原关联主事件档案：`[[事件] macOS 权限与密码框诱骗相关汇总档案]`）。
* **真实下载样本**：
  * **主样本 SHA-256**：`1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS_CGEventTap_Keylogger_1420302b6b02_1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS_CGEventTap_Keylogger_1420302b6b023e7a.macho`
  * **本地归档与解包路径**：
    * 解包 Mach-O：[1420302b_...c10b.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1420302b6b023e7a/inner_extracted/1420302b_1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b.macho)
    * 原始归档包（MalwareBazaar）：[1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b.zip)
