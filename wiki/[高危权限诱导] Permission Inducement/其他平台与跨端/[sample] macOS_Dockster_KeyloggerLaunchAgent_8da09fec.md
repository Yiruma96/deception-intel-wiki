# [sample] macOS_Dockster_KeyloggerLaunchAgent_8da09fec（OSX.Dockster Universal Fat 键盘记录间谍软件：Carbon 击键拦截与 LaunchAgents 驻留）

* **攻击类型**：高危权限诱导与隐蔽间谍窃密 · 键盘监听权限索取（无窗口后台静默击键采集 + `LaunchAgents` 持久化驻留）
* **活跃时间与地区**：原文未披露具体活跃时间线、地区分布及定量感染规模（早期定向攻击样本，最初由 Intego 公开披露；ppc + i386 双架构特征表明其属于早期 macOS 时代样本）
* **涉事软件与样本**：
  * **样本名称与家族**：`OSX.Dockster`（样本文件 `Dockster/Dockster`）
  * **载荷形态与架构**：`Mach-O Universal Fat` 双架构可执行文件（`241,621` 字节，包含 `ppc` 与 `i386` 两种架构，magic `cafebabe00000002`）
  * **代码签名状态**：无签名（`signed = false`，`adhoc = false`，无证书与 Entitlements）
  * **高危权限与系统框架**：链接 `Carbon` 与 `CoreServices` 框架（支撑事件与击键监听）；持久化路径 `~/Library/LaunchAgents/mac[.]Dockset[.]deman[.]plist`
  * **SHA-256 哈希**：
    * 主载荷（`Dockster`）：`8da09fec9262d8bbeb07c4e403d1da88c04393c8fc5db408e1a3a3d86dddc552`
    * 原始加密归档包（`Dockster.zip`）：`8829cc11925c26e3c1ee00498e38749442886c00d5f11338e5a25e414277b9b6`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Dockster_8da09fec9262_Dockster.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Dockster_8da09fec9262d8bb.bin`（另存解包实体：`诱骗类调研wiki/corpus/samples/unpacked/8da09fec9262d8bb/Dockster`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：漏洞投递或木马捆绑接触

* **行为序列与强迫交互**：
  1. 依据 Intego 对 `OSX.Dockster` 的公开披露，该木马曾配合浏览器 Java 漏洞利用或鱼叉文件投递，亦作为未签名通用可执行体随应用包（归档 `Dockster.zip`）分发。
  2. 二进制同时包含 `ppc` 与 `i386` 双架构且无任何代码签名与公证记录，在系统层面依赖漏洞静默落地或用户手工放行运行。
* **真实诱骗原话 / 界面文案**：本地实样字节内未包含任何弹窗、命令指引或诱骗话术字符串（静态提取文案为空）。

![阶段 1 实景（同序列真实界面参照）：伪装开发工具或辅助脚本引导终端执行命令与提权弹窗的常见前置序列参照](../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：无界面静默初始化与环境探测

* **行为序列与强迫交互**：
  1. 样本启动后不展示任何前台窗口或交互界面，保持「零弹窗」后台运行状态。
  2. 通过导入 `_sysctl` 对宿主机进程与系统环境信息进行枚举探测，并导入 `_dlopen` 实现运行时动态库加载。
* **真实诱骗原话 / 界面文案**：原文及本地实样未披露本阶段具体话术。

#### 阶段 3：LaunchAgents 持久化注册与输入监听能力获取

* **行为序列与强迫交互**：
  1. 二进制导入 `_system` 与 `_popen` 函数，直接拉起外部 shell 命令，调用 `"launchctl list"` 与 `"launchctl load ~/Library/LaunchAgents/mac[.]Dockset[.]deman[.]plist;"` 完成自启动代理注册，内嵌 XML plist 配置结构。
  2. 进程链接 `Carbon` 与 `CoreServices` 框架以捕获全局键盘输入；在现代 macOS TCC 安全模型下，实现跨进程全机键盘记录需诱导用户在「隐私与安全性 → 输入监听（Input Monitoring）」中勾选放行该应用。
* **真实诱骗原话 / 界面文案**：本地二进制内未见自绘授权引导文案；下方提供现代 macOS 对应「输入监听」系统权限开关界面的同序列参照。

![阶段 3 实景（同序列真实界面参照）：macOS 系统设置「输入监听（Input Monitoring）」开关引导页（提示 `Allow the applications below to monitor input from your keyboard even while using other applications.`）](../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 4：全机击键捕获与凭据落盘外传

* **行为序列与强迫交互**：
  1. 凭借 `~/Library/LaunchAgents/mac[.]Dockset[.]deman[.]plist` 实现每次登录自启常驻，持续运行于后台。
  2. 静默拦截所有应用窗口中的键盘击键与口令输入，并将捕获数据写入本地缓存文件等待后续外传（注：本地静态字符串表未提取到明文外传域名或 C2 URL）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O Universal Fat 头部与签名实测**：
  * 本地落盘文件 `Dockster` 体积为 `241,621` 字节，magic 为 `cafebabe00000002`，确认为包含 `ppc` 与 `i386` 的 Universal Fat 双架构 Mach-O 可执行文件。
  * 代码签名实测 `signed = false`、`adhoc = false`，证书数组与 Entitlements 均为空。
* **静态导入符号与系统框架**：
  * 链接框架：`Carbon`、`CoreServices`。
  * 导入关键符号：`_system`、`_popen`、`_sysctl`、`_dlopen`。
* **高价值明文字符串实测**：
  * 自启动控制命令：`"launchctl list"`、`"launchctl load ~/Library/LaunchAgents/mac[.]Dockset[.]deman[.]plist;"`
  * 持久化目录与文件：`"Library/LaunchAgents"`、`"Library/LaunchAgents/mac[.]Dockset[.]deman[.]plist"`
  * 内嵌配置 DTD 声明：`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`
* **静态可观测边界**：本地字节实测直接证实了无签名 Universal Fat 架构、`_system`/`_popen`/`_sysctl`/`_dlopen` 导入、`Carbon`/`CoreServices` 链接以及 `launchctl load` 写入 `LaunchAgents` 的完整命令链；而具体的击键挂钩 API（如 `CGEventTap`）、TCC 权限弹窗文案及数据外传 C2 URL 未出现在静态明文字符串表中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页 URL（相关家族行为参考 Intego 对 `OSX.Dockster` 的公开披露及 Objective-See 恶意样本数据集）。
* **真实下载样本**：
  * **样本池来源**：Objective-See macOS Malware Collection（`Dockster.zip`，归档密码 `infect3d`）
  * **主载荷 SHA-256**：`8da09fec9262d8bbeb07c4e403d1da88c04393c8fc5db408e1a3a3d86dddc552`
  * **归档包 SHA-256**：`8829cc11925c26e3c1ee00498e38749442886c00d5f11338e5a25e414277b9b6`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Dockster_8da09fec9262_Dockster.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Dockster_8da09fec9262d8bb.bin`
