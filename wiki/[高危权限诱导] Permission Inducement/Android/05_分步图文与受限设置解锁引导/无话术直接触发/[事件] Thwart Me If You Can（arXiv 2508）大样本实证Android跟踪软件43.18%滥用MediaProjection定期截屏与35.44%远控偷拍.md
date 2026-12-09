# [事件] Thwart Me If You Can（arXiv 2508）大样本实证Android跟踪软件43.18%滥用MediaProjection定期截屏与35.44%远控偷拍

* **攻击类型**：高危权限诱导 · 商业跟踪软件（Stalkerware）与隐蔽屏幕/音视频监控
* **活跃时间与地区**：论文发布于 2025 年 8 月（语料收集截至 2022 年 12 月，其中 78.99% 即 6,646 枚样本于 2020 年后首现 VirusTotal，50.08% 即 4,214 枚首现于 2022 年后） · 全球范围（引述 2023 年统计波及 175 个国家逾 31,000 名受害者；实证涵盖 8,428 枚 APK 中成功反编译的 8,421 枚样本、3,143 个独立包名与 103 种界面语言）
* **涉事软件与样本**：反跟踪软件联盟（Coalition Against Stalkerware）追踪的 8,421 枚 Android 跟踪软件样本（含文内提及的 `AllTrackerFamily`、`NS Cloud`、`mobistealth` 及部分双用途追踪应用），其中 765 枚（9.08%）为无权限申请的安装引导类应用；核心涉及 `MediaProjection` 录屏、相机、录音（`RECORD_AUDIO`）、无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、设备管理器与后台定位权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：侧载分发与无权限引导器拆盾

* **行为序列与强迫交互**：
  1. 自 Google Play 于 2020 年 10 月明令禁止跟踪软件上架后，施害方（常为具备目标设备物理接触条件的亲密关系施暴者）主要通过官网直下、第三方渠道侧载或预装赠机完成部署，部分场景下亦滥用商店内双用途追踪应用。
  2. 语料中 765 枚（9.08%）样本本身不请求任何敏感权限以规避 Google Play Protect 告警，专门充当分步安装教程并附带教学视频，引导操作者关闭 Play Protect 并卸载或加白设备上原有的杀毒软件。
* **真实诱骗原话 / 界面文案**：

> **【安装引导应用反查杀提示（英文原话）】**
> * `"We have detected an antivirus application installed on the phone. We recommend that you uninstall this application, or you can add this app to the whitelist."`（我们检测到手机上安装了杀毒应用。建议您卸载该应用，或将本应用加入白名单。）

#### 阶段 2：规避系统版本限制与高危权限配置

* **行为序列与强迫交互**：
  1. 开发者普遍将 `targetSDKVersion` 保留在旧版（以 API 28 / Android 9 为主）以利用系统向后兼容机制规避新版本约束，并在安装流程中逐步引导授予持续定位（`"Allow all the time"`）、无障碍服务、录屏、相机及麦克风权限。
  2. 3,716 枚（44.12%）样本提示需在 Root 环境下运行以直接读取加密社交数据库；2,674 枚（31.75%）样本引导激活设备管理器（Device Administrator）以防卸载并豁免 Doze 休眠限制；853 枚样本提供针对不同手机厂商的电池优化关闭与白名单配置步骤。
* **真实诱骗原话 / 界面文案**：

> **【安装阶段绕过电池优化与系统加固的指引文案（英文原话）】**
> * `"In order to monitor your location during low battery the app needs to be allowed to run in the background. On the next screen select 'All Apps' then select App's name and change to Don't optimize."`（为在低电量时持续监控位置，需允许本应用在后台运行。请在下一界面选择「所有应用」，找到本应用并改为「不优化」。）
> * `"On Huawei phones please add the App to the Protected apps list. Go to Settings -> Advanced settings -> Battery manager -> Protected apps"`（在华为手机上请将本应用添加至受保护应用列表：前往 设置 -> 高级设置 -> 电池管理 -> 受保护应用。）
> * `"Starting with Android 10, system security has been improved, which has impacted the 'Screen streaming' feature. Screen streaming permission can no longer be granted permanently – it should be granted in settings after each restart of the target device."`（自 Android 10 起系统安全性提升影响了「屏幕流」功能，屏幕共享权限无法永久授予，每次重启目标设备后需在设置中重新授权。）

