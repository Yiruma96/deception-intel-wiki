# [sample] 朝鲜 BlueNoroff RustBucket 假内部 PDF 阅读器 macOS 样本（Internal PDF Viewer 实样）

* **攻击类型**：APT 定向鱼叉投递 · 假冒专用内部 PDF 阅读器的 macOS 多阶段应用包与 AppleScript/Mach-O 植入链
* **活跃时间与地区**：历史样本池归档（`ObjectiveSee_Local` / `MalwareBazaar`） · 归属关联朝鲜 BlueNoroff（APT38）`RustBucket` 活动序列 · 原档案未披露具体受害地区、发案数量与涉案金额
* **涉事软件与样本**：伪装应用 `Internal PDF Viewer.app` · 实测落盘主载荷 `Internal PDF Viewer`（`215,488` 字节 Universal Fat Mach-O，SHA-256：`e74e8cdf887ae2de25590c55cb52dad66f0135ad4a1df224155f772554ea970c`） · 签名与权限：`ad-hoc` 签名，`CodeDirectory signing_id=com.apple.pdfViewer`，Entitlements 含 `com.apple.security.app-sandbox` 与 `com.apple.security.get-task-allow` · 归档关联结构含 Stage 1 `Contents/MacOS/applet`、`Contents/Resources/Scripts/main.scpt`（编译态 AppleScript）及 `Contents/_CodeSignature/CodeResources`（原档案另记有参考 `Stage_3` 哈希 `9ca914b1cfa8c0ba021b9e00bda71f36cad132f27cf16bda6d937badee66c747` 与归档包哈希 `33119747bf65bd36cbd4cce4eb3834d7da1be4d323de3fa1eb1330d0ce6127d9`，本地主实样按解包字节对应 `e74e8cdf...`） · 归属家族 `RustBucket` · 平台 `macOS` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/RustBucket_e74e8cdf887a_RustBucket.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/RustBucket_e74e8cdf887ae2de.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：加密文档与专用内部阅读器定向诱骗

* **行为序列与强迫交互**：
  1. 攻击者围绕“加密文档无法通过系统默认预览打开，需使用专用内部 PDF 阅读器”场景展开定向鱼叉投递，提供 `Internal PDF Viewer` 应用包诱导受害者打开。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 加密 PDF 无法用系统默认预览直接打开，必须安装并运行专用的内部 PDF 阅读器（`Internal PDF Viewer`）查看。

#### 阶段 2：系统组件身份冒用与授权交互诱导

* **行为序列与强迫交互**：
  1. 实测二进制 `e74e8cdf...` 采用 `ad-hoc` 签名并将 `CodeDirectory signing_id` 设为 `com.apple.pdfViewer`，以苹果官方 PDF 阅读器命名风格冒充系统组件。
  2. 应用具备调用 `_CFUserNotificationDisplayAlert` 弹出系统级警示框的能力；据原档案 Stage 1 `Info.plist` 记录，其 AppleScript 加载器通过 `NSAppleEventsUsageDescription` 向用户请求跨应用自动化控制权限。
* **真实诱骗原话 / 界面文案**：

> **【Info.plist 权限说明文案（`NSAppleEventsUsageDescription`，原档案记录）】**
> * `"This script needs to control other applications to run."`（此脚本需要控制其他应用程序才能运行。）

#### 阶段 3：子进程拉起与后续阶段植入

* **行为序列与强迫交互**：
  1. Mach-O 主体导入 `_OBJC_CLASS_$_NSTask` 以及文件写入和属性修改接口，用于拉起外部脚本或子进程完成载荷落地与属性配置。
  2. 据原档案记录，后续阶段旨在释放原生 Rust 后门建立持久化与 C2 回连，实现监控与窃密；但在本地实测 `e74e8cdf...` 字节中明文 URL 与 C2 字符串为空，相关外联与窃密行为处于加密或后续阶段，无法由当前静态二进制直接证实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与签名配置（实样 `e74e8cdf...`，`215,488` 字节）**：
  * 文件头魔数为 `0xCAFEBABE`（Universal Fat Mach-O）；采用 `ad-hoc` 签名，实测 `signing_id` 为 `com.apple.pdfViewer`。
  * Entitlements 包含 `com.apple.security.app-sandbox` 与 `com.apple.security.get-task-allow`。
* **关键系统导入符号与静态不透明性**：
  * `LC_SYMTAB` 导入 `_CFUserNotificationDisplayAlert`（系统级弹窗接口）、`_OBJC_CLASS_$_NSTask`（子进程执行）、`writeToFile:options:error:` 及 `setAttributes:ofItemAtPath:error:`。
  * Stage 1 AppleScript 已编译为 `main.scpt`（`FasdUAS` 字节码），Stage 2 Mach-O 中无明文 URL 或 C2 域名残留，以此规避常规静态文本与网络指标扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md`）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` / `MalwareBazaar` · SHA-256：`e74e8cdf887ae2de25590c55cb52dad66f0135ad4a1df224155f772554ea970c`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/RustBucket_e74e8cdf887a_RustBucket.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/RustBucket_e74e8cdf887ae2de.bin`
