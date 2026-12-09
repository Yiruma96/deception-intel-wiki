# [sample] macOS_LamePyre_AutomatorDiscordSpy_3952499a（OSX.LamePyre 伪装 DiscordApp 借 Automator 隐身与屏幕监控实样）

* **攻击类型**：高危权限诱导 · 伪装知名社交软件的 Automator 隐身间谍软件（无 Dock 后台潜伏 + 屏幕录制权限索取 + 定时截屏外传）
* **活跃时间与地区**：在野捕获样本（Objective-See 公开恶意软件归档库收录，档案核验日期 2026-12-07） · 面向 macOS 社交与研发办公用户 · 原文未披露具体感染量与涉案金额
* **涉事软件与样本**：伪装应用 `DiscordApp.app`（`CFBundleName = DiscordApp`，归档内伪装系统 Automator 命名空间 `CFBundleIdentifier = com.apple.automator.DiscordApp`，并设置 `LSUIElement = True` 隐藏 Dock 与菜单栏图标）；解包主执行载荷为 Automator `Application Stub`（64 位小端 Mach-O，魔数 `cffaedfe07000001`，`69,308` 字节，无代码签名 `signed=false`、`certs=[]`）；恶意家族 `OSX.LamePyre`；关联裸 IP PHP 回传端点 `37[.]1[.]221[.]204/handler.php?uid=`；主载荷 SHA-256 `3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c`；原始归档 `LamePyre.zip` SHA-256 `487a1466002b848129b93878adb23ee9f86aab879c6a22f37c37a38f64b2eefd`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.LamePyre_3952499a96ee_LamePyre.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.LamePyre_3952499a96ee1ce4.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 Discord 工具投递与 Automator 外壳打包

* **行为序列与强迫交互**：
  1. 攻击者以热门语音社交工具 **Discord** 为伪装目标，构造名为 `DiscordApp.app` 的恶意 macOS 应用包。
  2. 攻击者并非自行编写独立原生客户端，而是直接复用 macOS 系统内置的 **Automator 应用壳（`Application Stub`，69,308 字节）**作为可执行入口，将真实恶意逻辑封装于 Automator 工作流（`Document.wflow`）与包配置文件中，借官方自动化工具外壳降低安全初筛警惕。
* **真实诱骗原话 / 界面文案**：原文未披露初始下载或诱导执行页面的具体文字话术。

![阶段 1 实景（同行为序列参照截图）：攻击者利用终端辅助命令或开发者工程伪装步骤诱导目标运行无签名工具并输入密码的界面参考](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：后台代理隐身运行与异常系统提示伪装

* **行为序列与强迫交互**：
  1. 根据样本归档资料与同族行为记录，`DiscordApp.app` 在配置中使用了 `com.apple.automator.DiscordApp` 标识并开启 `LSUIElement=True`，运行后不在 Dock 栏和菜单栏显示应用图标，实现无主窗口静默潜伏。
  2. 二进制内部链接 `Automator`、`Cocoa` 与 `AppKit` 框架，启动后通过 `loadWorkflowAtPath:error:` 与 `runWorkflowAtPath:withInput:error:` 加载执行内嵌工作流，并可调用 `NSWorkspace` 的 `launchApplicationAtURL:options:configuration:error:` 拉起目标应用；若工作流加载出错，则通过 `NSAlert` 的 `alertWithError:` 与 `runModal` 弹出原生系统错误框伪装成正常软件故障。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为机制）】**
> * 伪装成 Discord 相关工具运行，在后台隐藏 Dock 图标静默执行 Automator 工作流，或以「屏幕共享 / 聊天截图功能需要授权」及原生 `NSAlert` 报错弹窗掩护其后台权限需求。

#### 阶段 3：诱导授予「屏幕录制」等高危 TCC 权限

* **行为序列与强迫交互**：
  1. 为获取桌面窗口全量截屏能力，恶意工作流或关联组件需触发 macOS 系统「屏幕录制（Screen Recording）」及辅助控制类 TCC 授权提示。
  2. 借助 `DiscordApp` 社交沟通与屏幕共享的合理化语境，引导受害者在系统隐私设置中勾选放行屏幕录制权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱导授权的逐字 UI 文案。

![阶段 3 实景（同行为序列参照截图）：macOS 应用权限引导界面示例，提示用户前往系统偏好设置开启 Screen Recording（屏幕录制）与 Accessibility（辅助功能）授权](../../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 4：定时静默截屏与裸 IP C2 外传

* **行为序列与强迫交互**：
  1. 根据 Objective-See 归档记录及同族报告，工作流通过 `osascript` 与截屏机制定时捕获受害者桌面画面（包括 Discord 会话及其他前台窗口内容）。
  2. 采集到的屏幕截图通过 HTTP 请求持续回传至硬编码裸 IP PHP 服务端点 `37[.]1[.]221[.]204/handler.php?uid=`，完成长期桌面监视。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 实体与签名特征**：
  * 本地解包实体 `Application_Stub`：体积 `69,308` 字节，64 位小端 Mach-O（魔数 `cffaedfe07000001`），`signed=false`、`certs=[]`（无代码签名证书链）。
  * 链接系统框架：`Automator`、`Cocoa`、`AppKit`。
* **Objective-C 类与方法符号（实测二进制导出）**：
  ```objc
  // 导入原生 UI 与应用拉起类
  _OBJC_CLASS_$_NSAlert
  _OBJC_CLASS_$_NSWorkspace

  // Automator 工作流调度、弹窗与拉起方法
  - loadWorkflowAtPath:error:
  - runWorkflowAtPath:withInput:error:
  - runWorkflowWithPropertyList:fromPath:withInput:error:
  - runModal
  - alertWithError:
  - launchApplicationAtURL:options:configuration:error:
  ```
* **静态与动态分析边界**：对解包单文件 `Application_Stub` 的字节分析证实了其未签名 64 位 Mach-O 形态、Automator 工作流加载方法及 `NSAlert`/`NSWorkspace` 调用链；由于 Automator 应用的实际脚本逻辑与隐身配置通常存放在同包 `Contents/Info.plist` 与 `Contents/Resources/Document.wflow` 中，`CFBundleIdentifier=com.apple.automator.DiscordApp`、`LSUIElement=True`、`osascript` 截屏逻辑及 `37[.]1[.]221[.]204/handler.php?uid=` 回传端点系依据 `LamePyre` 原始归档包资料与同族分析记载，未直接内嵌在 `Application_Stub` 单二进制字符串表中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样静态逆向分析档案，未附外部独立网页报道链接（原始样本源自 Objective-See 公开恶意软件样本归档库）。
* **真实下载样本**：
  * 样本池：Objective-See 公开恶意软件归档（`LamePyre.zip`）
  * 完整 SHA-256（`Application_Stub` 主载荷）：`3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c`
  * 原始归档 SHA-256（`LamePyre.zip`）：`487a1466002b848129b93878adb23ee9f86aab879c6a22f37c37a38f64b2eefd`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.LamePyre_3952499a96ee_LamePyre.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.LamePyre_3952499a96ee1ce4.bin`
    * 本地解包实体路径：[Application_Stub](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3952499a96ee1ce4/Application_Stub)
