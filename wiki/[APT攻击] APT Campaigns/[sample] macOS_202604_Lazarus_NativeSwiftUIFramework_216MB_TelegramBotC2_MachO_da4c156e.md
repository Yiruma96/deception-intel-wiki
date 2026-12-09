# [sample] macOS 2026-04 朝鲜 Lazarus 原生 SwiftUI 假 Teams 认证密码弹窗与 Telegram Bot C2 载荷（da4c156e 实样）

* **攻击类型**：国家级 APT macOS 原生图形界面假认证密码弹窗（SwiftUI 2.16 MB 单进程 ARM64 Mach-O + `NSSecureTextField` 与 `CFUserNotificationDisplayAlert` 仿冒 Microsoft Teams 认证及更新弹窗 + Telegram Bot API 凭据外传）
* **活跃时间与地区**：`2026-04-23` 捕获 · 面向使用 Microsoft Teams 的 macOS（Apple Silicon `ARM64`）从业人员 · 单包实样体积 `2,163,360` 字节（约 `2.16 MB`，未披露总体感染量与涉案金额）
* **涉事软件与样本**：
  * **威胁组织**：朝鲜 **Lazarus**
  * **恶意家族与工程标识**：`Lazarus-SwiftUI-Telegram-MachO`（Swift 内部模块与工程名称 `TeamApp` / `TeamAppApp` / `TeamApp/GeneratedAssetSymbols.swift`）
  * **伪装对象与界面外观**：仿冒 `Teams`（Microsoft Teams）认证与更新完成提示，链接 `/System/Library/Frameworks/SwiftUI.framework/Versions/A/SwiftUI`、系统 SF Symbols（`Image(systemName:)`）、`NSSecureTextField` 与 `_CFUserNotificationDisplayAlert`
  * **签名与权限状态**：Ad-Hoc 自签名（`adhoc=true`、`signing_id=TeamApp_vmp-55554944ef5067a25e9334268602c5416f4e4f09`、`certs=[]`、`entitlements=[]`，无 Apple 开发者证书与公证）
  * **C2 外传通道**：`hxxps://api[.]telegram[.]org/bot`（二进制内嵌 `telegramBotToken` 与 `telegramChannelID` 字段，具体凭证串已脱敏）
  * **样本哈希（SHA-256）**：`da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c`（ARM64 Mach-O，魔数 `cf fa ed fe`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Lazarus-SwiftUI-Telegram-MachO_da4c156e240b_da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Lazarus-SwiftUI-Telegram-MachO_da4c156e240ba254.macho`（另存语料库路径：`corpus/samples/unpacked/da4c156e240ba254/da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.macho`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触投递与 Ad-Hoc 签名落地运行

* **行为序列与强迫交互**：
  1. 朝鲜 Lazarus 组织向目标 macOS（Apple Silicon）用户投放名为 `TeamApp` 工程编译的 2.16 MB ARM64 Mach-O 载荷（归档捕获日期 `2026-04-23`）。
  2. 经二进制代码签名静态核验，该样本仅采用 Ad-Hoc 自签名（`signing_id=TeamApp_vmp-55554944ef5067a25e9334268602c5416f4e4f09`），不包含任何有效 Apple 开发者证书（`certs=[]`）与沙箱/权限声明（`entitlements=[]`），受害者在社会工程引导下绕过系统未公证拦截后启动执行。
* **真实诱骗原话 / 界面文案**：原文及本地二进制未记录外层投递沟通话术（入口投递方式参考 Lazarus 同族社工诱导特征）。

#### 阶段 2：单进程原生 SwiftUI 渲染假 Teams 系统认证窗

* **行为序列与强迫交互**：
  1. 样本摒弃传统易被终端监控捕获的 `osascript` / AppleScript 子进程弹窗方式，直接在单一进程内完整嵌入 Swift 5 元数据并动态链接 `/System/Library/Frameworks/SwiftUI.framework/Versions/A/SwiftUI` 及 AppKit。
  2. 程序通过 `SwiftUI.Image(systemName:)` 加载苹果原生 SF Symbols 系统图标，配合 `WindowAccessor` 与 `NSViewRepresentable` 封装的 `NSSecureTextField`（`EnterKeySecureField`），同时调用 `_CFUserNotificationDisplayAlert` 与 `_NSUserName` 读取当前用户名，在桌面上绘制出与 macOS 系统授权弹窗像素级一致的 Microsoft Teams 身份认证窗口。
* **真实诱骗原话 / 界面文案**：

> **【假 Teams 系统认证弹窗界面文案（Mach-O 二进制字符串实测直出）】**
> * `"Teams is trying to authenticate"`（Teams 正在尝试进行身份验证）
> * `"Enter your password to allow this."`（请输入您的密码以允许此操作。）

#### 阶段 3：口令校验状态机强迫交互与更新完成障眼法

* **行为序列与强迫交互**：
  1. 窗口内置完整输入聚焦与校验状态机（符号与状态变量包括 `_password`、`_isPasswordFocused`、`_isUsernameFocused`、`_isPasswordDisabled`、`_passwordAttempts` 及 `correctPassword`），支持通过回车键（`EnterKeySecureField`）提交密码，并通过 `control:didFailToFormatString:errorDescription:` 等代理回调校验输入格式。
  2. 若受害者尝试取消操作，逻辑捕获 `"Clicked cancel button"` 事件；一旦用户输入系统登录口令并校验通过，界面随即切换展示 `UpdateCompletedDialog`（`_showUpdateDialog`），谎称 Teams 已完成更新以彻底打消受害者疑虑。
* **真实诱骗原话 / 界面文案**：

> **【口令提交后假更新完成弹窗文案（Mach-O 二进制字符串实测直出）】**
> * `"Update Completed"`（更新已完成）
> * `"Teams app has been updated successfully"`（Teams 应用已成功更新）

#### 阶段 4：Telegram Bot API 凭据外传与动态扩展预留

* **行为序列与强迫交互**：
  1. 窃得的用户系统密码及当前用户名经 `NSJSONSerialization`（`dataWithJSONObject:options:error:` / `JSONObjectWithData:options:error:`）封装为 JSON，利用 `Foundation.URLRequest` 直接向合法即时通讯服务端点 `hxxps://api[.]telegram[.]org/bot` 发起 HTTPS POST 请求（携带内嵌的 `telegramBotToken` 与 `telegramChannelID`），将敏感凭据投递至攻击者控制的 Telegram 频道。
  2. 二进制内嵌调试回执字符串 `"Message sent successfully to Telegram channel"`、`"Failed to send message. Response: "` 与 `"Telegramsenderror:"` 用于状态追踪；同时导入 `_dlopen` 原语预留后续动态库加载扩展能力。
  3. **静态实证边界说明**：上述界面文案、SwiftUI/AppKit 控件符号及 `api[.]telegram[.]org/bot` 外传逻辑均获本地 Mach-O 字节级直接证实；持久化写入路径及 `_dlopen` 可能加载的后续二进制内容未在本样本静态段中出现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

