# [sample] Chrome-App.dmg 伪装浏览器更新借 LSUIElement 隐身与 CSIdentity 原生口令校验窃密样本（1f2fbb8b）

* **攻击类型**：密码框诱导（macOS 假系统密码框 / 伪装浏览器更新镜像投递、Gatekeeper 绕过引导与后台无图标循环索密）
* **活跃时间与地区**：2024 年捕获（实测分析日期 2026-12-06）· 面向 macOS 桌面端在野样本（单包实样，原文未披露具体国家/省市分布与感染总量）
* **涉事软件与样本**：伪装外层投递名 `Chrome-App (4).dmg`（双层压缩容器：外层 zlib/deflate 流 1,627,697 字节，内层解包 UDIF DMG 3,020,800 字节 / 3.02 MB，含拖拽与右键引导背景图）；内嵌应用 `upd.app`（`CFBundleName = "upd"`、`CFBundleExecutable = "upd"`、`CFBundleIdentifier = "app.app"`、`LSUIElement = true`）；架构 `x86_64 + arm64` 通用二进制；签名方式为 ad-hoc 签名（`signing_id = "app.app"`，无开发者证书、无 Entitlements）；归属家族 `ChromeApp Stealer`；SHA-256 `1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/ChromeApp_Stealer_1f2fbb8b654c_1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/ChromeApp_Stealer_1f2fbb8b654cc6b2.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装浏览器更新投递与 Gatekeeper 右键绕过引导

* **行为序列与强迫交互**：
  1. 攻击者以 Google Chrome 更新名义投递双层压缩磁盘镜像 `Chrome-App (4).dmg`（外层为 1,627,697 字节 zlib/deflate 压缩流，内层解出 3,020,800 字节的可挂载 UDIF DMG 镜像）。
  2. 打开 DMG 后，窗口内置高对比度灰底双栏操作引导背景图，指示受害者对镜像内应用图标执行右键点击并选择 `Open`（打开），借 macOS 用户显式右键授权操作绕过 Gatekeeper 对未公证、仅带 ad-hoc 签名（`signing_id=app.app`）应用的默认拦截，或进一步将内嵌应用 `upd.app`（`CFBundleIdentifier="app.app"`、`CFBundleExecutable="upd"`）拖入 `/Applications` 运行。
* **真实诱骗原话 / 界面文案**：

> **【DMG 镜像安装引导背景文案（本样本实提原图文字）】**
> * `"1 Right Click on the icon below"`（“1 右键点击下方图标”）
> * `"2 Click open"`（“2 点击打开”）
> * 右键上下文菜单高亮引导项：`"Open"`（“打开”）

![阶段 1 实景（本样本实提）：DMG 镜像引导界面以分步图文指示用户右键点击应用图标并选择 Open 绕过 Gatekeeper](../../../../assets/samples/macos/1f2fbb8b654c_dmg_background.png)

#### 阶段 2：无图标后台驻留（`LSUIElement=true`）与高频脚本弹窗循环

* **行为序列与强迫交互**：
  1. 受害者启动应用后，由于 `Info.plist` 中配置了 **`LSUIElement = true`**，进程不在 macOS 程序坞（Dock）、顶部菜单栏以及 `Cmd+Tab` 应用切换栏中显示任何图标，形成无图标后台隐身潜伏。
  2. 在 Windows 宿主机 `macOS Sequoia 15.4.1` 虚拟机实跑取证中，挂载并运行伪装应用后，终端日志观测到该后台进程高频循环尝试调用 `osascript`（通过 `NSAppleScript` 的 `executeAndReturnError:` 接口执行 AppleScript 脚本），持续拉起假系统密码框向用户索要 macOS 登录口令。
* **真实诱骗原话 / 界面文案**：原文与静态字节未披露本阶段具体弹窗文案（本样本静态 `high_value_strings` 为空，弹窗文本判定在编译期加密或运行时动态拼接）。

![阶段 2 实景（本机实拍）：macOS Sequoia 15.4.1 虚拟机实跑该样本时终端实时捕获的高频循环调用 osascript 索密日志](../../../../assets/samples/macos/1f2fbb8b654c_live_macos_vm_loop.png)

#### 阶段 3：进程内零子进程口令真伪校验与输错循环重弹

* **行为序列与强迫交互**：
  1. 当用户被诱骗输入开机/管理员密码并提交后，恶意二进制既不派生传统的 `/usr/bin/dscl . authonly` 子进程，也不链接 `/usr/lib/libpam.2.dylib` 调用 `pam_authenticate`，而是直接调用苹果原生 CoreServices / OSServices 框架 C API **`@_CSIdentityAuthenticateUsingPassword`**，在自身进程内存内部完成本地账户口令的真伪核验。
  2. 若用户输入空密码或错误口令，本地身份校验未通过，界面会持续报错提示密码错误并循环重弹索密框（`NSAppleScript` + `display dialog` 掩码输入机制），直至获取到能够通过 `CSIdentityAuthenticateUsingPassword` 校验的真实系统口令。
* **真实诱骗原话 / 界面文案**：

> **【假系统密码框报错重弹界面文案（同序列真实系统样式参照）】**
> * 窗口标题：`"System Preferences"`（“系统偏好设置”）
> * 校验失败重弹提示：`"Incorrect password. Please try again. (4/10)"`（“密码不正确。请重试。(4/10)”）
> * 确认按钮：`"Continue"`（“继续”）

*(说明：本样本静态字符串表 `high_value_strings` 为空，上述 `"Incorrect password. Please try again. (4/10)"` 来自同行为序列真实界面参照；同族 Chrome 更新类窃密样本常见诱骗话术参考为「Google Chrome 需要验证您的身份才能完成更新，请输入您的 macOS 登录密码」，此处不将其冒充为本包静态直出字符串。)*

![阶段 3 实景（同序列真实界面参照）：macOS System Preferences 风格假密码框在口令核验失败后循环提示 Incorrect password. Please try again.](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：本地命令执行、硬件指纹采集与凭据外传

* **行为序列与强迫交互**：
  1. 口令通过 `_CSIdentityAuthenticateUsingPassword` 验证后，恶意载荷解锁钥匙串及浏览器凭据存储。
  2. 调用 `_popen` 执行本地 shell 命令并借助 `IOKit` 读取硬件标识，拼装受害者主机指纹。
  3. 通过内置 `libcurl` 接口（`_curl_easy_init` / `_curl_easy_setopt` / `_curl_easy_perform`）将校验通过的系统登录口令与主机信息以 HTTP POST 方式外传至远程 C2 服务器（本样本静态 `urls` 字段为空，C2 地址于编译期隐藏或运行时拼接）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **外层容器与解包结构**：
  * 磁盘原始归档内嵌文件大小 `1,627,697` 字节，文件头字节序为 `78 DA 63 60 18 05 43 18`（zlib/deflate 压缩流），需先解压 deflate 层方可得到内层 `3,020,800` 字节的可挂载 UDIF DMG 镜像（带 `has_bg_image=true` 引导背景图）。
* **`Info.plist` 身份错位与隐身配置**：
  * 外部投递文件名伪装为 `Chrome-App (4).dmg`，但内层 `Info.plist` 真实标识与 `com.google.Chrome` 零关联：
    * `CFBundleName = "upd"`
    * `CFBundleExecutable = "upd"`
    * `CFBundleIdentifier = "app.app"`
    * `LSUIElement = true`（隐藏 Dock 图标与菜单栏）
  * 签名状态：通用二进制（`x86_64 + arm64`），仅作 ad-hoc 签名（`signing_id = "app.app"`），无开发者签名证书、无 Entitlements。
* **Mach-O 关键导入符号与行为接口（非传统命令行路径）**：
  * **原生口令校验 API**：`@_CSIdentityAuthenticateUsingPassword`（源自苹果 `CoreServices / OSServices` 框架，实现零 `dscl` 子进程、零 `libpam` 动态库的进程内口令真伪核验）。
  * **脚本弹窗驱动**：`_OBJC_CLASS_$_NSAppleScript` 及 Objective-C 方法 `executeAndReturnError:`（未直接链接 AppKit，由 AppleScript 脚本渲染系统样式输入弹窗）。
  * **本地侦察与外传符号**：`_popen`（执行本地 shell 命令）、`IOKit`（读取硬件指纹）、`_curl_easy_init` / `_curl_easy_setopt` / `_curl_easy_perform`（通过 `libcurl` 执行 HTTP 外传）。
* **静态混淆边界**：
  * 二进制静态提取中 `high_value_strings` 与 `urls` 均为空集，表明诱骗正文文案与 C2 通信地址经过编译期加密或运行时拼接处理。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案为本地磁盘落盘样本实测逆向归档，无关联外部公开网页报告。
* **真实下载样本**：
  * SHA-256：`1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362`
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/ChromeApp_Stealer_1f2fbb8b654c_1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362.zip`
  * 本地样本总库载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/ChromeApp_Stealer_1f2fbb8b654cc6b2.dmg`
