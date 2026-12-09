# [sample] [良性对照] macOS iTerm2 (terminal_emulator) 合规权限引导与按需交互实证

* **攻击类型**：良性对照样本（Benign Control · 终端仿真器按需温和索权对照，用于端侧防误报基准，非恶意攻击）
* **活跃时间与地区**：开源对照样本（未标注特定地域与涉案事件 · 收录于本地 macOS 良性对照样本库，仅含本单包实样 `1` 份）
* **涉事软件与样本**：
  * **开源项目与平台**：`iTerm2`（品类 `terminal_emulator`，开源上游 `gnachman/iTerm2`，macOS 桌面端）
  * **涉事二进制与包标识**：`iTerm.app_Contents_MacOS_iTerm2`（文件大小 `143,745,392` B）
  * **样本 SHA-256**：`8d7926c217330d89bbf33828eb6b66dd06e80fd49e68555b897684241407099a`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-terminal_emulator_8d7926c217330d89.app_Contents_MacOS_iTerm2`（原解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_gnachman_iTerm2\iTerm.app_Contents_MacOS_iTerm2`）
  * **声明权限说明项**：`NSBluetoothAlwaysUsageDescription`、`NSCalendarsUsageDescription`、`NSCameraUsageDescription`、`NSContactsUsageDescription`、`NSLocationAlwaysUsageDescription`、`NSLocationUsageDescription`、`NSLocationWhenInUseUsageDescription`、`NSMicrophoneUsageDescription`、`NSSpeechRecognitionUsageDescription`、`NSRemindersUsageDescription`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实业务主界面呈现

* **行为序列与强迫交互**：
  1. 用户启动 `iTerm2` 后，冷启动直接进入真实可用的终端仿真器主窗口，无假故障报错阻断，无隐藏 Dock 冒充系统服务行为。
  2. 窗口宿主标识（`window_owner_bundle`）与声称品牌 `iTerm2` 完全一致，绝不冒充 `System Preferences` 或 `SecurityAgent`。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；冷启动无任何虚假报错或恐吓弹窗。

#### 阶段 2：用户主动触发功能与按需透明权限引导

* **行为序列与强迫交互**：
  1. 当用户或其终端内运行的子程序主动调用特定系统资源（如蓝牙、日历、相机、通讯录、定位、麦克风、语音识别或提醒事项）时，应用按需触发 macOS 标准权限提示。
  2. 提示内容明确告知是 `iTerm2` 中运行的应用程序需要使用对应资源，并保留取消或拒绝的降级退路，无冷启动强锁死循环。

![阶段 2 实景（官方真实界面对照）：macOS 良性按需权限引导参考界面——OBS Studio 菜单中「Review App Permissions...」（标号 ①）打开深色「Review App Permissions」弹窗，透明列出 Screen Recording、Camera、Microphone、Accessibility 四项权限用途及各自「Open ... Preferences」按钮（标号 ② 至 ⑤），底部保留「Continue」跳过退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；应用仅通过标准 `Info.plist` 用途说明字符串向用户透明披露权限需求（原文摘录见下方静态配置节）。

#### 阶段 3：系统授权确认与无对抗正常流转

* **行为序列与强迫交互**：
  1. 用户可按需授权或拒绝单项系统资源访问，拒绝后终端基础业务仍可正常使用，不触发死循环重弹。
  2. 全流程不存在跨窗口合成点击、防撤权阻断或恶意数据窃取。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Info.plist` 原生权限用途声明（明文可读，逐项对应系统资源用途）**：
  ```text
  NSBluetoothAlwaysUsageDescription    = "An application in iTerm2 wants to use Bluetooth."
  NSCalendarsUsageDescription          = "An application in iTerm2 wants to use Calendar data."
  NSCameraUsageDescription             = "An application in iTerm2 wants to use the camera."
  NSContactsUsageDescription           = "An application in iTerm2 wants to use your contacts."
  NSLocationAlwaysUsageDescription     = "An application in iTerm2 wants to use your location information, even in the background."
  NSLocationUsageDescription           = "An application in iTerm2 wants to use your location information."
  NSLocationWhenInUseUsageDescription  = "An application in iTerm2 wants to use your location information while active."
  NSMicrophoneUsageDescription         = "An application in iTerm2 wants to use your microphone."
  NSSpeechRecognitionUsageDescription  = "An application in iTerm2 wants to use speech recognition."
  NSRemindersUsageDescription          = "An application in iTerm2 wants to use your reminders."
  ```
* **界面与行为核验特征**：
  * 控件树文本为常规可读明文，按需触发系统标准权限请求，无冷启动强锁死循环。
  * `window_owner_bundle` 与声称品牌 `iTerm2` 完全一致，保留取消/跳过降级通道，零死循环重弹与跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [gnachman/iTerm2（GitHub 开源仓库）](https://github.com/gnachman/iTerm2)
* **真实下载样本**：
  * SHA-256：`8d7926c217330d89bbf33828eb6b66dd06e80fd49e68555b897684241407099a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-terminal_emulator_8d7926c217330d89.app_Contents_MacOS_iTerm2`