#### 阶段 3：状态栏隐身与按需远控通道建立

* **行为序列与强迫交互**：
  1. 针对 Android 截屏及后台保活在通知栏显示常驻图标的机制，应用在设置界面直接提供关闭自身通知的具体路径，借此向机主隐藏运行痕迹。
  2. 为降低持续采集触发耗电告警的风险，样本通过短信指令（3,268 枚，占 38.80%）或定期 HTTP 轮询按需接收远端采集命令。
* **真实诱骗原话 / 界面文案**：

> **【隐藏截屏状态图标与短信指令配置文案（英文原话）】**
> * `"Due to the features of the Android system, to create screenshots, it is necessary to display the application icon in the upper curtain. If this icon bothers you, you can hide it as follows: Settings -> Applications and notifications (Apps) -> NS Cloud -> Notifications -> Turn off notifications."`（由于 Android 系统特性，执行截屏时需在顶部状态栏显示应用图标；如该图标造成干扰，可前往 设置 -> 应用和通知 -> NS Cloud -> 通知 中将其关闭。）
> * `"This app functions as a receiver for SMS commands. So you can control this phone by sending simple control messages. (e.g. start audio recording)."`（本应用作为短信指令接收器运行，可通过发送简单控制短信操控该手机，例如启动录音。）

#### 阶段 4：周期性截屏、远控偷拍与多维隐私外传

* **行为序列与强迫交互**：
  1. 3,636 枚（43.18%）样本定期滥用 `MediaProjection` API 静默截取屏幕画面，借此绕过加密通讯应用的端到端加密保护。
  2. 2,985 枚（35.44%）样本可在收到远端指令或特定事件触发时静默调用摄像头拍照（其中 2,172 枚即 25.79% 面向 Android 9 及以上版本）；2,160 枚（25.65%）样本调用 `MediaRecorder` 的语音识别音频源持续录制周边环境音频。
  3. 同时实施高频多维采集并外传：位置追踪占 90.66%（7,635 枚）、短信监控 70.44%（5,932 枚）、通话记录 53.77%（4,528 枚）、日历事件 41.83%（3,523 枚）、通话录音 28.88%（2,432 枚）及无障碍键盘/社交界面监控 7.12%（600 枚）；部分样本在上传后自动删除本地暂存文件以消除取证痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗话术。

![阶段 4 实景（报告原图）：论文实证统计的 Android 各目标 API 级别（API 28–33）跟踪软件核心监控能力占比趋势图](../../../../assets/report_screenshots/p1_perm/arxiv-org-c3689a61c3_dd09d61c.png)

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽媒体捕获机制**：静态分析显示，样本调用 `MediaRecorder` 时除常规麦克风源外，常配置 `AudioSource.VOICE_RECOGNITION` 等音频源以优化采集非通话状态下的环境对话，并结合 `MediaProjection` 周期截屏与远控相机触发实现全天候监控。
* **对抗分析与痕迹清理**：语料样本普遍采用混淆命名、冗余变量、死代码及隐式控制流（导致 FlowDroid 等静态污点分析工具出现漏报）；远控与回传多基于设备标识进行按需拉取或短信触发，并在后台采集完成后按命名规则自动清理本地缓存文件。
* **平台加固绕过逻辑**：通过固定较低 `targetSDKVersion` 保留旧版兼容行为、在 Root 设备下直接查询社交应用本地数据库或滥用无障碍服务读取屏幕节点，系统性削弱 Android 9–13 的分区存储、权限自动重置与省电拦截效果。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Thwart Me If You Can: An Empirical Analysis of Android Platform Armoring Against Stalkerware - arXiv:2508.02454](https://arxiv.org/html/2508.02454)
