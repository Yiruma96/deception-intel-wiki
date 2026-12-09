# [APT] XcodeSpy篡改开源iOS动画工程Run Script诱导Mac开发者编译植入EggShell弹密码框与录屏窃听案

* **攻击类型**：高危权限诱导 · 研发供应链工程投毒（篡改 Xcode `Run Script`）与定制 `EggShell` 后门（GUI 凭据仿冒与宿主 TCC 权限继承窃密）
* **活跃时间与地区**：至少活跃于 2020-07 至 2020-10（2020-08-05 与 2020-10-13 两份定制 `EggShell` 载荷由日本未登录 Web 接口上传至 VirusTotal；2020-09-04 篡改版 `TabBarInteraction` 工程首次现身 VT；2020-09-10 至 09-11 多个关联 C2 域名首现/注册；2020 年底在一家曾屡遭朝鲜关联 APT 盯防的美国机构 Mac 终端上发现实战感染；SentinelLabs 研判主要面向亚洲及美国 Apple 开发者）· 2021-03-18 由 SentinelLabs 与 The Record 公开披露
* **涉事软件与样本**：
  * 遭篡改开源工程诱饵：`TabBarInteraction`（合法开源 iOS 标签栏动画工程，原作者 `potato04` 的 GitHub 原始仓库未受感染，攻击者将其复制篡改后打包为 `TabBarInteraction.zip` 分发，SHA-256：`1cfa154d0145c1fe059ffe61e7b295c16bbc0e0b0e707e7ad0b5f76c7d6b66d2`、SHA-1：`d65334d6c829955947f0ceb2258581c59cfd7dab`）
  * 恶意家族与二阶段后门：定制版 `EggShell` 后门（`*/.update`），共披露 3 份变种：
    * `6d93a714dd008746569c0fbd00fadccbd5f15eef06b200a4e831df0dc8f3d05b`（SHA-1：`556a2174398890e3d628aec0163a42a7b7fb8ffd`；本地解包实样 `update_556a2174...`，333,904 B `x86_64` Mach-O，ad-hoc 签名标识符 `second_huobi-55554944020be5da302331f4b8af1314f47dc18d`，授权声明含 `com.apple.security.app-sandbox` 与 `com.apple.security.device.camera`）
    * `cdad080d2caa5ca75b658ad102987338b15c7430c6f51792304ef06281a7e134`（SHA-1：`0ae9d61185f793c6d53e560e91265583675abeb6`）
    * `6a1f7edf41ac2d52e3d0442b825bbdaf404199ed8b45b33ecd52a58acc12087a`（SHA-1：`4d1006610a4fe903b6b9fdb41cff7fc88b3a580c`）
  * 伪装系统持久化与隐藏路径：`~/Library/LaunchAgents/com.apple.usagestatistics.plist`、`~/Library/LaunchAgents/com.apple.appstore.checkupdate.plist`、`~/Library/Application Support/com.apple.AppStore/.update`、`~/Library/Application Scripts/com.apple.TextEdit/.stors`、`~/Library/Application Scripts/com.apple.Preview/.stors`、`~/Library/Application Scripts/com.apple.usernoted/.wfy1607`、`~/Library/Application Support/com.apple.usernoted/.wfy1607`、`/private/tmp/.osacache`、`/private/tmp/.osacache2`、`/private/tmp/.update`、`/tmp/.avatmp`、`/private/tmp/.wt0217.lck`、`/private/tmp/.wt0173.lck`、`/private/tmp/.tag`
  * C2 域名与服务器 IP：`www[.]cralev.me`、`www[.]suppro.co`、`www[.]liveupdate.cc`、`www[.]appmarket.co`、`www[.]recentnews.cc`、`www[.]truckrental.cc`、`www[.]everestnote.com`、`www[.]alinbox.co`、`www[.]elemark.co`；解析 IP：`193.34.167.111`、`193.34.167.205`、`193.34.166.127`
  * 本地样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/XcodeSpy_6d93a714dd00_XcodeSpy.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/XcodeSpy_6d93a714dd008746.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开源工程克隆与构建期隐藏脚本埋点

