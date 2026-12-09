# [sample] OSX.WireLurker（5d4f4fb2）驻留 Mac 伪装系统服务监听 USB 并向 iOS 设备植入企业签名木马样本剖析

* **攻击类型**：高危权限诱导 · macOS 第三方应用商店供应链投毒、跨端 USB 监听与 iOS 企业开发者描述文件信任诱导
* **活跃时间与地区**：Palo Alto Unit 42 里程碑披露事件，收录于 Objective-See 在野恶意样本归档（本机分析日期 2026-12-07）· 公开情报披露曾感染第三方 Mac 商店 **467 款**木马化应用
* **涉事软件与样本**：依托第三方 Mac 应用商店 467 款木马化应用分发；恶意家族 `OSX.WireLurker`；伪装持久化服务 `com.apple.MailServiceAgentHelper.plist`（路径 `/System/Library/LaunchDaemons/com.apple.MailServiceAgentHelper.plist` / `Library/LaunchDaemons/com.apple.MailServiceAgentHelper.plist`）；原始归档 `WireLurker (Machook).zip`（SHA-256 `8b9183d16a1028664567bb24c2adc6e8516d7ca9a25a586a5b4b35451742654d`）；主载荷 `WireLurker (Machook)/WireLurker`（64 位 `x86_64` 单架构 Mach-O，`3,293,420` 字节，无签名 `signed=false`，SHA-256 `5d4f4fb2a663f1f79fb96edcd832374304af877938747b5844daacf4beba2427`）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.WireLurker_5d4f4fb2a663_WireLurker (Machook).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.WireLurker_5d4f4fb2a663f1f7.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方 Mac 商店应用木马化打包投递

* **行为序列与强迫交互**：
  1. 根据 Palo Alto Unit 42 公开研究及同源归档情报，攻击者对第三方 Mac 应用商店中的 **467 款**应用进行重打包植入恶意组件，利用常规软件下载需求诱导 Mac 用户安装感染宿主。
  2. 安装完成后，恶意 `3,293,420` 字节 `x86_64` 无签名 Mach-O 载荷（`WireLurker`）被释放到 Mac 本地系统并准备驻留。
* **真实诱骗原话 / 界面文案**：原文未披露第三方 Mac 应用商店具体下载页推广话术。

#### 阶段 2：冒充 Apple Mail 服务代理实现 LaunchDaemons 级联驻留

* **行为序列与强迫交互**：
  1. 静态逆向提取证实，二进制内部包含持久化路径 `Library/LaunchDaemons/com[.]apple[.]MailServiceAgentHelper[.]plist` 以及执行命令 `launchctl load -wF /System/Library/LaunchDaemons/com[.]apple[.]MailServiceAgentHelper[.]plist`。
  2. 通过将持久化服务配置命名为 **`com.apple.MailServiceAgentHelper.plist`**，直接冒充苹果官方邮件服务代理组件，配合导入的 `_OBJC_CLASS_$_NSTask`、`_popen`、`_system` 命令执行接口完成守护进程加载。
  3. 即使受害者事后卸载表面安装的第三方应用，伪装为 `com.apple.*` 的系统级守护进程仍持续在后台自启运行，形成抗撤权驻留。
* **真实诱骗原话 / 界面文案**：Mac 端全程无自建前台弹窗文案，仅通过 `com.apple.MailServiceAgentHelper.plist` 系统服务命名实施身份伪装。

![阶段 2 实景（机制参照）：macOS 同类冒充 com.apple.* 守护进程请求管理员授权的弹窗界面参照（图中以 com.apple.audio.driver2 为例展示系统级命名伪装效果）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：静默监听 USB 接入并向连接 iPhone 投递企业签名木马

* **行为序列与强迫交互**：
  1. 驻留后的 `WireLurker` 守护进程持续监控 Mac 的 USB 接口连接事件（注：USB 监听与自动化 IPA 替换能力源自 Palo Alto Unit 42 对该家族的完整事件披露，单包离线静态字符串未完全展开该部分外联及设备交互逻辑）。
  2. 一旦检测到越狱或非越狱的 iOS 设备（iPhone/iPad）通过 USB 接入宿主 Mac，攻击程序便在无需越狱的前提下，滥用企业开发者描述文件向目标 iOS 设备强行推装木马化 iOS 应用包（IPA）。
* **真实诱骗原话 / 界面文案**：原文未披露 Mac 端本阶段额外提示文本。

#### 阶段 4：利用 iOS 企业开发者信任弹窗诱导终端手动放行

* **行为序列与强迫交互**：
  1. 木马化企业签名应用推送至非越狱 iPhone 后，用户首次启动或设备接入时会触发 iOS 系统安全提示，告知该企业开发者尚未受信任。
  2. 该机制诱导受害者进入 iOS「设置 → 通用 → 设备管理」中手动点击信任对应企业开发者描述文件，从而将 Mac 侧的桌面感染桥接扩展为移动端的级联自授权控制。
* **真实诱骗原话 / 界面文案**：

> **【iOS 被控设备侧企业描述文件信任提示（公开研究与同族行为链记录）】**
> * `"Untrusted Enterprise Developer"`（此企业开发者未受信任）

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与签名特征**：
  * 主载荷 `WireLurker` 实测体积 `3,293,420` 字节，文件头为 `cffaedfe07000001`（64 位 `x86_64` 单架构 Mach-O）。
  * 代码签名实测为 `signed=false`、`signing_id=""`、`adhoc=false`、`entitlements=[]`，签名证书列表为空。
* **关键导入符号、框架与字符串**：
  * **持久化加载命令与路径**：
    ```text
    Library/LaunchDaemons/com[.]apple[.]MailServiceAgentHelper[.]plist
    launchctl load -wF /System/Library/LaunchDaemons/com[.]apple[.]MailServiceAgentHelper[.]plist
    ```
  * **命令执行导入符号**：`_OBJC_CLASS_$_NSTask`、`_popen`、`_system`。
  * **链接框架**：`CoreData`、`CoreFoundation`、`Foundation`、`libobjc.A`。
* **静态与动态分析边界说明**：本地二进制逆向直接证实了 `com.apple.MailServiceAgentHelper.plist` 守护进程伪装、`launchctl load -wF` 加载指令及 `NSTask`/`popen`/`system` 命令执行能力；467 款应用木马化分发、USB 设备监听、企业描述文件替换注入及 iOS 端信任提示属 Palo Alto Unit 42 公开事件披露与同族动态行为链，未在单个 Mac 二进制静态字符串中完整呈现。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部 URL（本篇依据 Palo Alto Unit 42 公开研究记录与 Objective-See 归档之本地样本逆向整理；关联主事件档案为 `WireLurker` 木马化四百六十七款第三方商店 Mac 应用植入企业描述文件案）
* **真实下载样本**：
  * `WireLurker` 主载荷（SHA-256：`5d4f4fb2a663f1f79fb96edcd832374304af877938747b5844daacf4beba2427`）：[OSX.WireLurker_5d4f4fb2a663f1f7.bin](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.WireLurker_5d4f4fb2a663f1f7.bin) / [WireLurker](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d4f4fb2a663f1f7/WireLurker)
  * `WireLurker (Machook).zip` 归档包（SHA-256：`8b9183d16a1028664567bb24c2adc6e8516d7ca9a25a586a5b4b35451742654d`）：[OSX.WireLurker_5d4f4fb2a663_WireLurker (Machook).zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.WireLurker_5d4f4fb2a663_WireLurker%20(Machook).zip) / [WireLurker (Machook).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WireLurker%20(Machook).zip)
