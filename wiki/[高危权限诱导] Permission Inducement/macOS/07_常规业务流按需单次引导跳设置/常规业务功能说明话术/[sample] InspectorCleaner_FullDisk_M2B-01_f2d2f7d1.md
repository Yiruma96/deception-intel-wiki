# [sample] InspectorCleaner 伪装 iMessage 附件清理工具诱导授予 macOS 完全磁盘访问权限实测分析（f2d2f7d1）

* **攻击类型**：高危权限诱导 · macOS 伪装系统清理工具绕过安全文件选择器诱导开启永久「完全磁盘访问权限（Full Disk Access）」
* **活跃时间与地区**：归档分析时间 `2026-12-06` · 针对 macOS 平台（最低系统要求 `macOS 10.10`，`x86_64` 架构）；归档包体积 4,596,954 字节（约 4.59 MB），共含 74 个包成员
* **涉事软件与样本**：伪装应用 `InspectorCleaner`（`InspectorCleaner.app`，版本 `9.5 (51)`，Bundle ID `com.InspectorCleaner.InspectorCleaner`）；代码签名 `Developer ID Application: Iryna Vorokh (KMPD66L3ST)`（`adhoc=false`，签名标识 `com.InspectorCleaner.InspectorCleaner`，`entitlements` 为空）；内嵌 `LetsMove.framework` 与 Swift 运行时库，链接 `AppKit`、`Foundation`、`Security` 框架；无明文 C2 域名；高危目标权限为 macOS TCC 完全磁盘访问权限（Full Disk Access）；样本 SHA-256 `f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/InspectorCleaner_f2d2f7d13330_f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/InspectorCleaner_f2d2f7d133309fe0.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法开发者签名伪装与磁盘清理工具投递

* **行为序列与强迫交互**：
  1. 样本以 ZIP 归档形式投递 macOS 原生应用束 `InspectorCleaner.app`，包内采用编译态 Swift 与 AppKit 构建清理工具外观，并标称版本号 `9.5 (51)` 以塑造商业工具可信度。
  2. 应用使用正式开发者证书 `Developer ID Application: Iryna Vorokh (KMPD66L3ST)` 签名（非临时自签），在未声明任何沙箱权限配置（`entitlements=[]`）的情况下规避 Gatekeeper 针对未签名应用或脚本文件的常规拦截。
* **真实诱骗原话 / 界面文案**：原文未披露投递落地页具体话术（同类 macOS 磁盘清理类诱骗通常以释放磁盘空间、清理缓存或聊天附件为由引导用户打开执行）。

![阶段 1 实景（同类机制参照）：Jamf Threat Labs 披露的「Reclaim disk space on your Mac」磁盘清理诱骗流程参照（注：本样本为原生编译态 Swift 应用，非图中的网页唤起 Script Editor 链路）](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_3step_flow.png)

#### 阶段 2：借清理 iMessage 附件绕过安全选择器诱导永久全盘访问

* **行为序列与强迫交互**：
  1. 应用运行后调用 AppKit 原生 `NSAlert`（`setAlertStyle:` 与 `runModal`）弹出模态引导窗口，将「清理已接收的 iMessage 附件释放空间」这一看似局部、低敏的日常清理诉求与系统最高级全盘读写权限绑定。
  2. 由于 `~/Library/Messages` 属于 macOS TCC 严格保护的目录，该话术刻意绕开按需单文件选择器，单向引导用户前往「系统设置 → 隐私与安全性 → 完全磁盘访问权限」手动勾选授权。
* **真实诱骗原话 / 界面文案**：

> **【原生弹窗引导文案（旧档案提取，二进制静态字串已核验 `full disk access`）】**
> * `"Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access."`（「删除所有已接收的 iMessage 附件。为执行此操作，InspectorCleaner 需要完全磁盘访问权限。」）

![阶段 2 实景 1（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：启动 `InspectorCleaner.app` 后展示伪装系统清理主界面，将 `Empty the Downloads Folder`、`Downloaded Mail Attachments`、`iMessage attachments`、`Bash History` 等清理开关并列排布](../../../../assets/samples/macos/f2d2f7d13330_sequoia_ai_step1.png)

![阶段 2 实景 2（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：开启 `iMessage attachments` 等选项并点击 `Scan` 后，立即拉起 macOS `SecurityAgent` 管理员提权授权弹窗（`"InspectorCleaner wants to make changes. Enter your password to allow this."`）](../../../../assets/samples/macos/f2d2f7d13330_sequoia_ai_step2.png)

![阶段 2 实景 3（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：拒绝管理员密码后，扫描遮罩层 `"Scanning..."` 上立即弹出 macOS Sequoia TCC 跨应用数据访问弹窗（`""InspectorCleaner" would like to access data from other apps."`）](../../../../assets/samples/macos/f2d2f7d13330_sequoia_ai_step3.png)

![阶段 2 实景 4（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：继续交互后级联触发 macOS Sequoia TCC 下载目录访问弹窗（`""InspectorCleaner" would like to access files in your Downloads folder."`），持续诱导用户放行目录及全盘读取权限](../../../../assets/samples/macos/f2d2f7d13330_sequoia_ai_step4.png)

#### 阶段 3：提权子进程调用与全盘文件操作能力

* **行为序列与强迫交互**：
  1. 一旦用户在系统设置中开启完全磁盘访问权限，应用即可脱离文件选择器限制，直接读取 `~/Library/Messages` 聊天附件及全盘用户文档、邮件、浏览器配置与敏感数据目录。
  2. 二进制符号表同时包含 `NSTask` 子进程启动（`setStandardError:`）、`/bin/sh` 调用字符串以及 `NSFileManager` 文件操作方法（`removeItemAtURL:error:`、`moveItemAtPath:toPath:error:`、`writeToURL:atomically:`），具备文件删除、搬运及外部命令执行能力；样本明文字符串中未发现硬编码 C2 外传域名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 主二进制与运行结构**：
  * 归档 ZIP 共 74 个成员（4,596,954 字节，文件头魔数 `504b0304`）；主载荷 `InspectorCleaner.app/Contents/MacOS/InspectorCleaner` 为 `x86_64` 架构 64 位 Mach-O 可执行文件（215,760 字节，SHA-256 前缀 `d5c80892...a741`），含 35 条 Load Command 与 271 个符号，携带完整 Swift 运行时动态库及 `LetsMove.framework`。
* **关键 ObjC / 系统 API 与字符串锚点**：
  * 核心类符号：`_OBJC_CLASS_$_NSAlert`、`_OBJC_CLASS_$_NSTask`。
  * 链接框架：`AppKit`、`Foundation`、`Security`。
  * ObjC 方法调用：`setAlertStyle:`、`runModal`、`setStandardError:`、`removeItemAtURL:error:`、`moveItemAtPath:toPath:error:`、`writeToURL:atomically:`。
  * 明文字符串特征：命中 `"full disk access"`、`/bin/sh` 及 Apple 证书校验地址（`http://www.apple.com/appleca0`、`https://www.apple.com/appleca/0`）；业务诱骗文案主要编译内嵌于原生 Swift 二进制中，未单独以独立脚本文件形式落地。
* **签名与反检测对抗**：
  * `signed=true`、`adhoc=false`，持有合法开发者证书 `Developer ID Application: Iryna Vorokh (KMPD66L3ST)` 但 `entitlements` 为空（无 App Sandbox 约束），借助开发者签名信任与纯编译态界面降低静态文本检出率。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部网页报告链接（本档案依据本地归档实样逆向分析整理）。
* **真实下载样本**：
  * SHA-256：`f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/InspectorCleaner_f2d2f7d13330_f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip`
  * 本地解压载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/InspectorCleaner_f2d2f7d133309fe0.zip`
