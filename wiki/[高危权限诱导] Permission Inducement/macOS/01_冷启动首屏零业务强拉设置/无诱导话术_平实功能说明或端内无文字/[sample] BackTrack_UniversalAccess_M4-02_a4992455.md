# [sample] BackTrack 原生 NSAlert 诱导开启辅助功能与输入监听样本（a4992455）

* **攻击类型**：高危权限诱导 · 原生 AppKit `NSAlert` 诱导授权 Universal Access（辅助功能 / 输入监听）与商业键盘记录（macOS）
* **活跃时间与地区**：Objective-See macOS Malware Collection 收录样本（档案编号 `M4-02`） · macOS 桌面平台 · 单包实测样本
* **涉事软件与样本**：
  * **软件名与可执行体**：`BackTrack`（内部可执行路径 `BackTrack/BackTrack`，101,248 字节单文件 Mach-O，归因 Modesitt Software 商业键盘记录软件）
  * **签名与授权状态**：无内嵌签名证书（`code_sig.signed = false`，`certs` 与 `entitlements` 均为空）
  * **内置外链**：`http://www.modesittsoftware.com/purchase.html`、`http://www.apple.com`
  * **SHA-256**：外层归档 `BackTrack.zip` 为 `a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718`；内层二进制 `BackTrack/BackTrack` 为 `1996ddc461861c59034fae84a4db45788d9f3b3e809389d36800d194dab138bd`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/BackTrack_a499245509baddea.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以商业工具外衣投递极简未签名 Mach-O

* **行为序列与强迫交互**：
  1. 样本以 31 KB 的 `BackTrack.zip` 压缩包形态投递，内部仅含 `BackTrack/BackTrack`（101,248 字节单一二进制）与 195 字节说明文本 `readme.txt`（档案整理者附注了 MacUpdate 与 VirusTotal 链接），不依赖任何 `osascript`、Shell 脚本、WebView 或二阶段远程载荷。
  2. 程序不伪装为系统内置进程，而是以商业键盘记录工具 `BackTrack` 的身份呈现，并在二进制字符串中内置厂商购买页面 `http://www.modesittsoftware.com/purchase.html` 与 `http://www.apple.com` 链接作为产品合法性背书。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：原生 `NSAlert` 弹窗诱导前往系统偏好设置开启辅助功能/输入监听

* **行为序列与强迫交互**：
  1. 程序启动后，直接调用原生 AppKit `NSAlert` 模态弹窗，告知用户必须先在系统偏好设置的 Universal Access（辅助功能 / 输入监听）面板中放行权限，软件才能执行文本记录功能。
  2. 随后调用 `NSWorkspace`（符号表包含 `.objc_class_name_NSWorkspace`）自动打开系统偏好设置对应的辅助功能/隐私授权面板，引导用户手动勾选 `BackTrack` 条目，完成「弹窗提示 → 自动跳转系统设置 → 诱导手动勾选」闭环。
* **真实诱骗原话 / 界面文案**：

> **【Objective-See M4-02 档案记录的 `NSAlert` 原版引导片段】**
> * `"...Universal Access System Preferences panel before BackTrack can log text, or uncheck"`（……在 BackTrack 能够记录文本之前，需先在通用接入/辅助功能系统偏好设置面板中勾选授权，或取消勾选）
> *(注：该逐字引导句源自 `M4-02` 家族档案记录，未在本地极简二进制的可读明文字符串表中直接复现。)*

![阶段 2 实景（macOS 系统设置「输入监听 Input Monitoring」权限页参照）：引导用户在系统「隐私与安全性 → 输入监听」面板手动勾选授权开关以允许全局监听键盘输入](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 3：全局键盘与剪贴板捕获及登录项持久化

* **行为序列与强迫交互**：
  1. 用户在系统面板手动勾选授权后，`BackTrack` 获得跨进程文本输入监听与设备控制级能力，并结合 `.objc_class_name_NSPasteboard` 读取系统剪贴板内容，同步捕获所有前台窗口中的击键文本与口令输入。
  2. 记录内容通过 `writeToFile:atomically:` 写入本地文件（二进制链接 `CoreData` 框架用于本地存储）。同时调用 `LSSharedFileList` 系列 API（`_LSSharedFileListCreate`、`_LSSharedFileListInsertItemURL`、`_kLSSharedFileListSessionLoginItems`）将自身写入系统登录项实现开机自启，并通过 `_kLSSharedFileListItemHidden`、`_kLSSharedFileListItemCopyDisplayName` 与 `_kLSSharedFileListItemRemove` 维持隐藏状态并管理登录项条目。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯原生单文件 Mach-O 结构与静态边界**：
  * `BackTrack/BackTrack` 为 `101,248` 字节单文件 Mach-O（含 21 个 load command、1,123 个符号），无内嵌签名（`code_sig.signed = false`、`certs = []`）、无 `entitlements`、无嵌套脚本或 HTML/WebView 资源。
  * 本地静态字符串提取直接命中 `writeToFile:atomically:`、`http://www.apple.com` 与 `http://www.modesittsoftware.com/purchase.html`；前文所述的 `NSAlert` 弹窗逐字指引句未在当前离线静态字符串表中直接出现，需结合 AppKit 资源反汇编或动态运行观测确认。
* **ObjC 类名与持久化 API 符号表锚点**：
  * **原生弹窗与设置跳转**：`.objc_class_name_NSAlert`、`.objc_class_name_NSWorkspace`（链接 `AppKit`、`Carbon`、`CoreServices` 框架）。
  * **剪贴板与本地落盘**：`.objc_class_name_NSPasteboard`、`writeToFile:atomically:`（链接 `CoreData` 框架）。
  * **登录项自启与隐藏状态维护**：`_LSSharedFileListCreate`、`_LSSharedFileListInsertItemURL`、`_kLSSharedFileListSessionLoginItems`、`_kLSSharedFileListItemHidden`、`_kLSSharedFileListItemCopyDisplayName`、`_kLSSharedFileListItemRemove`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立安全厂商长篇事件报告；归档随包 `readme.txt` 内记录有以下参考链接：
    * [MacUpdate: BackTrack (13705)](https://www.macupdate.com/app/mac/13705/backtrack)
    * [VirusTotal 文件分析记录 (1996ddc4)](https://www.virustotal.com/#/file/1996ddc461861c59034fae84a4db45788d9f3b3e809389d36800d194dab138bd/)
* **真实下载样本**：
  * 来源：Objective-See macOS Malware Collection（档案 `M4-02`）
  * 归档 ZIP SHA-256：`a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718`
  * 内层 Mach-O SHA-256：`1996ddc461861c59034fae84a4db45788d9f3b3e809389d36800d194dab138bd`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/BackTrack_a499245509baddea.zip`
  * 本地关联样本路径：[BackTrack.zip](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/BackTrack.zip)
