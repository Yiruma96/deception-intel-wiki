# [sample] [良性对照] macOS hammerspoon (automation_tool) 合规权限引导与按需交互实证

* **攻击类型**：良性对照样本（Benign Control · 专业自动化工具按需温和索权对照，用于端侧防误报基准，非恶意攻击）
* **活跃时间与地区**：开源对照样本（未标注特定地域与涉案事件 · 收录于本地 macOS 良性对照样本库，仅含本单包实样 `1` 份）
* **涉事软件与样本**：
  * **开源项目与平台**：`hammerspoon`（品类 `automation_tool`，开源上游 `Hammerspoon/hammerspoon`，macOS 桌面端）
  * **涉事二进制与包标识**：`Hammerspoon.app_Contents_MacOS_Hammerspoon`（文件大小 `10,355,264` B）
  * **样本 SHA-256**：`35ddf568c624246683b217c8df0061c99feea4afc1a65444c175c88e1c155b17`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-automation_tool_35ddf568c6242466.app_Contents_MacOS_Hammerspoon`（原解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_Hammerspoon_hammerspoon\Hammerspoon.app_Contents_MacOS_Hammerspoon`）
  * **声明权限说明项**：`NSAppleEventsUsageDescription`、`NSCameraUsageDescription`、`NSLocationAlwaysUsageDescription`、`NSMicrophoneUsageDescription`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实业务主界面呈现

* **行为序列与强迫交互**：
  1. 用户启动 `hammerspoon` 后，应用冷启动直接进入真实可用的自动化工具业务界面，不存在虚假系统故障报错、错误码恐吓或阻断性弹窗。
  2. 窗口宿主标识（`window_owner_bundle`）与界面声称品牌 `hammerspoon` 完全一致，不隐藏 Dock 图标，也不冒充 `System Preferences` 或 `SecurityAgent` 等系统服务进程。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；冷启动阶段不呈现任何恐吓性或伪造系统提示文案。

#### 阶段 2：用户主动触发功能与按需透明权限引导

* **行为序列与强迫交互**：
  1. 仅当用户在应用内主动点击或启用特定扩展功能（如应用自动化控制、相机访问、`hs.location` 定位或 `hs.noises` 麦克风监听）时，系统才按需触发对应的标准权限请求。
  2. 权限说明文案与实际业务功能保持强一致，明确告知用户权限用途，并完整保留取消、跳过或稍后启用的降级退路，无冷启动强锁死循环。

![阶段 2 实景（官方真实界面对照）：macOS 良性按需权限引导参考界面——OBS Studio 菜单中「Review App Permissions...」（标号 ①）打开深色「Review App Permissions」弹窗，透明列出 Screen Recording、Camera、Microphone、Accessibility 四项权限用途及各自「Open ... Preferences」按钮（标号 ② 至 ⑤），底部保留「Continue」跳过退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；应用仅通过标准 `Info.plist` 权限说明字符串向用户透明披露用途（原文摘录见下方静态配置节）。

#### 阶段 3：系统授权确认与无对抗正常流转

* **行为序列与强迫交互**：
  1. 用户在标准系统权限提示中可自主选择允许或拒绝；若拒绝授权，应用仅对相关扩展子功能降级，不出现死循环重弹窗口。
  2. 全流程不存在跨窗口合成点击、防撤权阻断或窃密行为。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Info.plist` 原生权限用途声明（明文可读，与业务功能一致）**：
  ```text
  NSAppleEventsUsageDescription   = "Hammerspoon needs to send events to automate applications."
  NSCameraUsageDescription        = "Some Hammerspoon extensions require access to the camera."
  NSLocationAlwaysUsageDescription = "Some Hammerspoon extensions (such as hs.location) require access to your location."
  NSMicrophoneUsageDescription    = "Some Hammerspoon extensions (such as hs.noises) require access to the microphone."
  ```
* **界面与行为核验特征**：
  * 控件树文本为常规可读明文，未采用隐藏文本或遮罩对抗。
  * 按需触发 macOS 标准权限请求，无冷启动强锁死循环与跨窗合成点击防撤权机制。
  * 窗口宿主包标识与声称品牌 `hammerspoon` 一致，无 `System Preferences` / `SecurityAgent` 进程伪装行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hammerspoon/hammerspoon（GitHub 开源仓库）](https://github.com/Hammerspoon/hammerspoon)
* **真实下载样本**：
  * SHA-256：`35ddf568c624246683b217c8df0061c99feea4afc1a65444c175c88e1c155b17`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-automation_tool_35ddf568c6242466.app_Contents_MacOS_Hammerspoon`
