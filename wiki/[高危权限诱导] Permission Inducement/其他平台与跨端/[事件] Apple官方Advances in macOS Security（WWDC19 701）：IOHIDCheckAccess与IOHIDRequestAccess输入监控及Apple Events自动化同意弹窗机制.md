# [事件] Apple官方Advances in macOS Security（WWDC19 701）：IOHIDCheckAccess与IOHIDRequestAccess输入监控及Apple Events自动化同意弹窗机制

* **攻击类型**：高危权限诱导 · macOS 输入监控（Input Monitoring）、辅助功能（Accessibility）合成事件注入及 Apple Events 跨应用自动化（TCC 同意弹窗）滥用
* **活跃时间与地区**：WWDC19（2019 年 6 月发布；针对 macOS Mojave 10.14.5 与 macOS Catalina 10.15 安全机制，其中 2019-06-01 后构建或签名的新软件强制要求公证；文档整理时间：2026-12） · 全球 · 原文为 Apple 官方 WWDC19 Session 701 技术演讲全文，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉及 Apple macOS 系统安全机制 Gatekeeper（Quarantine 隔离、LaunchServices、Notarization 公证）、TCC（Transparency, Consent, and Control）隐私授权框架、Privacy Preferences Policy Control（PPPC）MDM 载荷及 `tccutil`；核心 API 与常量包括 `IOHIDCheckAccess`、`IOHIDRequestAccess`（`kIOHIDRequestTypeListenEvent`、`kIOHIDRequestTypePostEvent`）、`CGEventTapCreate`（`listenOnly` / `defaultTap`）、`CGDisplayStream`、`CGWindowListCreateImage`、`CGWindowListCopyWindowInfo`、`AEDeterminePermissionToAutomateTarget`（`askUserIfNeeded`）、`NSEvent.addLocalMonitorForEvents`、`NSApplication.sendEvent`、`NSFileCoordinator` / `NSFilePresenter`、`NSOpenPanel` / `NSSavePanel`、`FileManager`（`trashItem`）及 `Info.plist` 用途声明键 `NSAppleEventsUsageDescription`；攻击场景涉及伪装为输入法增强、全局快捷键、截图贴图工具或假冒浏览器升级/网络插件的 macOS 恶意软件（目标受控应用常为 Finder、Safari、Terminal、Mail、System Events 等）；无关联恶意二进制样本 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：突破或配合 Gatekeeper 外层校验并触发隐私保护边界

* **行为序列与强迫交互**：
  1. 在 macOS Catalina 中，Apple 采用“纵深防御（Defense in Depth）”双层架构：外层为 Gatekeeper，内层为用户隐私保护（User Privacy Protection / TCC）。
  2. 传统 Gatekeeper 仅对通过 LaunchServices（如 Finder、Dock、`NSWorkspace`、文档关联或 URL 打开）首次启动的隔离（Quarantined）软件进行恶意内容扫描、签名篡改校验、本地策略核验（App Store 或 Developer ID 签名，且自 macOS 10.14.5 与 Catalina 起对 2019-06-01 后构建或签名的新软件强制要求 Notarization 公证）与首次启动确认提示。
  3. 针对通过 `NSTask`、`exec`、`posix_spawn`、`NSBundle` 或 `dlopen` 等非 LaunchServices 路径加载的代码，Catalina 将 Gatekeeper 策略扩展至所有隔离软件及全量软件的已知恶意内容扫描（独立可执行文件/动态库不弹窗提示，Bundle 应用仍弹出首次启动提示）。恶意应用一旦借合法签名/公证或诱导用户放行绕过 Gatekeeper，仍会受到内层 TCC 用户隐私保护的阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：WWDC19 Session 701《Advances in macOS Security》纵深防御架构图，展示 Gatekeeper 外层防线与 User Privacy Protection 用户隐私保护双层隔离模型](../../assets/report_screenshots/p1_perm/developer-apple-com-eaffd8190d_8a9c13df.png)

#### 阶段 2：静默探测输入监控与辅助功能权限状态并拉起系统引导框

