# [sample] OSX.Mokes 跨平台 Qt 后门结合输入事件合成与静默截屏实测分析（8642c201）

* **攻击类型**：高危权限诱导 · macOS 跨平台 Qt 后门诱导多类 TCC 高敏授权与后台静默窃密
* **活跃时间与地区**：收录于卡巴斯基 Securelist《The Missing Piece》及 Objective-See 研究档案（`M4-03`） · 面向 macOS 桌面用户的跨平台后门样本，原文未披露具体感染数量与国家分布
* **涉事软件与样本**：
  * **恶意家族与归档成员**：`OSX.Mokes`（`Mokes.zip`，压缩包大小 `12,221,198` 字节，内含 `Mokes/A/Mokes`、`Mokes/B/mac`、`Mokes/readme.txt`；历史家族报告亦曾记录其仿冒 Dropbox / Firefox 等常见桌面软件或办公工具组件）
  * **载体形态与架构**：`x86_64` Mach-O 跨平台 C++/Qt 可执行体（保留完整 Qt 运行时及 `QNSWindowHelper` / `QNSViewMouseMoveHelper` / `QMacAccessibilityElement` 等 AppKit 桥接类；Objective-See 档案记录双变体为未签名二进制）
  * **高敏系统能力与目标**：`_CGEventPost`（全局鼠标/键盘输入合成）、`_CGDisplayCreateImageForRect` / `CGDisplayCreateImage`（静默屏幕捕获）、`_CWKeychainCopyPassword` / `_CWKeychainCopyEAPUsernameAndPassword`（Wi-Fi 钥匙串凭据读取）、`AVCaptureVideoDataOutputSampleBufferDelegate`（摄像头视频帧采集）、`_NSAccessibilityFocusedUIElementAttribute`（辅助功能焦点窗口与控件树枚举）；同家族披露特征另含 `LSUIElement` 后台隐身、`LaunchAgents/%2.plist` 持久化与 `Mnemonic` 加密助记词扫描
  * **样本哈希与本地总库**：SHA-256 `8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26`（本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Mokes_8642c201b1d90eb4.zip`；包内 `readme.txt` SHA-256 `cf2667c7e485fbbd4cb205f8f7d5f1a0ea01a519f811c36e41c938bd1e1aff1b`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：常规 Qt 桌面应用伪装投递与落地

* **行为序列与强迫交互**：
  1. 样本以 `Mokes.zip` 归档形式传播（内含 `Mokes/A/Mokes` 与 `Mokes/B/mac` 两个跨平台 C++/Qt 编译的 `x86_64` Mach-O 载荷），链接 `AppKit`、`AVFoundation`、`CoreWLAN`、`Security`、`IOKit`、`DiskArbitration`、`CoreAudio` 等 23 个系统框架，呈现普通桌面 GUI 进程外观。
  2. 按卡巴斯基 Securelist 与 Objective-See 公开家族资料记录，Mokes 在野常仿冒 Dropbox、Firefox 或常规办公/工具软件组件运行，以常规软件身份启动进入主流程（本地静态提取未含自定义 `Info.plist` 明文，且符号表中未见 `osascript` 或 `NSAlert` 假密码弹窗符号，表明其不通过自绘假密码框诱导，而是直接依赖合法应用伪装并触发系统原生 TCC 授权流程）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（静态符号表中未见自绘弹窗或诱骗文本明文字符串，同家族历史报告仅转述其以合法软件正常工作为由引导授权）。

#### 阶段 2：触发多类 macOS 系统 TCC 高敏权限级联授权

* **行为序列与强迫交互**：
  1. 程序运行后，围绕输入控制、屏幕捕获与音视频采集依次调用系统底层接口，触发 macOS 原生系统级 TCC（Transparency, Consent, and Control）授权弹窗：
     - 首次调用 `AVCaptureSession` 相关摄像头采集接口时触发「摄像头」权限弹窗；
     - 首次调用 `_CGDisplayCreateImageForRect` 时触发「屏幕录制（Screen Recording）」授权弹窗；
     - 调用 `_CGEventPost` 结合 `_NSAccessibilityFocusedUIElementAttribute` 等辅助功能 API 时触发「辅助功能 / 输入监控」授权弹窗。
  2. 系统原生 TCC 弹窗仅显示固定授权提示与「允许 / 不允许」按钮，结合同家族行为特征，恶意软件借助合法办公或工具软件外衣引导用户逐项放行，形成一次落地后的多权限级联授权效果。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 同家族公开资料记载，Mokes 常以合法办公或工具软件「需要授权才能正常工作」为由，引导用户逐一点击系统 TCC 授权框的允许按钮（本样本静态提取中未见定制弹窗文案明文）。

![阶段 2 实景（本机实拍 · 同行为序列机制参照）：macOS 多类 TCC 高敏权限（屏幕录制 Screen Recording、摄像头 Camera、麦克风 Microphone、辅助功能 Accessibility）引导授权界面参照，展示桌面应用一次性串联引导用户前往系统设置开启多组高敏隐私开关的典型界面布局](../../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：后台隐身驻留、输入事件注入与持续监控窃密

* **行为序列与强迫交互**：
  1. 在权限就绪后，恶意载荷通过 `_CGEventPost` 合成全局键盘与鼠标事件，实现跨窗口输入注入与交互操控；同时借助 `_NSAccessibilityFocusedUIElementAttribute` 等无障碍属性枚举当前焦点窗口与控件树。
  2. 持续信息窃取路径涵盖：调用 `_CGDisplayCreateImageForRect` 静默截取屏幕画面（Securelist / Objective-See 报告记载该家族按每 30 秒周期静默截屏以捕获密码框、文档与聊天内容）；通过 `AVCaptureVideoDataOutputSampleBufferDelegate` 的 `captureOutput:didOutputSampleBuffer` 回调捕获摄像头帧；调用 CoreWLAN 框架 `_CWKeychainCopyPassword` 与 `_CWKeychainCopyEAPUsernameAndPassword` 读取 Wi-Fi 钥匙串凭据。
  3. 按卡巴斯基与 Objective-See 对 Mokes 家族的公开剖析，载荷还结合 `LSUIElement` 隐藏程序坞图标、写入 `LaunchAgents/%2.plist` 实现开机持久化，扫描桌面文档与 `Mnemonic` 加密助记词及录制麦克风音频，并通过加密配置定期回连 C2 上传窃密数据（相关持久化路径、C2 地址与 30 秒周期在本地提取的静态符号摘要中未见明文，疑似加密或混淆存储）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **压缩包结构与成员清单（本地磁盘核验）**：
  * `Mokes.zip`（SHA-256 `8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26`，`12,221,198` 字节，ZIP magic `504b0304`），包含 3 个成员：`Mokes/A/Mokes`、`Mokes/B/mac`、`Mokes/readme.txt`（400 字节，SHA-256 `cf2667c7e485fbbd4cb205f8f7d5f1a0ea01a519f811c36e41c938bd1e1aff1b`，内列 Securelist、Objective-See 与 VirusTotal 参考链接）。
* **Mach-O 符号表与 Objective-C 运行时实测锚点**：
  * **框架与 Qt 运行时**：`x86_64` Mach-O 可执行文件链接 `AppKit`、`AVFoundation`、`CoreWLAN`、`Security`、`IOKit`、`DiskArbitration`、`CoreAudio`、`Carbon`、`libobjc.A` 等 23 个系统框架，包含 Qt 类 `QNSWindowHelper`、`QNSViewMouseMoveHelper`、`QMacAccessibilityElement`（表明其为 Qt/C++ 跨平台编译产物并集成 AppKit 无障碍桥接）。
  * **输入注入与截屏 API（`LC_SYMTAB`）**：直接导入 `_CGEventPost`（输入事件合成）与 `_CGDisplayCreateImageForRect`（屏幕图像捕获）。
  * **Wi-Fi 钥匙串与摄像头窃取符号**：直接导入 CoreWLAN 钥匙串函数 `_CWKeychainCopyPassword` 与 `_CWKeychainCopyEAPUsernameAndPassword`；包含 `_AVCaptureSessionDidStartRunningNotification` 通知及 `AVCaptureVideoDataOutputSampleBufferDelegate` 协议回调 `captureOutput:didOutputSampleBuffer`。
  * **辅助功能查询符号**：导入 `_NSAccessibilityFocusedUIElementAttribute` 等属性符号（注：部分 `_NSAccessibility*` 符号亦与 Qt 自带无障碍桥接 `QMacAccessibilityElement` 存在重叠）。
  * **静态边界说明**：本地提取的符号摘要未包含 `Info.plist` 字段、`signing_id` / `Entitlements`、C2 域名、定时常量及 `osascript` / `NSAlert` 假密码框符号，相关 C2 通信、30 秒截屏周期、`LSUIElement` 隐身与 `LaunchAgents/%2.plist` 持久化特征系依据同家族公开权威报告对照归档。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See Blog: blog_0x45 (OSX.Mokes 样本参考，引自样本包内 readme.txt)](https://objective-see.com/blog/blog_0x45.html)
  * 样本包内 `readme.txt` 另引卡巴斯基 Securelist《The Missing Piece》研究博文与两条 VirusTotal 检索记录。
* **真实下载样本**：
  * SHA-256：`8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Mokes_8642c201b1d90eb4.zip`
