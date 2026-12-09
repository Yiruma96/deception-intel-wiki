# [sample] macOS_Systemd_Demsty_DaemonSpoof_6b379289（OSX.Systemd/Demsty 190KB 无签名 macOS 后门：借 Linux 系统进程名 Systemd 掩护 LaunchAgents 驻留）

* **攻击类型**：高危权限诱导与隐蔽持久化 · 跨平台系统守护进程名伪装（`Systemd`）+ 无界面后台双层驻留后门
* **活跃时间与地区**：Dr.Web 早期公开披露、Objective-See 本地归档样本（具体首发时间与地区未披露） · 面向 macOS 平台 · 单个主二进制体积 `190,554` 字节
* **涉事软件与样本**：
  * **伪装进程 / 文件名**：`Systemd`（借用 Linux 核心守护进程 `systemd` 命名，在默认使用 `launchd` 的 macOS 环境中掩护存在）
  * **恶意家族**：`OSX.Systemd-Demsty`（Dr.Web 命名 `OSX.Systemd (Demsty)`）
  * **签名状态**：完全无代码签名（`signed=false`，`bin_certs=[]`，无 Entitlements）
  * **关键系统路径与 API**：`_popen`、`_system`、`launchctl`、`Library/LaunchDaemons/`、`Library/LaunchAgents/`
  * **样本 SHA-256**：`6b379289033c4a17a0233e874003a843cd3c812403378af68ad4c16fe0d9b9c4`
  * **归档 ZIP SHA-256**：`598eb1a957470e1fe198380a69eae739a3e87517c6ea77f32824d96b08cd200a`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Systemd-Demsty_6b379289033c_Systemd (Demsty).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Systemd-Demsty_6b379289033c4a17.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递与跨平台守护进程命名伪装

* **行为序列与强迫交互**：
  1. 样本以 `190,554` 字节的无签名 64 位 `x86_64` Mach-O 可执行文件形态投递，落盘文件名及进程名刻意命名为 `Systemd`（常见于破解软件或广告下载器捆绑投放）。
  2. 攻击者利用跨平台运维认知差，在基于 `launchd` 管理的 macOS 系统中冒用 Linux 核心守护进程名称 `Systemd`，试图降低用户与安全审计人员对后台陌生进程的警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（该二进制无任何 UI 框架与弹窗文案，诱骗点集中于文件/进程命名伪装）。

#### 阶段 2：无界面静默执行与系统服务权限对照

* **行为序列与强迫交互**：
  1. 静态逆向实测显示，`Systemd` 样本未链接任何 Cocoa/AppKit 界面框架（`frameworks=[]`、`objc_classes=[]`、`objc_methods=[]`），全程在后台静默运行，不主动弹出可见交互窗口。
  2. 在 macOS 同序列系统服务伪装攻击中，恶意程序常通过高仿 `com.apple.*` 服务名请求管理员密码变更，或在「Security & Privacy → Accessibility」获取辅助功能控制权以支撑跨窗操控与防撤权（下方截图为同序列系统授权与辅助功能界面机制参照）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（同序列系统授权弹窗参照）：macOS 系统授权弹窗提示「com.apple.audio.driver2 wants to make changes. Enter your password to allow this.」，利用高仿系统组件名诱导输入密码](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 实景（同序列辅助功能界面参照）：macOS 系统设置 Security & Privacy → Privacy → Accessibility 面板中伪装系统驱动名获勾选控制电脑权限](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 3：Shell 命令调用与 LaunchDaemon/LaunchAgent 持久化驻留

* **行为序列与强迫交互**：
  1. 二进制通过导入的 `_system` 与 `_popen` 函数执行 shell 命令。
  2. 结合内部嵌入的 Apple 属性列表 DTD 声明与 `launchctl`、`Library/LaunchDaemons/`、`Library/LaunchAgents/` 路径字符串，生成并写入属性列表（`.plist`）配置文件，调用 `launchctl` 注册系统级守护进程或用户级自启代理，实现长期开机驻留与隐蔽远控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与签名特征**：
  * 磁盘实样 `Systemd` 体积 `190,554` 字节，文件头魔数 `cffaedfe07000001`（`cputype=0x01000007`），确认为 64 位 `x86_64` Mach-O 可执行体。
  * 符号表共包含 `191` 个符号，无 ObjC 类与方法（`objc_classes=[]`、`objc_methods=[]`），无代码签名证书与 Entitlements（`code_sig.signed=false`、`bin_certs=[]`）。
* **高危导入符号与驻留字符串锚点**：
  * **命令执行导入符号**：`_popen`、`_system`
  * **守护进程注册与配置字符串**：
    ```text
    launchctl
    Library/LaunchDaemons/
    Library/LaunchAgents/
    http://www.apple.com/DTDs/PropertyList-1.0.dtd
    ProductName
    ```
* **静态提取边界**：上述导入符号与 `launchctl`/`LaunchDaemons`/`LaunchAgents`/DTD 字符串均由本地字节静态提取实证；具体生成的 `.plist` 标签名（label）、二阶段载荷及 C2 回连地址未在二进制明文中直接暴露。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本档案基于 Dr.Web 家族披露口径与 Objective-See 本地实样静态逆向整理）。
* **真实下载样本**：
  * **样本来源池**：`ObjectiveSee_Local`（`Systemd (Demsty).zip`）
  * **样本 SHA-256**：`6b379289033c4a17a0233e874003a843cd3c812403378af68ad4c16fe0d9b9c4`（归档 ZIP SHA-256：`598eb1a957470e1fe198380a69eae739a3e87517c6ea77f32824d96b08cd200a`）
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Systemd-Demsty_6b379289033c_Systemd (Demsty).zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Systemd-Demsty_6b379289033c4a17.bin`
    * 辅助解包留存：`corpus/samples/unpacked/6b379289033c4a17/Systemd`
