# [sample] macOS_CloudChat_Go_Trojanized_Telegram_Wallet_Stealer_b3dcc551（macOS CloudChat 木马化 Telegram 客户端窃密与剪贴板劫持 Go 动态库实样）

* **攻击类型**：木马化桌面即时通讯应用（Trojanized macOS IM Client） · 高仿 `Telegram Desktop` 客户端内嵌 Go 恶意动态库 `libCloudchat.dylib`（地域探测、剪贴板加密货币地址劫持配置拉取与敏感数据窃取）
* **活跃时间与地区**：2023-09-01（Objective-See 样本池归档收录时间） · 面向加密资产行业 `macOS` 用户 · 原始归档未披露具体感染数量与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`CloudChat` v2.25.0（应用包 `CloudChat.app`，`CFBundleIdentifier = com.tdesktop.CloudChat`，`CFBundleExecutable = CloudChat`，`CFBundleURLSchemes = ["cloudchat"]`，内含 `50` 个归档条目；主程序 `87,681,744` 字节）
  * **恶意家族**：`CloudChat`
  * **核心载荷与伴随组件**：`Frameworks/libCloudchat.dylib`（`5,600,896` 字节，`x86_64` Mach-O `MH_DYLIB`，`Ad-Hoc` 签名 `signing_id = libCloudchat-55554944172f1050b40b3e9e8dc5d893046482d0`，无开发者证书与 `Entitlements`）；同包伴随 Go 可执行文件 `clip_.Safari_V8_config`（`3,566,224` 字节）与伪装组件 `Updater`
  * **C2 与外联指标**：`hxxp://45[.]77[.]179[.]89/static/clipjson`、`hxxp://ip-api[.]com/json`
  * **高危权限与系统调用声明**：`Info.plist` 声明 `NSMicrophoneUsageDescription`、`LSFileQuarantineEnabled = True`；链接 `CoreFoundation.framework` 与 `Security.framework`（调用 `SecTrustSettingsPolicy`）及 `sysctl`
  * **SHA-256 哈希**：
    * 恶意动态库 `libCloudchat.dylib`：`b3dcc551d655d59946b6be8562c5036530f29d8f2308ed19342898a752ea4aaa`
    * `CloudChat.zip` 归档：`2300dd2acf7d6a9c3a7dc012aa79af390c877ea24adbc995654287f70a87da9f`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/CloudChat_b3dcc551d655_CloudChat.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/CloudChat_b3dcc551d655d599.dylib`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 Telegram 衍生客户端分发与包名伪装

* **行为序列与强迫交互**：
  1. 攻击者以“加密社群专用衍生即时通讯客户端”名义分发 `CloudChat.app`（v2.25.0），其 `Info.plist` 沿用 Telegram Desktop 官方包名前缀 `com.tdesktop.CloudChat`，并包含 `de`、`en`、`es`、`it`、`cn`、`ko`、`jap`、`pt-BR` 等多语言本地化资源。
  2. 本地化资源文件（`.lproj/Localizable.strings`）内部仍保留 Telegram Desktop 原版开源头注释，使外观检查与常规用户难以仅凭文件结构察觉异常。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用 `Info.plist` 应用名称与简介文案（本机归档实样提取）】**
> * `"CloudChat"`（应用展示名称）
> * `"CloudChat messaging app"`（“CloudChat 即时通讯应用”）

#### 阶段 2：正常 IM 登录与通话权限请求掩护

* **行为序列与强迫交互**：
  1. 受害者运行 `CloudChat.app` 后，主可执行程序（87.68 MB）提供完整的即时通讯登录与聊天交互界面，诱导受害者输入手机号、短信验证码及两步验证密码，并依照 `Info.plist` 声明向系统申请麦克风权限用于语音通话。
  2. 在主程序启动加载阶段，二进制通过加载命令 `@executable_path/../Frameworks/libCloudchat.dylib` 静默装载 5.60 MB Go 恶意动态库，全程不弹出任何额外告警或可疑系统框。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用 `Info.plist` 权限申请文案（本机归档实样提取）】**
> * `"We need access to your microphone so that you can record voice messages and make calls."`（“我们需要访问您的麦克风，以便您录制语音消息和进行通话。”）

#### 阶段 3：进程伴随守护检测与系统/地域侦察

* **行为序列与强迫交互**：
  1. `libCloudchat.dylib` 启动后执行 Go 运行时环境探测（`sysctl`）与 `Security.framework` 系统根证书信任校验（`SecTrustSettingsPolicy`），并调用内部函数 `_main.isSafariV8ConfigProcessRunning` 检测同目录伴随进程 `clip_.Safari_V8_config` 是否处于运行状态。
  2. 动态库向 `hxxp://ip-api[.]com/json` 发起请求，采集受害者公网 IP 与地理位置信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台无界面执行）。

