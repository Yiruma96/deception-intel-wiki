# [sample] macOS PerfectKeylog（Blazing Keylogger）精简 PowerPC Mach-O 键录器诱导系统设置授权与 LaunchAgents 驻留实样

* **攻击类型**：高危权限诱导 · macOS 辅助功能 / 输入监听授权诱导与 `LaunchAgents` 持久化键盘记录
* **活跃时间与地区**：早期经典商业 / 在野 macOS 键盘记录器家族（Objective-See 公开恶意样本库收录归档） · 全球范围（macOS 桌面端，面向个人与开发者环境） · 单一可执行实样体积 `25,356` 字节（约 25.4 KB）
* **涉事软件与样本**：
  * **恶意家族 / 样本名**：`PerfectKeylog`（又名 `Blazing Keylogger`）
  * **样本形态与架构**：32 位大端 PowerPC Mach-O 单架构可执行文件（`magic = fe ed fa ce`，`cputype = 0x00000012` / `CPU_TYPE_POWERPC`，非 Fat 通用容器），`signed = false`（无代码签名证书与 Entitlements）
  * **目标持久化路径与标识**：`Library/LaunchAgents/com[.]BT[.]BPK[.]plist`
  * **高敏系统能力与诱导面板**：引导开启 `System Preferences` → `Universal Access`（现 `Privacy & Security` → `Accessibility` / `Input Monitoring` 输入监听）
  * **主载荷 SHA-256**：`aa890868e1888be4e515be2dc11eca546e1c9dea40b09a01e1408f25b42e5733`
  * **归档包 SHA-256**：`6f8964f94fafc0953ad03dedcb7d75a9b72cddcfb5bcb1ab9a4872210fe7d3d1`（`PerfectKeylog (Blazing Keylogger).zip`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PerfectKeylog_aa890868e188_PerfectKeylog (Blazing Keylogger).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PerfectKeylog_aa890868e1888be4.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递与弱签名绕过启动

* **行为序列与强迫交互**：
  1. 攻击者分发仅 `25,356` 字节的超轻量单架构 PowerPC Mach-O 可执行文件 `PerfectKeylog`（源自 `Blazing Keylogger` 家族），通常借助旧版工具、破解软件或开发辅助组件名义投递。
  2. 样本无代码签名且无 Entitlements 权限声明，利用极简体积与传统原生二进制结构降低静态特征检出率，在早期或老架构兼容环境中诱导受害者直接双击或通过终端命令运行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以“老软件/破解工具”或终端辅助安装步骤弱化用户安全警惕，诱导用户在未核验签名的情况下启动执行并放行后续权限配置。

