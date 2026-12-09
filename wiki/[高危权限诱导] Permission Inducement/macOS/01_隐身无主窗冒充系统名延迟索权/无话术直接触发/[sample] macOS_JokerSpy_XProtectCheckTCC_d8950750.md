# [sample] macOS_JokerSpy_XProtectCheckTCC_d8950750（JokerSpy 定向后门组件 `xcc` 伪装苹果安全模块探测辅助功能与 TCC 权限实样）

* **攻击类型**：高危权限诱导 · 定向后门载荷（伪装苹果 `XProtectCheck` 系统组件探测 `Accessibility` 辅助功能、`ScreenCaptureAccess` 屏幕录制与 `Full Disk Access` 完全磁盘访问权限 + 伴生 Python 远控回连）
* **活跃时间与地区**：2023 年由安全厂商披露的定向攻击活动（Objective-See 公开恶意软件归档样本，档案核验日期 2026-12-07） · 定向 macOS 目标 · 原文未披露具体感染数量与涉案金额
* **涉事软件与样本**：恶意家族 `JokerSpy`；核心二进制路径 `JokerSpy/xcc`（Universal Fat Mach-O，`x86_64` + `arm64`，Swift/AppKit 应用，`202,400` 字节）；Ad-Hoc 临时签名标识（`CodeDirectory signing_id`）为 `XProtectCheck-55554944f74096a836b73310bd55d97d1dff5cd4`（无正式开发者证书链，权限声明包含 `com.apple.application-identifier` 与 `com.apple.security.get-task-allow`）；同套件伴生 Python 远控脚本 `sh.py` 及关联仿冒域名 `www[.]git-hub[.]me/view.php`；探测目标权限涵盖辅助功能（Accessibility）、屏幕录制（Screen Recording）及完全磁盘访问（Full Disk Access / `TCC.db`）；主载荷 `xcc` SHA-256 `d895075057e491b34b0f8c0392b44e43ade425d19eaaacea6ef8c5c9bd3487d8`；原始归档 `JokerSpy.zip` SHA-256 `eddd84b54e9eac543e3f12c45ef726f417245e0488f558c19751308a15366720`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/JokerSpy_d895075057e4_JokerSpy.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/JokerSpy_d895075057e491b3.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投递与系统组件身份伪装

* **行为序列与强迫交互**：
  1. 攻击者面向特定 macOS 目标投递 `JokerSpy` 攻击套件，其中侦察/授权检测载荷 `xcc` 以 Swift/AppKit 原生应用形式落地（Universal Fat 二进制，同时兼容 `x86_64` 与 `arm64` 架构）。
  2. 为降低安全排查与用户警惕，`xcc` 的 `CodeDirectory` 临时签名身份被设为 `XProtectCheck-55554944f74096a836b73310bd55d97d1dff5cd4`，直接冒充苹果内置恶意软件防护组件 **XProtect**。
* **真实诱骗原话 / 界面文案**：原文未披露投递阶段钓鱼邮件或下载页的具体文案。

![阶段 1 实景（同行为序列参照截图）：macOS 系统利用脚本宿主或工具修复页引导用户允许执行与授权的前置跳转交互参考](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_fda_lure.png)

#### 阶段 2：TCC 三大核心高敏权限预检与状态探测

* **行为序列与强迫交互**：
  1. `xcc` 启动后主动调用 macOS 隐私与辅助功能底层接口：通过 `_AXIsProcessTrusted` 及 Swift 方法 `XProtectCheck.checkAccessibilityPermission` 检查是否已获得辅助功能控制权，并向控制台或界面输出 `"Accessibility: YES"` 或 `"Accessibility: NO"` 状态标识。
  2. 同时调用 `_CGPreflightScreenCaptureAccess` 预检屏幕录制（Screen Recording）权限，并调用 `XProtectCheck.checkFullDiskAccessPermission` 探测 `TCC.db` 及受保护目录的完全磁盘访问权限（Full Disk Access）。
  3. 程序还会调用 `XProtectCheck.SystemIdleTime` 读取用户当前空闲时长，以研判人机交互窗口与最佳触发时机。
* **真实诱骗原话 / 界面文案**：

> **【样本静态字符串提取状态输出原文】**
> * `"Accessibility: YES"`（辅助功能：已授权）
> * `"Accessibility: NO"`（辅助功能：未授权）