* **行为序列与强迫交互**：
  1. 攻击者复制 GitHub 上合法流行的开源 iOS 动画示例项目 `TabBarInteraction`（正常功能为提供 iOS 标签栏交互动画），在工程配置 `project.pbxproj` 的 `Build Phases` 页签中植入一段经过编码混淆的 `Run Script` 构建脚本。
  2. 利用 Xcode IDE 默认行为特性：`Build Phases` 内的 `Run Script` 折叠面板处于收起状态，普通开发者浏览源码文件或打开工程时不会主动展开检查构建脚本。
  3. 开发者从第三方共享渠道获取并打开该工程，直接触发了针对研发工作站的供应链投毒入口；本地落盘样本 `6d93a714` 的签名标识符 `second_huobi` 亦提示该行动在变种中存在针对加密资产交易所开发者的定向项目伪装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主要依赖开源动画工程本身的正常项目说明与 Xcode 折叠界面掩护）。

#### 阶段 2：点击编译触发执行并静默继承宿主权限

* **行为序列与强迫交互**：
  1. 当 iOS/macOS 开发者在受信任的官方 `Xcode` IDE 中点击编译或运行目标应用时，IDE 自动执行 `Run Script` 构建阶段，且控制台与调试器界面不会向开发者提示该隐藏脚本的执行动作。
  2. 由于脚本由已获用户信任的 `Xcode` 父进程直接拉起，且不以独立弹窗或未公证 App 下载包的形式启动，流程不会触发 macOS Gatekeeper 常规隔离拦截，同时子进程可顺延继承 `Xcode` 在系统中既有的本地文件及高敏 TCC 环境权限。
  3. 恶意脚本在 `/private/tmp/.tag` 写入指令标记 `mdbcmd`，随后在后台向 `www[.]cralev.me` 发起远端连接以拉取后续载荷（SentinelLabs 披露该初始投放工程提交至 VirusTotal 时，静态引擎检出率为零）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（开发者仅看到常规的工程编译反馈）。

#### 阶段 3：伪装苹果系统服务名落地持久化 `EggShell` 后门

* **行为序列与强迫交互**：
  1. 远端服务器下发定制编译版 `EggShell` 二进制后门，载荷采用仿冒 Apple 官方反转域名的隐藏路径落盘，包括主拷贝 `~/Library/Application Support/com.apple.AppStore/.update` 以及 `TextEdit`、`Preview`、`usernoted` 容器内的 `.stors`/`.wfy1607` 数据文件。
  2. 在 `~/Library/LaunchAgents/` 目录下注册 `com.apple.usagestatistics.plist` 或 `com.apple.appstore.checkupdate.plist` 实现开机与登录常驻；该启动项在运行期检测目标进程是否存活，若未运行则从 `.update` 母本重新拷贝并拉起执行。
  3. 同时在 `/private/tmp/` 下创建零字节锁文件 `.wt0217.lck` 或 `.wt0173.lck` 及 `.osacache`/`.osacache2` 缓存文件以协调后台常驻状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：AppleScript 弹窗套取密码与麦克风/摄像头/录屏/键盘全量窃听

* **行为序列与强迫交互**：
  1. 驻留后的定制 `EggShell` 后门保留了开源版中的音视频与屏幕采集框架，并新增定制的数据编码与键盘记录功能，支持录制受害者麦克风、摄像头画面、屏幕内容及全局按键输入，并将音视频捕获结果暂存于 `/tmp/.avatmp`。
  2. 为套取系统登录凭据或高权口令，后门具备通过 AppleScript（`osascript`）向桌面弹出高仿系统合法提示框的能力，诱导开发者输入系统密码。
  3. 本地样本 `6d93a714` 的 Mach-O 符号表进一步实证了多维度后台静默采集线程与能力：包含 `ScreenshotThread`（屏幕截取）、`KeylogThread`（全局按键钩子）、`GetClipboardThread`（剪贴板轮询）、`AVCaptureSession` 与 `AVAudioRecorderDelegate`（摄像头与麦克风采集）。
  4. 采集的敏感文件、开发凭据与监控记录通过内置加密/编码通道，经由 HTTPS 请求上传至 `suppro[.]co` 等硬编码 C2 端点（`?ts=%@`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * SentinelLabs 报告及行为归类指出，定制版 `EggShell` 后门具备调用 AppleScript 弹出逼真系统风格提示框以诱骗用户输入凭据密码的能力（报告未直接摘录该弹窗的逐字文本）。

---