#### 阶段 4：剪贴板劫持配置拉取与账户/钱包窃密

* **行为序列与强迫交互**：
  1. 动态库向硬编码裸 IP C2 接口 `hxxp://45[.]77[.]179[.]89/static/clipjson` 发起请求，拉取剪贴板加密钱包地址替换配置规则。
  2. 根据原样本档案及伴随归档分析线索，木马化客户端与剪贴板劫持组件在后台配合实施系统剪贴板钱包地址替换，并收集受害者 Telegram 会话、本地钱包与凭据数据向 `45[.]77[.]179[.]89` 回传（注：具体剪贴板替换正则与文件采集清单属 `CloudChat` 家族动态行为上下文，不在 `libCloudchat.dylib` 明文字符串中直接展开）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **宿主 App 加载与动态库寄生结构（`CloudChat.zip` 实样）**：
  * 主客户端 `CloudChat.app/Contents/MacOS/CloudChat`（`87,681,744` 字节）通过 `LC_LOAD_DYLIB` 直接加载随包携带的恶意 Go 动态库，并附带仿冒系统名称的伴随 Mach-O 可执行文件 `clip_.Safari_V8_config`（`3,566,224` 字节）：
    ```text
    // Info.plist 核心伪装标识
    CFBundleIdentifier:         com.tdesktop.CloudChat
    CFBundleShortVersionString: 2.25.0
    CFBundleURLSchemes:         cloudchat

    // 主程序加载的恶意动态库路径
    @executable_path/../Frameworks/libCloudchat.dylib
    ```
* **`libCloudchat.dylib` 签名、符号与网络 IOC 实证（实样 `5,600,896` 字节）**：
  * `x86_64` Mach-O `MH_DYLIB`（魔数 `cffaedfe`，`cputype=0x1000007`，`ncmds=19`），链接 `CoreFoundation` 与 `Security.framework`，共含 `8,095` 个 Go 符号，采用无开发者身份的 `Ad-Hoc` 签名：
    ```text
    CodeDirectory signing_id: libCloudchat-55554944172f1050b40b3e9e8dc5d893046482d0 (adhoc=true)

    // 关键符号与明文外联锚点
    _main.isSafariV8ConfigProcessRunning
    crypto/x509.internal.macos.SecTrustSettingsPolicy
    hxxp://45[.]77[.]179[.]89/static/clipjson
    hxxp://ip-api[.]com/json
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部抓取网页报告（本档案依据原样本分析档案及本地落盘归档实样静态核验整理；归档内附 `CloudChat/readme.txt` 记录关联分析文章地址 `blog.kandji.io/cloudchat-infostealer` 与 `alden.io/posts/cloudchat-returns/`）。
* **真实下载样本**：
  * 来源池：`Objective-See` 归档样本集（`CloudChat.zip`）
  * 恶意动态库 `libCloudchat.dylib` SHA-256：`b3dcc551d655d59946b6be8562c5036530f29d8f2308ed19342898a752ea4aaa`（归档 `CloudChat.zip` SHA-256：`2300dd2acf7d6a9c3a7dc012aa79af390c877ea24adbc995654287f70a87da9f`）
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/CloudChat_b3dcc551d655_CloudChat.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/CloudChat_b3dcc551d655d599.dylib`
