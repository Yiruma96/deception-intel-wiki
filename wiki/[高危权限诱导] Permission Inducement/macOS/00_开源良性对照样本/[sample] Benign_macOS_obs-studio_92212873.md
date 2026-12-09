# [sample] 良性对照：macOS 开源录屏推流工具 obs-studio 身份一致与透明权限清单引导实证（92212873）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 录屏与直播推流工具保持真实应用标识并按需透明列明屏幕录制、摄像头、麦克风及辅助功能权限用途，用于端侧反诱骗检测低误报基线校准）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `obsproject/obs-studio`，本地归档版本 `OBS-Studio-33.0.3-macOS-Apple.dmg`） · 跨地区通用开源桌面工具，无恶意发案与受害感染指标
* **涉事软件与样本**：开源应用 `obs-studio` / `OBS Studio`（品类 `broadcast_recorder` · 版本 `33.0.3` Apple Silicon） · 开源仓库 `https://github.com/obsproject/obs-studio` · 安装包 `OBS-Studio-33.0.3-macOS-Apple.dmg`（`209,590,030` B） · SHA-256 `92212873b6f84c54285203cac3f846590ac00dfad76b312cf266100ff5edf0c8` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-broadcast_recorder_92212873b6f84c54.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实身份呈现（标识透明一致、零系统伪装）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱骗）。用户安装 `OBS-Studio-33.0.3-macOS-Apple.dmg` 后冷启动应用，直接进入 `OBS Studio` 真实可用的录屏与推流业务主界面。
  2. 应用窗口标题、菜单栏应用名（`OBS Studio`）、宿主包名与实际录屏推流功能完全一致，绝不隐藏 Dock 图标冒充系统后台服务，亦不仿冒 `System Preferences` / `SecurityAgent` 或弹出虚假系统故障报错阻断主界面。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立恐吓或诱骗弹窗文案（本样本为良性对照，冷启动不含故障恐吓或假系统提示）。

#### 阶段 2：按需触发透明权限审阅清单（逐项说明用途并保留跳过退路）

* **行为序列与强迫交互**：
  1. 用户主动触发采集相关子功能或通过顶部 `OBS Studio` 菜单进入 `Review App Permissions` 窗口时，应用弹出原生透明权限清单面板。
  2. 面板明确说明相关权限仅用于特定功能、并非运行应用的强制前提（用户可随时稍后再启用），并将 **Screen Recording（屏幕录制）**、**Camera（摄像头）**、**Microphone（麦克风）** 与 **Accessibility（辅助功能）** 逐项拆解说明对应用途，每项配以独立的 `Open ... Preferences` 按钮以及底部的 `Continue` 退路按钮，不强制一次性交出全部权限。
* **真实诱骗原话 / 界面文案**：

> **【官方 `OBS Studio` 「Review App Permissions」窗口实景界面文案（英语）】**
> * **总览说明**：`"OBS Studio requires your permission to be able to provide certain features. It is recommended to enable these permissions, but they are not required to use the app. You can always enable them later."`（直译：“OBS Studio 需要您的权限以提供特定功能。建议启用这些权限，但它们并非使用本应用所必需。您随时可以在之后启用它们。”）
> * **屏幕录制说明**：`"Screen Recording / OBS requires this permission to be able to capture your screen."` / `"Open Screen Recording Preferences"`（直译：“屏幕录制 / OBS 需要此权限以捕获您的屏幕。” / “打开屏幕录制偏好设置”）
> * **摄像头说明**：`"Camera / This permission is needed in order to capture content from a webcam or capture card."` / `"Open Camera Preferences"`（直译：“摄像头 / 需要此权限以从网络摄像头或采集卡捕获内容。” / “打开摄像头偏好设置”）
> * **麦克风说明**：`"Microphone / OBS requires this permission if you want to capture your microphone."` / `"Open Microphone Preferences"`（直译：“麦克风 / 如您希望捕获麦克风音频，OBS 需要此权限。” / “打开麦克风偏好设置”）
> * **辅助功能说明**：`"Accessibility / For keyboard shortcuts (hotkeys) to work while other apps are focused, please enable this permission."` / `"Open Accessibility Preferences"`（直译：“辅助功能 / 为使快捷键（热键）在其他应用处于焦点时仍能工作，请启用此权限。” / “打开辅助功能偏好设置”）
> * **复查入口与继续按钮**：`"You can re-open this dialog via the OBS Studio menu."` / `"Continue"`（直译：“您可以通过 OBS Studio 菜单重新打开此对话框。” / “继续”）

