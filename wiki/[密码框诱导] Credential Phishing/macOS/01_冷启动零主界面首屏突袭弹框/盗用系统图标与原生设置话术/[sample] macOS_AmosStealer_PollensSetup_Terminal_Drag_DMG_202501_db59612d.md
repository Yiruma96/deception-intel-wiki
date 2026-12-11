# [sample] macOS AmosStealer PollensSetup_v.5.41.dmg 引导拖入 Terminal.app 绕过 Gatekeeper 实样

* **攻击类型**：凭据钓鱼（密码框诱导）· 伪装版本号 DMG 镜像引导「拖入终端执行」绕过 Gatekeeper 并触发前置模态假密码框与假损坏退场弹窗
* **活跃时间与地区**：2025-01-28 首次捕获（MalwareBazaar 归档样本）；未披露具体国家/地区与感染人数。
* **涉事软件与样本**：
  * 恶意家族：`AmosStealer` / `AMOS (AtomicStealer)`
  * 伪装安装包与内部构件：`PollensSetup_v.5.41.dmg`（压缩体积 `128,186` 字节 / 约 125 KB；HFS+ zlib 块解压体积 `1,533,952` 字节）；卷内含 3 个 Mach-O（`x86_64` + `arm64` 双架构）、分段 Base64 `bash` + `osascript` 启动脚本，以及 `Terminal.app`、`file:///System/Applications/Utilities/Terminal.app/`、`com.apple.Terminal`、`.1.dylib`、`www.app`、`libSystem.B.dylib` 引用
  * 签名与权限声明：ad-hoc 自签名（`signing_id`: `system-555549448bda4236c3aa3aabba04a8f1d0c2c115`），权限声明 `["com.apple.application-identifier"]`，无有效 Apple 商业证书
  * 样本 SHA-256：`db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9`（关联归档记录引用哈希 `3477463413390d50ba912f02bd0140955524f8f2e36bf5d74757615e014dc3dd`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_db59612d5e4f_db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_db59612d5e4fc82a.dmg`（归档留存路径：`corpus/samples/unpacked/db59612d5e4fc82a/PollensSetup_v.5.41.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装小版本号安装包投递与终端拖放交互诱导

* **行为序列与强迫交互**：
  1. 攻击者制作带有拟真小版本号的 `PollensSetup_v.5.41.dmg`（125 KB 轻量加载镜像）伪装为 Pollens 软件安装更新包诱导下载。
  2. 受害者挂载镜像后，DMG 窗口未采用传统的「拖入 Applications」布局，而是展示白底 `[ SETUP ]` 面板与右向箭头，要求用户打开 Terminal 并把左侧应用拖放至终端执行。
  3. 借助 macOS 原生 `Terminal.app` 上下文解释执行卷内脚本，彻底绕过 Finder 双击未签名应用时触发的 Gatekeeper 拦截告警。
* **真实诱骗原话 / 界面文案**：

> **【本样本实提 DMG 安装背景图文案】**
> * `"[ SETUP ]"`（【安装】）
> * `"OPEN TERMINAL, DRAG AND DROP TO INSTALL THE APP"`（打开终端，拖放以安装该应用）

![阶段 1 实景（本样本实提载荷图）：PollensSetup_v.5.41.dmg 白底安装背景图，展示 [ SETUP ] 与 OPEN TERMINAL, DRAG AND DROP TO INSTALL THE APP 引导语及向右拖放箭头](../../../../assets/samples/macos/db59612d5e4f_dmg_background.png)

#### 阶段 2：Base64 分段脚本解码与磁盘卷枚举定位

* **行为序列与强迫交互**：
  1. 用户在终端触发执行后，卷内 `bash` 启动脚本通过 `bash -c "$(echo "$funcname" | base64 -d)"` 对内置 Base64 变量进行分段解码执行。
  2. 解码前段调用 `osascript -e` 执行 `list disks` 枚举系统当前所有挂载卷，并筛选匹配卷名包含 `"PollensSetup"` 的挂载路径，随后拉起内层双架构 Mach-O 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前置模态假系统密码框索密与后台窃密

