# [sample] [良性对照] macOS 开源录屏工具 Azayaka 合规按需权限引导良性对照样本（8069c74c）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · macOS 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：2025–2026 年（本地二进制实样核验）· 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * 应用名称与品类：`Azayaka`（开源屏幕录制工具 `screen_recorder`）
  * 开源上游开发者：`Mnpn`（GitHub 仓库 `Mnpn/Azayaka`）
  * 主程序二进制：`Azayaka.app_Contents_MacOS_Azayaka`（`1,260,464` 字节）
  * 系统设置深链记录：`x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture`、`x-apple.systempreferences:com.apple.preference.security?Privacy_Microphone`
  * 完整 SHA-256：`8069c74c0d6ecd43b11eadbf3f4db2990bce174cea927742933864b1675cf42b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-screen_recorder_8069c74c0d6ecd43.app_Contents_MacOS_Azayaka`（原数据集归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_Mnpn_Azayaka\Azayaka.app_Contents_MacOS_Azayaka`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：冷启动直入真实菜单栏主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并启动 `Azayaka`。
  2. 冷启动直接进入真实可用的 macOS 菜单栏下拉功能界面，完整展示仅音频录制（`AUDIO-ONLY`）、显示器录制（`DISPLAYS`）、单窗口录制列表（`WINDOWS`）以及 `Preferences…`、`Quit Azayaka` 控制项。
  3. 窗口品牌、包名与实际业务功能完全一致，不隐藏身份，不冒充 `System Preferences` 或 `SecurityAgent` 等苹果系统组件，无虚假故障报错阻断交互。
* **真实诱骗原话 / 界面文案**：

> **【官方主界面菜单栏常规功能条目（`Azayaka` 官方界面实录，非诱骗话术）】**
> * `"AUDIO-ONLY / System Audio / DISPLAYS / Built-in Retina Display (Main) / WINDOWS / Preferences… / Quit Azayaka"`（仅音频 / 系统音频 / 显示器 / 内建视网膜显示器(主显示器) / 窗口列表 / 偏好设置… / 退出 Azayaka）

![阶段 1 实景（官方真实主界面）：开源工具 Azayaka 菜单栏下拉菜单展示 AUDIO-ONLY、DISPLAYS（Built-in Retina Display Main）、WINDOWS（IINA/Finder/Tot/Mail/Preview）以及 Preferences…、Quit Azayaka，与工具本身业务完全一致](../../../assets/samples/macos/oss_official_Mnpn__Azayaka.png)

#### 阶段 2：按需触发录制与麦克风子功能时的透明权限引导（保留取消退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击屏幕录制或同步麦克风录音等高危子功能时，应用才弹出与业务功能强一致的透明权限说明，并保留取消或稍后设置的降级退路，绝不在冷启动阶段强锁死循环。
  2. 应用在麦克风权限描述（`NSMicrophoneUsageDescription`）中明确交代用途，并在引导进入系统设置时使用标准 URL Scheme 深链 `x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture` 与 `x-apple.systempreferences:com.apple.preference.security?Privacy_Microphone` 精准定位对应系统隐私面板。
* **真实诱骗原话 / 界面文案**：

> **【应用权限用途说明原文（`Info.plist` → `NSMicrophoneUsageDescription`）】**
> * `"Azayaka needs this permission to record your microphone alongside your display's content."`（Azayaka 需要此权限以在录制屏幕内容的同时录制您的麦克风。）

![阶段 2 实景（同序列官方真实权限界面参照）：开源工具 OBS Studio 的「Review App Permissions」透明权限清单弹窗参照图，展示合规录屏/音视频软件在触发对应功能时透明列出 Screen Recording、Camera、Microphone、Accessibility 用途及跳转按钮并保留 Continue 按钮退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

![阶段 2 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：Azayaka 以自身品牌图标弹出「Azayaka needs permissions!」三按钮透明权限引导框（明确解释即使仅录音频亦需录屏权限），并同时提供 Open Settings、Okay 与 No thanks, quit 完整退路](../../../assets/samples/macos/8069c74c0d6e_sequoia_ai_step1.png)

![阶段 2 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：点击 Open Settings 后按标准深链 Privacy_ScreenCapture 精准跳转至「System Settings → Screen & System Audio Recording」系统隐私面板，绝不伪造系统窗或强锁屏幕](../../../assets/samples/macos/8069c74c0d6e_sequoia_ai_step2.png)

![阶段 3 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：用户未授予录屏权限直接关闭系统设置后零重弹循环，点击菜单栏图标仅温和灰显「Azayaka requires screen recording permissions.」并保留 Preferences… 与 Quit Azayaka 退出通道](../../../assets/samples/macos/8069c74c0d6e_sequoia_ai_step3.png)

#### 阶段 3：系统设置自主授权与零对抗退出（无防撤权与后台窃密）

* **行为序列与强迫交互**：
  1. 用户在 macOS「系统设置 → 隐私与安全性」的「屏幕录制」与「麦克风」面板中，以 `Azayaka` 真实名称自主勾选授权开关。
  2. 全程零跨窗口合成点击、零隐蔽后台驻留防撤权或凭据钓鱼行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无强迫或诱骗话术）。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 主程序二进制 `Azayaka.app_Contents_MacOS_Azayaka`（SHA-256：`8069c74c0d6ecd43b11eadbf3f4db2990bce174cea927742933864b1675cf42b`，大小 `1,260,464` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`Azayaka`）与 `window_owner_bundle` 真实宿主包名 100% 一致，绝不冒充 `System Preferences / SecurityAgent` 等系统进程。
* **系统设置深链与无对抗特征**：
  * 明确关联两条精准隐私深链：`x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture` 与 `x-apple.systempreferences:com.apple.preference.security?Privacy_Microphone`。
  * 按需触发系统标准权限请求，冷启动直入可用菜单栏界面，零故障错误码恐吓，控件树文本为常规可读明文，100% 保留取消/跳过降级通道且零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Azayaka 官方开源仓库（Mnpn/Azayaka）](https://github.com/Mnpn/Azayaka)
* **真实下载样本**：
  * 完整 SHA-256：`8069c74c0d6ecd43b11eadbf3f4db2990bce174cea927742933864b1675cf42b`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-screen_recorder_8069c74c0d6ecd43.app_Contents_MacOS_Azayaka`
  * 原始样本落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_Mnpn_Azayaka\Azayaka.app_Contents_MacOS_Azayaka`