#### 阶段 3：伪装安全检查引导开启系统权限

* **行为序列与强迫交互**：
  1. 当探测到目标高敏 TCC 权限尚未放行时，`xcc` 可通过 `NSWorkspace` 跳转打开 macOS 系统设置（System Settings）对应隐私面板。
  2. 按 `JokerSpy` 家族公开分析与同行为序列机制，恶意载荷以「XProtect 系统安全检查 / 协助修复权限」为由，逐项提示用户前往系统设置勾选「辅助功能（Accessibility）」「屏幕录制（Screen Recording）」与「完全磁盘访问（Full Disk Access）」（注：具体完整多句引导文案未在 `xcc` 静态字符串表内以明文硬编码）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为机制）】**
> * 借助 `XProtectCheck` 系统组件名称，以「系统安全检查 / 权限状态核验」名义引导用户在系统设置中放行辅助功能、屏幕录制与受保护目录/全盘文件访问权限。

![阶段 3 实景（同行为序列参照截图）：macOS TCC 受保护目录访问授权弹窗示例，提示应用请求访问用户桌面等敏感文件夹并引导点击 Allow 放行](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 4：伴生 Python 后门 `sh.py` 加载与远程控制

* **行为序列与强迫交互**：
  1. 在权限探测与放行后，`JokerSpy` 套件中的伴生 Python 后门组件 `sh.py` 负责与外部控制端建立通信（公开披露报告指向仿冒 GitHub 域名 `www[.]git-hub[.]me/view.php`）。
  2. 攻击者借助已获取的辅助功能、屏幕录制及完全磁盘访问权限，对受害设备实施持续截屏监控、敏感文件读取与远程命令执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与签名特征**：
  * 文件格式：2 架构 Universal Fat Mach-O（魔数 `cafebabe00000002`，包含 `x86_64` 与 `arm64` 切片），体积 `202,400` 字节；链接 `AppKit` 与 `ApplicationServices` 框架。
  * 签名与权限声明（Entitlements）：Ad-Hoc 临时签名（`adhoc=true`，无第三方可信证书链），签名 ID 为 `XProtectCheck-55554944f74096a836b73310bd55d97d1dff5cd4`；声明了 `com.apple.application-identifier` 与 `com.apple.security.get-task-allow`。
* **关键导入 API 与 Swift 符号**：
  ```text
  导入符号（LC_SYMTAB）：
  - _AXIsProcessTrusted
  - _CGPreflightScreenCaptureAccess
  - NSWorkspace（系统设置与目标应用拉起）

  Swift 内部方法符号：
  - XProtectCheck.checkAccessibilityPermission
  - XProtectCheck.checkFullDiskAccessPermission
  - XProtectCheck.SystemIdleTime
  ```
* **关键静态字符串**：`"Accessibility: YES"`、`"Accessibility: NO"`、`"ScreenCaptureAccess"`、`"TCC[.]db"`、`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`。
* **静态与动态分析边界**：本档案实证仅覆盖独立解包落盘的 `xcc` 单文件；`_AXIsProcessTrusted`、`_CGPreflightScreenCaptureAccess`、Swift `XProtectCheck.*` 符号、Ad-Hoc 伪装身份及状态字符串均在本地 `xcc` 二进制中实测证实。伴生组件 `sh.py` 及 C2 地址 `www[.]git-hub[.]me/view.php`、完整 GUI 引导长文案未内嵌于 `xcc` 单文件静态明文中，系结合 JokerSpy 套件公开分析进行关联说明。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样静态逆向分析档案，未附外部独立网页报道链接（原始样本源自 Objective-See 公开恶意软件样本归档库）。
* **真实下载样本**：
  * 样本池：Objective-See 公开恶意软件归档（`JokerSpy.zip`）
  * 完整 SHA-256（`xcc` 主载荷）：`d895075057e491b34b0f8c0392b44e43ade425d19eaaacea6ef8c5c9bd3487d8`
  * 原始归档 SHA-256（`JokerSpy.zip`）：`eddd84b54e9eac543e3f12c45ef726f417245e0488f558c19751308a15366720`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/JokerSpy_d895075057e4_JokerSpy.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/JokerSpy_d895075057e491b3.bin`
    * 本地解包实体路径：[xcc](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d895075057e491b3/xcc)