* **行为序列与强迫交互**：
  1. 伪装为“输入法增强”“全局快捷键”或“截图贴图工具”的 macOS 恶意应用启动后，先调用 `IOHIDCheckAccess` 并传入 `kIOHIDRequestTypeListenEvent` 静默检测应用是否已获全局键盘监听（Input Monitoring）授权，或传入 `kIOHIDRequestTypePostEvent` 检测是否已获合成事件注入（Accessibility 辅助功能）授权——该探测过程不会触发任何系统弹窗。
  2. 确认未获授权后，恶意应用调用 `IOHIDRequestAccess`（无需先创建 Event Tap 或发送事件即可直接拉起审批引导框），或者直接调用 `CGEventTapCreate`（`listenOnly` 或 `defaultTap`）、`CGDisplayStream`、`CGWindowListCreateImage`。系统首次拒绝该调用并使其返回 `nil`，同时弹出授权引导对话框，提示用户前往“系统偏好设置 → 安全性与隐私（Security & Privacy）”面板勾选放行该应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：以功能借口诱导勾选隐私面板并连环触发 Apple Events 自动化弹窗

* **行为序列与强迫交互**：
  1. 在屏幕录制（Screen Recording）、输入监控（Input Monitoring）、辅助功能（Accessibility）或完全磁盘访问权限（Full Disk Access，在 Catalina 中被拒绝访问的辅助可执行文件会被系统预先以未勾选状态自动填入列表）等需要用户手动前往偏好设置勾选的环节，恶意界面向用户展示诱导性指引。
  2. 与此同时，恶意应用尝试通过 AppleScript 或原始 Apple Events 操控其他高价值应用（如 Finder、Safari、Terminal 或 Mail），或显式调用 `AEDeterminePermissionToAutomateTarget`（传入 `askUserIfNeeded = true`）触发阻塞式的 Apple Events 跨应用自动化同意弹窗，迫使用户连环点选“允许”以消除弹窗或“激活完整功能”。
  3. 针对受保护文件目录（桌面、文稿、下载、iCloud Drive、第三方云盘、可移动存储卷及网络卷），若应用不走 `NSOpenPanel` / `NSSavePanel`、Finder 双击或拖拽等基于“用户意图（User Intent）”的单文件授权路径，直接读取现有文件亦会阻塞当前调用线程并触发目录级同意弹窗（点击“Don't Allow”后系统会在 Console 记录 Sandbox violation 堆栈）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原有安全分析档案转述称，伪装工具类恶意界面常在系统弹窗前后叠加诱导文案，以支持快捷键呼出与自动保存等功能为借口，引导用户在自动化弹窗中点击允许，并在系统设置的输入监控列表中勾选本应用。（注：WWDC19 Session 701 官方演讲全文仅阐述系统 API 与弹窗机制，未收录在野恶意软件原话。）

#### 阶段 4：实施全局击键窃密、合成事件劫持与跨应用自动化收割