![阶段 2 实景（官方真实界面）：OBS Studio 顶部菜单栏高亮「Review App Permissions」（标注①），右侧展开深色「Review App Permissions」窗口，透明列明 Screen Recording、Camera、Microphone、Accessibility 四项权限用途及对应「Open ... Preferences」跳转按钮（标注②至⑤），底部提供非阻塞的「Continue」按钮](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：按需跳转系统原生「隐私与安全性」面板（无冷启动强锁死循环）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击某一项权限对应的 `Open ... Preferences` 按钮时，应用才按需跳转至 macOS 原生「系统设置 → 隐私与安全性（Privacy & Security）」对应开关面板，由用户自主决定是否授予。
  2. 经公证签名的正规工具遵循系统标准隐私偏好面板规范，用户可在系统设置中随时查看、管理与撤销授权；若用户暂不授权并点击 `Continue` 返回，主界面仍可常规使用，绝不触发无退路强跳或死循环重弹。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立对话逐字原话（遵循 macOS 原生系统隐私面板交互，无恶意话术）。

![阶段 3 实景（macOS「隐私与安全性」官方系统设置面板参照图）：展示 macOS 原生 Privacy & Security 面板结构，包含应用来源策略（App Store & Known Developers）、以 "Example App" 为例的拦截与「Open Anyway」提示以及 FileVault / Lockdown Mode 开关，正规应用授权均在此系统标准入口下透明可控](../../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 4：常规录屏与推流运行（零防撤权与零静默窃密）

* **行为序列与强迫交互**：
  1. 授权完成后，`obs-studio` 仅在用户主动发起录制或推流会话时按所配置场景捕获画面或音视频流。
  2. 应用内部不包含跨窗合成点击防撤权逻辑，亦无后台静默盗录外传、伪造密码框窃密或阻断用户撤销 TCC 权限的对抗行为。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段具体交互话术（本样本为良性对照，无窃密或防撤权行为）。

---

### 真实样本静态逆向与代码对抗特征

* **安装包归档信息（已逐字节核验）**：本地落盘安装包 `OBS-Studio-33.0.3-macOS-Apple.dmg`（`209,590,030` B，SHA-256 `92212873b6f84c54285203cac3f846590ac00dfad76b312cf266100ff5edf0c8`），对应开源仓库 `obsproject/obs-studio`。
* **与恶意权限诱骗样本的关键区分特征**：① 宿主包名、菜单名称与窗口声称品牌 `obs-studio`（`OBS Studio`）100% 一致，绝不冒充 `System Preferences` 或 `SecurityAgent`；② 冷启动直入可用业务主界面，零虚假故障错误码恐吓；③ 在「Review App Permissions」清单中明确告知权限并非强制前提并保留 `Continue` 退路，按需引导系统标准权限请求，零死循环重弹、零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [obsproject/obs-studio 官方 GitHub 仓库](https://github.com/obsproject/obs-studio)
* **真实下载样本**：
  * SHA-256：`92212873b6f84c54285203cac3f846590ac00dfad76b312cf266100ff5edf0c8`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-broadcast_recorder_92212873b6f84c54.dmg`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\obsproject__obs-studio\OBS-Studio-33.0.3-macOS-Apple.dmg`
