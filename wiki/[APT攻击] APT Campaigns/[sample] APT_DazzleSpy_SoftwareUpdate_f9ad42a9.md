# [sample] 亚洲水坑 APT 木马 DazzleSpy 冒充系统更新与全能窃密事件（softwareupdate / f9ad42a9）

* **攻击类型**：APT 水坑浏览器漏洞投递 / 系统组件马甲冒充（`softwareupdate` 身份伪装 + 辅助功能、音视频与钥匙串窃密）
* **活跃时间与地区**：公开分析披露于 2022 年 1 月 · 亚洲地区（公开分析指向香港相关新闻站点水坑攻击）；针对 macOS 终端用户；未披露具体感染量与涉案金额。
* **涉事软件与样本**：
  * 恶意家族：`DazzleSpy`
  * 伪装系统组件：`DazzleSpy/softwareupdate`（冒充苹果官方 `/usr/sbin/softwareupdate` 更新程序）
  * 载荷形态与签名：Mach-O `x86_64` 原生可执行文件，`708,720` 字节，无代码签名（`signed=false`，无 Entitlements、无证书）
  * 链接框架与关键权限能力：`Security.framework`、`AVFoundation`、`VideoToolbox`、`CoreMedia`、`CoreWLAN`（涉及钥匙串读取、辅助功能、屏幕/音视频采集与命令执行）
  * 内部构建路径泄漏：`/Users/wangping/pangu/create_source/poke/osxrk_commandLine/module/KeychainClassObject.m` / `.o`
  * 样本哈希：核心载荷 SHA-256 `f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348`；原始档案记录归档 `DazzleSpy.zip` SHA-256 `4537f8ebbc18524672c0f82d065c17e1b44c0caaaeabc9e857fe55a4cc717a52`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/DazzleSpy_f9ad42a9bd9a_DazzleSpy.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/DazzleSpy_f9ad42a9bd9ade18.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：水坑页面漏洞投递

* **行为序列与强迫交互**：
  1. 据公开同族分析，攻击者通过在亚洲/香港相关新闻站点植入水坑攻击页面，利用浏览器漏洞向访问目标投递恶意载荷。
  2. 载荷最终在受害者 macOS 终端落地为 `708,720` 字节的单文件 `x86_64` Mach-O 可执行程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统更新组件马甲伪装

* **行为序列与强迫交互**：
  1. 恶意可执行文件直接命名为 `softwareupdate`，与 macOS 官方系统更新工具 `/usr/sbin/softwareupdate` 同名，以此降低管理员与安全排查人员肉眼审查时的警惕性。
  2. 二进制内部包含 `AutoupdateClassObject` 类以进一步伪装自动更新逻辑；虽未携带任何苹果代码签名（`signed=false`），但依托系统进程命名获取外观信任。据公开同族分析，该木马通过 `LaunchAgent` 实现持久化驻留（静态二进制中未检出明文 plist 路径字符串）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借壳系统原生辅助功能 TCC 授权

* **行为序列与强迫交互**：
  1. 样本本身不自绘虚假密码输入框或社工弹窗，而是直接调用 `_AXIsProcessTrustedWithOptions` 触发 macOS 系统原生的辅助功能（Accessibility）TCC 授权提示框。
  2. 借助进程名 `softwareupdate` 充当发起主体，诱导用户在面对系统级软件更新控制权限询问时点击允许。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 木马不自绘弹窗，而是通过 `_AXIsProcessTrustedWithOptions` 触发系统原生辅助功能授权弹窗，使系统弹窗中呈现的请求主体成为 `softwareupdate`（原文转述其效果相当于提示“softwareupdate 想要控制这台电脑”），借系统组件名称将原生 TCC 提示转化为可信诱导。

#### 阶段 4：钥匙串枚举、音视频采集与命令执行

* **行为序列与强迫交互**：
  1. 调用 `KeychainClassObject` 相关方法与 `_SecItemCopyMatching` 遍历导出系统钥匙串全类目数据，包括通用密码、互联网密码、证书与身份私钥，并附带 `unzipFile:toPath:` 打包能力。
  2. 借助 `AVCaptureScreenInput` 与 `AVCaptureSession`（链接 `AVFoundation`、`VideoToolbox`、`CoreMedia`）实施屏幕录制及摄像头、麦克风音视频采集，利用 `_CGEventPost` 注入合成事件、CoreWLAN 采集 Wi-Fi 信息、`_IORegisterForSystemPower` 监听电源与休眠事件，并通过 `_NSTask` 执行系统命令（注：本地静态二进制 `urls=[]`，无明文 C2 URL，回连地址需通过动态分析还原）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与基本参数**：解包实体 `DazzleSpy/softwareupdate` 为 `708,720` 字节的 `x86_64` Mach-O 可执行文件（魔数 `cffaedfe`），无加壳，总计 `5,383` 个符号；代码签名字段显示无签名（`code_sig.signed=false`，无 Entitlements、无证书）。
* **Objective-C 类、方法与源码路径泄漏**：
  * 伪装与窃密类：`AutoupdateClassObject`、`KeychainClassObject`
  * 钥匙串与打包方法：`-[KeychainClassObject getKeychainObjectsForSecClass:]`、`-getPasswordFromSecKeychainItemRef:`、`-dumpKeychain`、`-printGenericPassword`、`-printInternetPassword`、`-printCertificate`、`-printIdentity`、`-unzipFile:toPath:`
  * 构建工程路径泄漏：`/Users/wangping/pangu/create_source/poke/osxrk_commandLine/module/KeychainClassObject.o` 与 `KeychainClassObject.m`
* **关键导入系统 API 符号与字符串**：
  * 导入符号：`_AXIsProcessTrustedWithOptions`、`_CGEventPost`、`_OBJC_CLASS_$_AVCaptureScreenInput`、`_AVCaptureSession`、`_IORegisterForSystemPower`、`_NSTask`、`_SecItemCopyMatching`
  * 链接框架：`/System/Library/Frameworks/Security.framework`、`AVFoundation`、`VideoToolbox`、`CoreMedia`、`CoreWLAN`
  * 明文字符串：`'No Generic Password Keychain items found.'` 等各类目钥匙串空结果提示字符串；`urls=[]`（无明文 C2 URL）。
* **静态与动态边界说明**：上述钥匙串枚举、辅助功能检查、屏幕/音视频采集、事件注入、电源监控及命令执行能力均由二进制符号表与 Objective-C 方法直接证实；水坑投递页面细节与 `LaunchAgent` 持久化路径在二进制静态串中未显式出现，系结合公开同族分析补充。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于 Objective-See 本地样本归档与静态逆向整理；随包 `readme.txt` 附有 Objective-See `blog_0x6D` 与 WeLiveSecurity 2022 年 1 月 25 日公开分析引用；关联母事件档案为 `[APT] DazzleSpy亚洲水坑攻击macOS间谍木马与钥匙串及辅助功能窃密.md`）。
* **真实下载样本**：
  * 核心载荷 SHA-256：`f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348`（`DazzleSpy/softwareupdate`）
  * 归档记录 SHA-256：`4537f8ebbc18524672c0f82d065c17e1b44c0caaaeabc9e857fe55a4cc717a52`（`DazzleSpy.zip`）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/DazzleSpy_f9ad42a9bd9a_DazzleSpy.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/DazzleSpy_f9ad42a9bd9ade18.bin`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/f9ad42a9bd9ade18/inner_extracted/f9ad42a9_softwareupdate`）
