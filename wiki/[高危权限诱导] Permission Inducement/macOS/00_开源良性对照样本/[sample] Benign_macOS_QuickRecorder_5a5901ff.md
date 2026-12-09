# [sample] macOS 开源轻量级屏幕录制工具 QuickRecorder 合规按需权限引导良性对照样本（5a5901ff）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本（v1.6.9）· 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`QuickRecorder`（轻量级屏幕录制工具 `screen_recorder`）
  * **开源上游开发者**：`lihaoyun6`（GitHub 仓库 `lihaoyun6/QuickRecorder`）
  * **原始安装包与体积**：`QuickRecorder_v1.6.9.dmg`（`4,651,431` 字节）
  * **系统设置深链记录**：
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_Microphone`
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture`
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_Camera`
    * `x-apple.systempreferences:com.apple.preference.sound?input`
  * **完整 SHA-256**：`5a5901ff071a8a081c13224ffa8fa749c73e107b05b856b37e4368ac03d70ed0`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-screen_recorder_5a5901ff071a8a08.dmg`（原始数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\lihaoyun6__QuickRecorder\QuickRecorder_v1.6.9.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安装包获取与冷启动直入主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并挂载 `QuickRecorder_v1.6.9.dmg` 进行常规安装与启动。
  2. 应用冷启动后直接进入真实可用的功能控制栏与录制源选择界面（顶部提供 `System Audio`、`Screen`、`Screen Area`、`Application`、`Window`、`Mobile Device`、`Preferences` 等选项，下方提供屏幕/应用/窗口选择窗口及分辨率、帧率、音视频参数设置），不在启动阶段隐藏身份或冒充 `System Preferences`、`SecurityAgent` 等苹果系统服务进程。
  3. 无虚假系统故障报错、无错误码恐吓，也不存在无退出路径的冷启动强阻断弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方诱骗话术（本样本为良性对照软件；主界面展示真实录屏功能入口与录制对象选择提示）。

![阶段 1 实景（官方真实主界面）：QuickRecorder 官方功能界面组合实景，顶部栏包含 System Audio、Screen、Screen Area、Application、Window、Mobile Device、Preferences 入口，下方展示屏幕、应用与窗口选择界面（如「Please select the window(s) to record」）及 Video/Audio/Shortcuts 设置面板与紫色相机图标，冷启动直入可用业务功能](../../../assets/samples/macos/oss_official_lihaoyun6__QuickRecorder.png)

#### 阶段 2：按需触发高危子功能与透明权限引导（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击录屏、摄像头/移动设备采集或麦克风录音等具体高危子功能时，应用才按需触发与当前业务功能强对应的透明权限说明。
  2. 权限说明在 `Info.plist` 中明确指出摄像头权限用于录制来自摄像头或移动设备的画面（`NSCameraUsageDescription`），麦克风权限用于录制来自麦克风的声音（`NSMicrophoneUsageDescription`），不以“系统崩溃/驱动异常”等虚假借口胁迫授权。
  3. 界面保留完整的“取消 / 稍后设置”等降级退路，用户拒绝后不会陷入死循环重弹或强锁死界面。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术（合规权限用途说明原话见静态特征中的 `Info.plist` 字段记录）。

![阶段 2 实景（同序列官方真实权限界面参照）：macOS 开源工具 OBS Studio 菜单「Review App Permissions...」（标注①）与深色「Review App Permissions」弹窗，透明列出 Screen Recording、Camera、Microphone、Accessibility 四项权限用途及对应「Open ... Preferences」跳转按钮（标注②至⑤），顶部说明权限非强制且可随时在之后开启，底部保留「Continue」退出退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：系统设置透明授权与无对抗结束（零跨窗合成点击）

* **行为序列与强迫交互**：
  1. 若用户同意授权，应用按需通过系统标准深链（`Privacy_Microphone`、`Privacy_ScreenCapture`、`Privacy_Camera`、`sound?input`）引导至 macOS「系统设置」对应原生面板，由用户自主开启开关。
  2. 在系统设置列表中，应用保持真实可查的自身名称与包身份，不通过 `com.apple.*` 命名伪装系统组件。
  3. 授权或取消后流程自然结束，无任何跨窗口合成点击、劫持鼠标或阻止用户撤销权限的防撤权回环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无施害方诱骗话术）。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 样本 `QuickRecorder_v1.6.9.dmg`（SHA-256：`5a5901ff071a8a081c13224ffa8fa749c73e107b05b856b37e4368ac03d70ed0`，大小 `4,651,431` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`QuickRecorder`）与系统底层 `window_owner_bundle` 真实宿主包名保持一致，未伪装系统组件。
* **合规权限声明、系统深链与无对抗特征**：
  * `Info.plist` 声明字段：
    * `NSCameraUsageDescription`：`"QuickRecorder 需要使用此权限以录制来自摄像头或移动设备的画面."`
    * `NSMicrophoneUsageDescription`：`"QuickRecorder 需要使用此权限以录制来自麦克风的声音."`
  * 静态记录的 macOS 系统设置标准深链：
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_Microphone`
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture`
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_Camera`
    * `x-apple.systempreferences:com.apple.preference.sound?input`
  * 界面文本在控件树中为常规可读明文，未采用隐藏层、透明遮罩、图形化混淆文本或不可读控件对抗端侧解析；仅按需触发标准系统设置跳转，无冷启动强锁死循环及跨窗合成点击防撤权逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [QuickRecorder 官方开源仓库（lihaoyun6/QuickRecorder）](https://github.com/lihaoyun6/QuickRecorder)
* **真实下载样本**：
  * 完整 SHA-256：`5a5901ff071a8a081c13224ffa8fa749c73e107b05b856b37e4368ac03d70ed0`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-screen_recorder_5a5901ff071a8a08.dmg`
  * 原始安装包落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\lihaoyun6__QuickRecorder\QuickRecorder_v1.6.9.dmg`