1. **Mach-O 二进制基础指纹与签名特征（`2,163,360` 字节）**：
   * 文件魔数 `cf fa ed fe`（ARM64 Mach-O），保留 Swift 5 元数据段（`__swift5_typeref__TEXT`、`__swift5_reflstr`、`__swift5_proto`），源文件符号可见 `TeamApp/GeneratedAssetSymbols.swift`。
   * 代码签名结构：`signed=true`、`adhoc=true`、`signing_id=TeamApp_vmp-55554944ef5067a25e9334268602c5416f4e4f09`、`certs=[]`、`entitlements=[]`。
2. **原生 SwiftUI 假密码窗与 Telegram C2 关键符号及字符串锚点**：
   ```text
   [Linked Frameworks & Libraries]
   /System/Library/Frameworks/SwiftUI.framework/Versions/A/SwiftUI
   libswiftCore.dylib
   /usr/lib/swift/libswiftIOKit.dylib

   [SwiftUI / AppKit 假密码弹窗符号与状态变量]
   TeamAppApp / _TtCV7TeamApp19EnterKeySecureField11Coordinator / _TtCV7TeamApp14WindowAccessor11Coordinator
   UpdateCompletedDialog / _showUpdateDialog
   _OBJC_CLASS_$_NSSecureTextField / _$s7SwiftUI5ImageV10systemNameACSS_tcfC
   _CFUserNotificationDisplayAlert / _NSUserName
   _password / _isPasswordFocused / _isUsernameFocused / _isPasswordDisabled / _passwordAttempts / correctPassword

   [网络外传与动态加载符号 / 字符串（敏感 Bot Token 已脱敏）]
   _$s10Foundation10URLRequestV10httpMethodSSSgvs
   dataWithJSONObject:options:error: / JSONObjectWithData:options:error:
   _dlopen
   hxxps://api[.]telegram[.]org/bot  (配合字段 telegramBotToken / telegramChannelID)
   ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案依据本地捕获实样静态逆向与主事件档案 [朝鲜 Lazarus 与 Slow Pisces 跨代 macOS 行动（Dacls、WatchCat、GMERA、BotKing 与 RNStealer）](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[APT攻击]%20APT%20Campaigns/[APT]%20朝鲜Lazarus与Slow%20Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md) 整理）。
* **真实下载样本**（来源池：MalwareBazaar）：
  * `Lazarus-SwiftUI-Telegram-MachO`（`da4c156e240ba254.macho`）| SHA-256：[`da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c`](https://bazaar.abuse.ch/sample/da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c/) | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Lazarus-SwiftUI-Telegram-MachO_da4c156e240b_da4c156e240ba254f2a88ecd980cc5c1410814745ac08ddc68abb2d19eff277c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Lazarus-SwiftUI-Telegram-MachO_da4c156e240ba254.macho`