* **行为序列与强迫交互**：
  1. 一旦用户授予 Input Monitoring 权限，恶意进程即可借 `CGEventTapCreate`（`listenOnly` 模式）在后台持续捕获用户向其他前台应用输入的全部按键事件，窃取银行账户详情、联系人信息、登录密码及敏感凭证。
  2. 若恶意进程获得 Accessibility（辅助功能）授权，可通过将 `CGEventTapCreate` 参数由 `listenOnly` 改为 `defaultTap` 来篡改系统事件流，并配合 `kIOHIDRequestTypePostEvent` 注入合成键盘/鼠标事件（Apple 演讲明确警示：由于用户同意弹窗、基于 `NSOpenPanel`/`NSSavePanel` 的用户意图推断以及其他安全提示均依赖真实用户输入，合成事件权限等同于代理用户操控界面）。此外，在 Catalina 中 `NSOpenPanel`/`NSSavePanel` 已改为进程外（out-of-process）托管，应用无法再以编程方式调用 OK 方法代用户确认或通过 `NSOpenSavePanelDelegate` 篡改用户选定路径。
  3. 若用户同时批准了 Apple Events 自动化权限或 Full Disk Access，恶意应用即可通过 AppleScript 远程操控 Terminal 执行命令、读取 Safari 网页窗口与浏览历史、访问 Mail/Messages 数据库，甚至枚举用户以为已删除的废纸篓（Trash）中的敏感文件（Catalina 起枚举废纸篓及其内容需 Full Disk Access，而应用仅可免授权访问自身通过 `FileManager.trashItem` 移入废纸篓的文件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键系统 API 与权限映射矩阵**（摘自 WWDC19 Session 701 官方披露）：
  * **输入监控（Input Monitoring）与本地事件隔离**：
    * 仅监控自身应用内部事件：`NSApplication.sendEvent`（子类化重写）或 `NSEvent.addLocalMonitorForEvents`（无需 TCC 隐私授权）。
    * 全局监听其他应用按键：`CGEventTapCreate`（`listenOnly`）——首次未授权时返回 `nil` 并弹出“安全性与隐私”引导框。
    * 静默探活与主动拉起弹窗：`IOHIDCheckAccess(kIOHIDRequestTypeListenEvent)`（无弹窗检测状态）、`IOHIDRequestAccess(kIOHIDRequestTypeListenEvent)`（无需先建 Tap 即可直接触发授权引导）。
  * **辅助功能（Accessibility）与合成事件注入**：
    * 篡改全局事件流与注入合成输入：`CGEventTapCreate`（将 `listenOnly` 替换为 `defaultTap`）或合成按键释放/按下事件；未授权时合成事件会被系统直接丢弃并提示前往“安全性与隐私 → 辅助功能”授权。
    * 权限状态检查与请求：`IOHIDCheckAccess(kIOHIDRequestTypePostEvent)` / `IOHIDRequestAccess(kIOHIDRequestTypePostEvent)`。
  * **屏幕录制（Screen Recording）与窗口元数据过滤**：
    * `CGDisplayStream`、`CGWindowListCreateImage`（读取非本应用窗口内容，排除桌面背景图与菜单栏；首次未授权返回 `nil` 并弹引导框）。
    * `CGWindowListCopyWindowInfo`（永不触发授权弹窗，但未获屏幕录制预批准时自动过滤剥离包含敏感 URL/账户名的 `kCGWindowName` 窗口名称与共享状态字段）。
  * **Apple Events 跨应用自动化控制**：
    * `AEDeterminePermissionToAutomateTarget`（传入目标应用如 Keynote 与 `askUserIfNeeded = true`）：返回 `OSStatus` 指示是否允许发送、是否会触发确认弹窗或目标是否未运行；若触发弹窗会阻塞当前调用线程（不可在主线程同步调用），且需在 `Info.plist` 中配置用途说明（如 `NSAppleEventsUsageDescription`）。
    * 豁免边界：部分不涉及隐私敏感数据的基础操作已通过 `NSWorkspace` API 暴露，可免弹窗执行。
  * **受保护文件与用户意图（User Intent）机制**：
    * 目录级同意弹窗（同步阻塞调用线程）：Desktop、Documents、Downloads、iCloud Drive、第三方云存储、可移动磁盘（USB/外置硬盘）与网络卷；仅读已有文件时触发，创建新文件不触发；支持在 `Info.plist` 中配置 Purpose Strings。
    * 关联附属文件（Sidecar files）免弹窗扩展：`CFBundleDocumentTypes` 中设置 `NSIsRelatedItemType = true`，通过 `NSFilePresenter`（设置 `primaryPresentedItemURL` 与 `PresentedItemURL`）配合 `NSFileCoordinator.coordinate` 在同路径不同扩展名场景下延续用户意图授权。
    * 调试与企业管控工具：开发期可使用 `tccutil` 命令行工具配合左侧服务名重置 TCC 弹窗状态；企业环境通过 MDM 的 `Privacy Preferences Policy Control`（PPPC）载荷统一下发扩展服务权限配置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Advances in macOS Security - WWDC19 - Videos - Apple Developer](https://developer.apple.com/videos/play/wwdc2019/701)
