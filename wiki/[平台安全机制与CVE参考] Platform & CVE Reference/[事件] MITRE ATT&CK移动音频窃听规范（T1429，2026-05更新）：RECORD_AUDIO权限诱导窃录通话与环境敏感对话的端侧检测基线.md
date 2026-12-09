# [事件] MITRE ATT&CK移动音频窃听规范（T1429，2026-05更新）：RECORD_AUDIO权限诱导窃录通话与环境敏感对话的端侧检测基线

* **攻击类型**：信息收集（Collection）· 移动设备音频捕获（Audio Capture）
* **活跃时间与地区**：2017-10-25 创建、2026-05-12 更新（v3.1） · 全球规范（覆盖 Android、iOS 平台） · 规范收录 55 项关联恶意软件或攻击行动实施记录（未披露具体发案数或涉案金额）
* **涉事软件与样本**：涵盖 Android 与 iOS 移动平台；涉及 Android 麦克风权限 `RECORD_AUDIO`、受限特权权限 `CAPTURE_AUDIO_OUTPUT`、音频接口 `AudioRecord` / `MediaRecorder`，以及 iOS `Info.plist` 中的 `NSMicrophoneUsageDescription` 键；代表性关联家族与行动包括 `AbstractEmu`、`Anubis`、`BOULDSPY`、`DocSwap`、`Exodus`、`Fakecalls`、`GodFather`、`GoldenEagle`、`KoSpy`、`LightSpy`、`Monokle`、`Pegasus`、`Skygofree`、`StrongPity`（`PROMETHIUM`）、`VajraSpy`、`ViceLeaker`、`Operation Triangulation` 等（原文未披露具体包名、C2 地址或样本哈希，无本地样本归档）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：麦克风或音频输出访问权限获取

* **行为序列与强迫交互**：
  1. Android 与 iOS 默认均要求应用向用户显式申请设备麦克风访问权限：Android 应用须持有 `RECORD_AUDIO`（访问麦克风）或 `CAPTURE_AUDIO_OUTPUT`（访问音频输出）权限；iOS 应用须在 `Info.plist` 文件中声明 `NSMicrophoneUsageDescription` 键。
  2. 默认情况下，Android 不允许第三方应用持有 `CAPTURE_AUDIO_OUTPUT`（仅 Google 或设备厂商等分发的特权应用可持有）；部分样本会自行获取麦克风权限（如 `AbstractEmu`）或申请 `RECORD_AUDIO`（如 `GodFather`、`VajraSpy`），而若攻击者进一步成功提权，还可借 `CAPTURE_AUDIO_OUTPUT` 捕获通话上行与下行双向语音。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：环境音频、蜂窝通话及 VoIP 通话窃录

* **行为序列与强迫交互**：
  1. 获权后，恶意应用调用移动操作系统标准音频采集接口录制设备周围环境声音、用户敏感对话及通话内容。
  2. 不同家族在采集目标与触发方式上各有侧重：`VajraSpy` 通过 `android.permission.RECORD_AUDIO` 录制环境音及 WhatsApp、WhatsApp Business、Signal、Telegram 通话；`BOULDSPY` 与 `LightSpy` 同步录制环境音频、蜂窝通话与 VoIP 通话；`Skygofree` 可在受感染设备位于指定地理位置时触发录音；`KoSpy` 借助动态加载插件录制音频；`ViceLeaker` 录制通话时一并记录来电号码，`GoldenEagle` 与 `Exodus` Two 则分别以 `.amr` 与 `3GP` 格式留存通话或环境录音文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统后台访问限制与异常采音关联检测

* **行为序列与强迫交互**：
  1. 在平台缓解层面，Android 9 及以上版本限制后台应用访问麦克风、摄像头及其他传感器；安全指导亦建议用户对申请麦克风或音频输出权限的应用保持审慎。
  2. 在检测层面，通过将权限基线、动态运行时行为与网络流元数据关联研判：重点识别非授权白名单应用启动 `AudioRecord` / `MediaRecorder` 录音、容器内紧随生成音频媒体文件（如 MP4、AAC、3GPP）并伴随异常网络外传的行为序列；在 iOS 端则结合签名权限、`Info.plist` 隐私描述键及网络流元数据进行核验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Audio Capture, Technique T1429 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1429)