* **行为序列与强迫交互**：
  1. 载荷启动后在展示任何正常应用主界面之前，先行弹出高仿 `System Preferences` 模态密码框，借系统更改或安装辅助组件名义套取用户开机口令。
  2. 参照 AMOS 家族同序列动态行为，拿到口令后在后台采集系统钥匙串、浏览器凭据与加密钱包文件并外传（注：本样本内层 Mach-O 静态字符集未明文暴露 C2 URL 与完整后段弹窗文本）。
* **真实诱骗原话 / 界面文案**：

> **【同家族前置模态索密弹窗参照文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。键入您的密码以允许此操作。）
> * `"Required App Helper. Please enter..."`（需要应用辅助程序。请输入……）

![阶段 3 实景（同序列真实界面参照）：启动后首屏即弹出的 System Preferences wants to make changes. Type your password to allow this. 前置模态密码框，借系统设置名义索取开机口令](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：伪造「应用已损坏建议推出映像」尾窗退场掩护

* **行为序列与强迫交互**：
  1. 凭据收割与后台窃密完成后，恶意程序主动弹出伪造的 macOS 深色系统损坏告警窗，谎称应用已损坏无法打开并引导用户点击「推出磁盘映像（Eject Disk Image）」，诱使用户自行清理镜像并误以为只是安装包损坏，掩盖后台已完成静默窃密的事实。
* **真实诱骗原话 / 界面文案**：

> **【同家族退场掩护假崩溃弹窗参照文案】**
> * `'"TinkaOTP" is damaged and can\'t be opened. You should eject the disk image.'`（“TinkaOTP”已损坏，无法打开。您应该推出该磁盘映像。）

![阶段 4 实景（同序列真实界面参照）：窃密完成后弹出的伪造系统损坏告警窗口，诱导用户点击 Eject Disk Image 自行卸载镜像以掩盖窃密事实](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 实提背景图与 Base64 分段脚本**：`PollensSetup_v.5.41.dmg` 实测 `128,186` 字节，zlib 块解压后体积 `1,533,952` 字节，包含 `has_bg_image=true` 背景图资产及 3 个 Mach-O。提取到的 `bash` 脚本内置 Base64 变量（前缀 `IyEvYmluL2Jhc2gKb3Nhc2NyaXB0IC1lICdvbiBydW4K...`），经 `bash -c "$(echo "$funcname" | base64 -d)"` 解码执行，前段逻辑为：
  ```applescript
  #!/bin/bash
  osascript -e 'on run ... set volumeList to list disks ... if vol contains "PollensSetup"
  ```
* **内层 Mach-O 符号与签名指纹**：内层载荷涵盖 `x86_64` 与 `arm64` 双架构（`sym_count = 40`），仅显式导入 `_system`、`_ptrace`、`_sysctl`（用于 shell 调度、反调试与运行环境探测），无 ObjC 类或方法；采用 ad-hoc 自签名（`signing_id = "system-555549448bda4236c3aa3aabba04a8f1d0c2c115"`，`entitlements = ["com.apple.application-identifier"]`，无商业签名证书）。
* **静态边界说明**：DMG 结构、实提背景图、`Terminal.app` 字符串引用（`file:///System/Applications/Utilities/Terminal[.]app/`、`com[.]apple[.]Terminal`）、Base64 磁盘卷枚举前缀及 Mach-O 符号/签名均在本样本静态字节层直接证实；被编码隔离的后段假密码框完整话术、假损坏尾窗及外传 C2 依据 AMOS 同家族行为序列补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为 MalwareBazaar 归档单包实样逆向分析档案；关联父级事件参考：`[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案`）。
* **真实下载样本**：
  * [MalwareBazaar 样本页面（SHA-256: db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9）](https://bazaar.abuse.ch/sample/db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9/)
  * 完整 SHA-256：`db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_db59612d5e4f_db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_db59612d5e4fc82a.dmg`