![阶段 1 实景（本机实拍 · 同行为序列参照）：面向开发者的终端安装命令引导与系统授权框叠加诱导界面（Jamf 引导页示例：深色终端窗口上方弹出黄色警告三角 Installer 密码框，页面下方列出复制安装命令、终端粘贴回车、输入设备密码三步引导）](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：借系统设置引导诱导授予辅助功能 / 输入监听权限

* **行为序列与强迫交互**：
  1. 样本静态链接 `AppKit`、`ApplicationServices`、`Cocoa`、`CoreFoundation`、`CoreServices`、`Foundation`，并导入 `.objc_class_name_NSWorkspace` 用于调起或跳转系统设置面板。
  2. 程序内含 `system preferences` 与 `Universal Access`（现代 macOS 对应 `Privacy & Security` → `Accessibility` / `Input Monitoring`）面板引导字符串，将高危键盘监控权限包装为软件正常运行的前置步骤，诱导受害者手动前往系统设置列表勾选授权本程序。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗或文本提示引导用户打开「系统偏好设置 > Universal Access」（现「隐私与安全性 > 辅助功能 / 输入监听」）面板并为本程序勾选授权，界面按钮通常设为「打开系统偏好设置」或「继续」，将该高危权限包装成软件正常使用的必要前置步骤（注：本样本为无独立图形资源的精简二进制，二进制中仅检出 `system preferences` 与 `Universal Access` 片段，完整引导句式来自同家族交互特征）。

![阶段 2 实景（本机实拍 · 同行为序列官方系统界面参照）：macOS 系统设置「隐私与安全性 → 输入监听（Input Monitoring）」页，提示允许下方应用在使用其他应用时监听键盘输入，红框与红色箭头标注勾选开启对应服务开关](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 3：`LaunchAgents` 持久化驻留与持续键录窃密

* **行为序列与强迫交互**：
  1. 获授辅助功能/输入监听控制权后，程序利用系统面板持久化与用户态启动项机制实现防撤权与开机自启。
  2. 样本静态字符串实测包含 `Library/LaunchAgents/com[.]BT[.]BPK[.]plist`，通过在用户 `LaunchAgents` 目录写入配置实现登录后自动驻留后台。
  3. 作为商业与在野键盘记录器家族 `PerfectKeylog` 的典型闭环，进程在后台持续捕获跨窗口键盘输入与明文口令并落盘留存，供本地取回或进一步窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制格式与极简体积特征**：
  * 磁盘实测大小为 `25,356` 字节，文件头魔数为 `fe ed fa ce`，其后 `cputype = 0x00000012`（`18` / `CPU_TYPE_POWERPC`），确认为 32 位大端 PowerPC Mach-O 单架构二进制（非 Fat 通用容器，亦非脚本文档）。
  * 与数十 MB 级的 Go/Electron 后门不同，该实样以不足 26 KB 的极简原生二进制完成键录与驻留，证明无法依赖文件体积下限过滤端侧窃密样本。
* **符号导入、系统框架与持久化字符串实证**：
  * 代码签名状态为 `signed = false`，未携带开发者签名证书链与任何 Entitlements。
  * 链接系统框架：`AppKit`、`ApplicationServices`、`Cocoa`、`CoreFoundation`、`CoreServices`、`Foundation`。
  * 导入表检出 `.objc_class_name_NSWorkspace`（用于打开并跳转至系统偏好设置面板）；高价值字符串实测包含 `system preferences`、`Universal Access` 面板引导片段及持久化路径 `Library/LaunchAgents/com[.]BT[.]BPK[.]plist`。
* **静态分析边界说明**：
  * `system preferences`、`Universal Access` 字符串、`NSWorkspace` 导入及 `Library/LaunchAgents/com[.]BT[.]BPK[.]plist` 路径均来自二进制静态提取；但 `CGEventTap` 等具体键盘事件挂钩 API 未直接出现在导入符号表中，完整弹出提示文本与键录外传/落盘逻辑基于同家族行为特征归纳，且受限于早期 PowerPC 单架构形态，部分旧版元数据索引未能直接提取全部明文资源。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地归档恶意实样深度静态逆向分析档案，无独立外部网页报告。
* **真实下载样本**：
  * **主载荷 SHA-256**：`aa890868e1888be4e515be2dc11eca546e1c9dea40b09a01e1408f25b42e5733`
  * **归档包 SHA-256**：`6f8964f94fafc0953ad03dedcb7d75a9b72cddcfb5bcb1ab9a4872210fe7d3d1`（来源池：`ObjectiveSee_Local`）
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PerfectKeylog_aa890868e188_PerfectKeylog (Blazing Keylogger).zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PerfectKeylog_aa890868e1888be4.bin`
  * **本地解包与原始归档路径**：
    * [PerfectKeylog](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/aa890868e1888be4/PerfectKeylog)（`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\aa890868e1888be4\PerfectKeylog`）
    * [PerfectKeylog (Blazing Keylogger).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/PerfectKeylog%20(Blazing%20Keylogger).zip)（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PerfectKeylog (Blazing Keylogger).zip`，解压密码 `infect3d`）
