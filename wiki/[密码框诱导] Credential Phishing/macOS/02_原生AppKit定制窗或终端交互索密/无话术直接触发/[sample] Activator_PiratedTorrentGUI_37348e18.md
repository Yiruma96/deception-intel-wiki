# [sample] Activator（37348e18）BT 盗版激活器 SwiftUI 假界面诱导系统授权与 LaunchAgent 持久化样本剖析

* **攻击类型**：高危权限诱导 · macOS 盗版激活器假 GUI 诱导管理员提权与 `LaunchAgent` 持久化
* **活跃时间与地区**：收录于 Objective-See 恶意样本归档（本机分析日期 2026-12-06）· 地区分布与实际受害人数未在单包档案中披露
* **涉事软件与样本**：伪装 BT 种子盗版 Mac 软件激活器；恶意家族 `Activator`；原始归档 `Activator.zip`（SHA-256 `46af4d4d875cc16ff56a0925be668c08da2294c0c5e73525755d868f25a80207`，`109,951` 字节，含 `Activator/GUI`、`Activator/readme.txt`、`Activator/tool` 三成员）；核心载荷 `Activator/GUI`（Universal Fat Mach-O `x86_64`+`arm64`，`416,864` 字节，Ad-Hoc 临时签名 `signing_id="-.GUI"`，SHA-256 `37348e1864b8aaab9fb284023ef2a6e3a775c94c0e72d875de4be8593c010a5f`）；辅助组件 `Activator/tool`（`174,192` 字节，SHA-256 前缀 `b0edade6...0f5`）；持久化路径模板 `/Library/LaunchAgents/launched.%@.plist`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Activator_37348e1864b8_Activator.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Activator_37348e1864b8aaab.bin`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版 BT 种子与破解站引流投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷打包为 `Activator.zip`，通过盗版 BT 种子或商业软件破解下载站分发，以免费激活付费 macOS 工具软件为诱饵吸引用户下载解压。
  2. 解压后的目录包含 `Activator/GUI`、`Activator/readme.txt` 与 `Activator/tool` 三个文件，主体 `GUI` 采用双架构通用二进制（Universal Fat），同时适配 Intel (`x86_64`) 与 Apple Silicon (`arm64`) 机型。
* **真实诱骗原话 / 界面文案**：原文未披露传播页与 `readme.txt` 具体文本。

#### 阶段 2：无开发者证书窗口伪装启动

* **行为序列与强迫交互**：
  1. 用户主动绕过 Gatekeeper 运行解压后的 `GUI` 应用。
  2. 主程序未隐藏 Dock 图标或后台静默启动，而是利用 `AppKit` 与 `SwiftUI` 渲染正常可见的前台「激活器」主窗口及 `Alert` 对话框，冒充合法破解激活工具引导用户点击交互按钮。
* **真实诱骗原话 / 界面文案**：静态逆向显示 `Activator/GUI` 主体仅暴露 `SwiftUI` `Alert`/`Button` 组件符号，未在静态字符串中提取到硬编码弹窗明文文案。

#### 阶段 3：触发 Authorization Services 系统密码授权框提权

* **行为序列与强迫交互**：
  1. 用户在伪造激活器窗口触发「激活」流程后，程序调用 `Security.framework` 中的 `_AuthorizationCreate` 与 `_AuthorizationExecuteWithPrivileges` 接口，拉起 macOS 原生系统管理员口令授权弹窗。
  2. 受害者以为输入开机密码是为了完成软件破解或写入激活补丁，从而向恶意进程交出管理员授权凭证。
* **真实诱骗原话 / 界面文案**：静态字符串表未提取到定制化 `AuthorizationPrompt` 提示文本；系统原生授权弹窗标准文案形式如下示意图所示（`... wants to make changes. Enter your password to allow this.`）。

![阶段 3 实景（机制参照）：macOS Authorization Services 管理员密码授权弹窗示意（图例为 Objective-See 同类样本弹窗，展示锁图标旁显示请求更改的应用/服务标识并提示输入管理员密码以允许操作）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 4：拉起子进程组件并写入 LaunchAgent 持久化

* **行为序列与强迫交互**：
  1. 获取提权上下文或执行许可后，`Activator/GUI` 通过 `NSTask`（`launchAndReturnError:`）与文件操作方法 `copyItemAtURL:toURL:error:` 复制并拉起归档内的外部辅助组件 `Activator/tool`。
  2. 实测静态证据显示 `Activator/tool` 内含 `/bin/bash` 与 `/Library/LaunchAgents/launched.%@.plist` 写入模板，用于在系统层注册 `LaunchAgent` 后台常驻服务。
  3. 注：归档旧档案曾提及浏览器/加密钱包及 1Password 窃密行为，但对 `Activator/GUI` 静态字节与字符串表的复核未见对应明文路径或 URL 字符串，该部分在纯静态层面尚缺乏直接字节锚点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与架构特征**：
  * 外层压缩包 `Activator.zip`（SHA-256 `46af4d4d875cc16ff56a0925be668c08da2294c0c5e73525755d868f25a80207`，`109,951` 字节）内含 `Activator/GUI`、`Activator/readme.txt`、`Activator/tool`。
  * 主载荷 `Activator/GUI` 文件魔数为 `cafebabe00000002`，确认为双架构 Universal Mach-O（`416,864` 字节）。
* **签名与 Entitlements 特征**：
  * `signing_id="-.GUI"`、`adhoc=true`、无正式苹果开发者证书链（`certs=[]`）。
  * 权限声明包含 `com.apple.security.app-sandbox`、`com.apple.security.files.user-selected.read-only` 与 `com.apple.security.get-task-allow`。
* **关键导入框架与符号**：
  * 链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security`、`/System/Library/Frameworks/SwiftUI.framework/Versions/A/SwiftUI` 及 `AppKit`。
  * 符号表命中 `_$s7SwiftUI5AlertV6ButtonVMn`、`_AuthorizationCreate`、`_AuthorizationExecuteWithPrivileges`、`_OBJC_CLASS_$_NSTask`、`launchAndReturnError:`、`copyItemAtURL:toURL:error:`。
* **内层辅助载荷持久化锚点**：
  * 归档内 `Activator/tool`（`174,192` 字节，SHA-256 前缀 `b0edade6...0f5`）明文包含 `/bin/bash` 与 `/Library/LaunchAgents/launched.%@.plist`，承担后续后台持久化落盘逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 Objective-See 归档之本地样本逆向分析）
* **真实下载样本**：
  * `Activator.zip` 归档（SHA-256：`46af4d4d875cc16ff56a0925be668c08da2294c0c5e73525755d868f25a80207`）：[Activator_37348e1864b8_Activator.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Activator_37348e1864b8_Activator.zip) / [Activator.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Activator.zip)
  * `Activator/GUI` 核心载荷（SHA-256：`37348e1864b8aaab9fb284023ef2a6e3a775c94c0e72d875de4be8593c010a5f`）：[Activator_37348e1864b8aaab.bin](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Activator_37348e1864b8aaab.bin) / [37348e18_GUI](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/37348e1864b8aaab/inner_extracted/37348e18_GUI)