![阶段 1 实景（机制参照）：面向开发者的终端指令与安装授权诱导界面参照（图中为 Jamf 披露的仿冒 GitHub 页面诱导开发者在终端粘贴执行命令并弹出假密码框；本样本通过篡改 Xcode 构建脚本隐蔽触发执行）](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

![阶段 2 实景（机制参照）：macOS 屏幕录制、摄像头、麦克风与辅助功能四项核心 TCC 权限引导面板参照（图中以 OBS Studio 权限引导界面为例，展示 XcodeSpy 符号表对应的 Screen Recording、Camera、Microphone 与键盘监控关联权限）](../../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

### 真实样本静态逆向与代码对抗特征

* **本地解包样本（`6d93a714dd008746`）Mach-O 结构与符号实证**：
  * 样本 `update_556a2174398890e3d628aec0163a42a7b7fb8ffd` 为 333,904 字节的 `x86_64` Objective-C Mach-O 可执行文件（魔数 `cffaedfe`，含 299 个符号与 29 个加载命令）。
  * 代码签名状态为 Ad-Hoc 临时签名（无有效 Apple 开发者证书链），内部 `signing_id` 暴露针对性目标代号 `second_huobi-55554944020be5da302331f4b8af1314f47dc18d`，`Entitlements` 包含 `com.apple.security.app-sandbox` 与 `com.apple.security.device.camera`。
  * 静态提取的 ObjC 采集类名与高敏系统导入符号包括：`ScreenshotThread`、`_CGWindowListCreateImage`（全屏截取）；`KeylogThread`、`_CGEventTapCreate`、`_CGEventTapEnable`（全局键盘事件监听）；`GetClipboardThread`、`_NSPasteboardTypeString`（剪贴板监视）；`AVCaptureSession`、`AVAudioRecorderDelegate`（音视频捕获）；`_NSTask`、`_popen`、`_system`（外部命令执行）；`_ptrace`、`_sysctl`（反调试与环境侦察）；以及 `uploadTaskWithRequest:fromFile:` 等网络上传方法。
* **字符串加密与工程联动特征（SentinelLabs 逆向结论）**：
  * 定制 `EggShell` 通过 `[StringUtil decode:]` 对内部路径与 C2 URL 实施简易加密：先对密文执行 Base64 转换，再逐字节加 `0xf0` 映射还原为可打印 ASCII 字符串；例如密文 `P4CCeYZxhHU/hH2APz6EcXc=` 解码后即为篡改版 `TabBarInteraction` 工程 `Run Script` 使用的标记路径 `/private/tmp/.tag`，从而将 Xcode 投毒工程与 VT 上的二进制载荷关联为同一行动。
* **SentinelLabs 公开的本地工程恶意 `Run Script` 排查命令**：
  ```bash
  find . -name "project.pbxproj" -print0 | xargs -0 awk '/shellScript/ && /eval/{print "\033[37m" $0 "\033[31m" FILENAME}'
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New macOS Malware XcodeSpy Targets Xcode Developers with Custom EggShell Backdoor - SentinelLabs](https://www.sentinelone.com/labs/new-macos-malware-xcodespy-targets-xcode-developers-with-eggshell-backdoor)
  * [iOS Developers Targeted with Trojanized TabBarInteraction Xcode Project - The Record](https://therecord.media/ios-developers-targeted-with-new-xcodespy-macos-malware)
* **真实下载样本**：
  * `XcodeSpy` / `EggShell` 载荷（Objective-See 样本库，SHA-256：`6d93a714dd008746569c0fbd00fadccbd5f15eef06b200a4e831df0dc8f3d05b`）| 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/XcodeSpy_6d93a714dd00_XcodeSpy.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/XcodeSpy_6d93a714dd008746.bin`
* **权威网页报告**：无（本篇源自 Objective-See 归档之本地样本逆向分析；关联主事件档案为 `XcodeSpy` 篡改开源 iOS 动画工程 Run Script 植入 `EggShell` 窃听案）
* `XcodeSpy.zip` 归档包（SHA-256：`e0318520361451dd23ea4bf682e2784711a86fdfbed11c0fb31c187c1c6ab103`）：[XcodeSpy_6d93a714dd00_XcodeSpy.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/XcodeSpy_6d93a714dd00_XcodeSpy.zip) / [XcodeSpy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/XcodeSpy.zip)
