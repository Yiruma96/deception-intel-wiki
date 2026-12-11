# [sample] Lucy_SVO5sDelayLeetspeak_a4224502

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与勒索软件投递（数字混写混淆 + 5 秒延迟 `JobService` 异步拉起 + 40 换行挤出警示）
* **活跃时间与地区**：2020 年首次发现（真机 UTG 复现于 2026 年 12 月） · 英语受众地区（同包内置假 FBI 与美国司法部勒索页面）
* **涉事软件与样本**：
  * **伪装应用名 / 宣称服务**：`Video Player` / `Streaming Video Optimization (SVO)`（`Android Optimization`；同包勒索页面另冒充 FBI 与美国司法部）
  * **包名 / 关键混写组件**：`co1m.andr53oid.gohpat` / `Admin53Activity`、`Mon53itor`、`TestJob53Service`（在包名与类名中嵌入 `1` / `53` 数字混写混淆）
  * **SHA-256**：`a4224502518b48bc02fe569055dd9cdb5c06b8355625482affcfab15911b9111`（APK 体积 `321,139` 字节，含 1 个未加壳 DEX `163,804` 字节）
  * **高危权限与关键能力**：Manifest 声明 13 项权限，明文包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`AccessibilityService`、`AccessibilityNodeInfo`、`dispatchGesture`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_a4224502518b48bc.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动自藏图标与 5 秒延迟拉起诱导弹窗

* **行为序列与强迫交互**：
  1. 用户启动伪装名为 `Video Player` 的应用后，样本冷启动即自禁用桌面启动图标以隐藏入口。
  2. 随后通过 `TestJob53Service`（`JobService`）与 `Mon53itor` 监控服务链刻意延迟约 5 秒，再在后台异步拉起 `Admin53Activity`。
  3. `Admin53Activity` 弹出不可取消的英语 `Attention!` 对话框，谎称必须开启 `Streaming Video Optimization (SVO)` 才能继续观看视频，仅保留 `OK` 按钮引导跳转系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【英语延迟阻断弹窗（`Admin53Activity`）】**
> * Title: `"Attention!"`（注意！）
> * Message: `"To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select line in the menu and turn it on!"`（为了继续在您的手机上观看视频，您必须启用 Streaming Video Optimization (SVO)，请在菜单中选择该行并开启它！）
> * Button: `"OK"`

#### 阶段 2：40 换行视觉挤出警示与长文稀释描述

* **行为序列与强迫交互**：
  1. 跳转系统 `Accessibility` 列表页后，`DOWNLOADED APPS` 栏仅呈现 `Streaming Video Optimization (SVO)`。
  2. `@string/fake_label` 在名称后插入约 40 行空白换行并以一个句点 `.` 结尾，把真实风险警示挤出系统列表可见区域。
  3. 服务详情页显示 `Use Streaming Video Optimization (SVO)` 开关，`android:description` 则填充“开源播放器与专有播放器授权对比”的良性长文，只字不提无障碍控制风险；用户开启开关后系统弹出 `Allow Streaming Video Optimization (SVO)` 确认框。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装服务名（`@string/fake_label`）】**
> * `"Streaming Video Optimization (SVO)"` 后接约 40 行空白换行再以 `"."` 结尾。
>
> **【原文转述话术（`android:description` 服务描述栏）】**
> * 填充与无障碍功能无关的“开源播放器 vs 专有播放器授权”长文，以开源合规叙事掩盖读屏与手势控制权限。

#### 阶段 3：拒权返回死循环重拉诱导框

* **行为序列与强迫交互**：
  1. 当受害者在系统完全控制风险提示窗点击 `Deny` 并返回应用时，监控服务链立即捕获未授权状态。
  2. 真机 UTG 复现记录显示，在拒权返回后 `+2.0s` 与 `+10.5s`，`Admin53Activity` 均再次弹出同一 `Attention!` 弹窗并仅保留 `OK` 按钮，迫使受害者屈服授权。

![阶段 1–3 实景（真机 UTG 9 帧全链路实采）：展示桌面启动、Admin53Activity 弹出「Attention!」SVO 弹窗、无障碍列表 40 换行撑开的 SVO 条目、详情页开关与系统 Allow 授权框，以及拒权返回 +2.0s/+10.5s 循环重弹](../../../../assets/samples/android/a4224502518b_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：

> **【拒权返回后循环弹出的同一诱导文案】**
> * `"Attention! — To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select line in the menu and turn it on!"`（注意！——为了继续在您的手机上观看视频，您必须启用 Streaming Video Optimization (SVO)，请在菜单中选择该行并开启它！）

#### 阶段 4：获权后勒索页面投递（假 FBI 与美国司法部）

* **行为序列与强迫交互**：
  1. 样本同包内置假冒 FBI 与美国司法部（DOJ）的勒索页面资源。
  2. 一旦获得无障碍服务及关联弹窗控制能力，样本即可推进后续锁屏勒索流程。
* **真实诱骗原话 / 界面文案**：原文未披露同包内置假 FBI / 美国司法部勒索页面具体正文。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳与数字混写混淆**：样本为未加壳标准 APK（1 个 DEX `163,804` 字节，Manifest 声明 13 项权限），但在包名与核心组件类名中插入 `53` / `1` 数字混写（`co1m.andr53oid.gohpat`、`Admin53Activity`、`Mon53itor`、`TestJob53Service`）以规避简单关键字匹配。
* **延迟唤醒与隐藏入口**：冷启动禁用桌面图标并借助 `JobService` 延迟约 5 秒唤醒，未伪造 `isAccessibilityTool`；核心高敏 API 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`dispatchGesture`。
* **40 行空白换行挤出**：与同家族 30 换行、57 换行样本共同构成 30–57 行区间的稳定视觉挤出变体。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为基于本地实测样本与真机 UTG 复现记录的单包案例档案）。
* **真实下载样本**：
  * **SHA-256**：`a4224502518b48bc02fe569055dd9cdb5c06b8355625482affcfab15911b9111`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_a4224502518b48bc.apk`
  * **原始实验归档路径**：[Lucy__a422450251.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__a422450251.apk)
