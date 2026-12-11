# [sample] Lucy_SVOJobSchedulerAutoOK_8f0befb9

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与勒索投递（自藏图标 + `JobScheduler` 拉起 `ReqPerm` + 40 换行挤出 + 自点 `ALLOW/OK/DONE` 清空最近任务）
* **活跃时间与地区**：2020 年首次发现（真机 UTG 复现于 2026 年 12 月） · 英语受众地区
* **涉事软件与样本**：
  * **伪装应用名 / 宣称服务**：`Video Player` / `Streaming Video Optimization (SVO)`（伪装开源视频播放器及视频优化服务）
  * **包名 / SHA-256**：`uuctvbgtlb.nkoqrtdctt.unootbawgh` / `8f0befb9381f9b0b1253a07487456b585a2352bdbdd0e3cc2e17b29b489a8376`（APK 体积 `321,814` 字节，含 1 个未加壳 DEX `164,548` 字节）
  * **关键组件**：启动器在首次 `onCreate` 中调用 `setComponentEnabledSetting` 禁用自身图标；通过 `JobScheduler` 异步拉起 `ReqPerm` 活动（UTG 中捕获弹窗 Activity `nzpdotxvtw`）
  * **高危权限与关键能力**：Manifest 声明 13 项权限，明文包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`AccessibilityService`、`AccessibilityNodeInfo`、`dispatchGesture`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_8f0befb9381f9b0b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动禁用桌面图标与 `JobScheduler` 延迟拉起阻断窗

* **行为序列与强迫交互**：
  1. 样本以 `Video Player` 名称被用户启动后，启动器组件在首次 `onCreate` 中立即调用 `setComponentEnabledSetting` 自禁用桌面入口图标，切断用户返回桌面直接卸载的路径。
  2. 随后转借 `JobScheduler` 异步调度拉起 `ReqPerm`（UTG 实测对应 Activity `nzpdotxvtw`），弹出不可取消的原生 `AlertDialog` 谎称必须开启 `Streaming Video Optimization (SVO)` 才能看视频，仅留 `OK` 按钮跳转系统设置。
* **真实诱骗原话 / 界面文案**：

> **【英语阻断式权限诱导弹窗（`ReqPerm` / Activity `nzpdotxvtw`）】**
> * Title: `"Attention!"`（注意！）
> * Message: `"To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select line in the menu and turn it on!"`（为了继续在您的手机上观看视频，您必须启用 Streaming Video Optimization (SVO)，请在菜单中选择该行并开启它！）
> * Button: `"OK"`

#### 阶段 2：40 换行视觉挤出警告与开源许可科普稀释描述

* **行为序列与强迫交互**：
  1. 跳转至系统 `Accessibility`（无障碍）列表后，`DOWNLOADED APPS` 栏出现 `Streaming Video Optimization (SVO)`。
  2. 无障碍服务标签 `@string/fake_label` 在名称后塞入约 40 个换行符并附加一个句点 `.`，将紧随其后的能力警示行顶出可视屏幕范围。
  3. 进入详情页可见 `Use Streaming Video Optimization (SVO)` 开关，`android:description` 则填入“开源播放器免许可费、补丁与漏洞修复更及时”的长篇良性话术以掩盖 `canRetrieveWindowContent` 等真实能力；开启开关后弹出系统 `Allow Streaming Video Optimization (SVO)` 风险确认窗。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装服务名（`@string/fake_label`）】**
> * `"Streaming Video Optimization (SVO)"` 后接约 40 个换行符加 `"."`。
>
> **【原文转述话术（`android:description` 服务描述栏）】**
> * 使用「开源播放器免许可费、补丁与漏洞修复更及时」的长篇话术掩盖 `canRetrieveWindowContent` 等高危屏幕读取能力。

#### 阶段 3：拒权返回死循环重拉诱导框

* **行为序列与强迫交互**：
  1. 若用户在系统高危授权确认框中点击 `Deny` 拒绝授权并返回，后台调度逻辑立即再次拉起同一 `Attention!` 诱导弹窗。
  2. 真机 UTG 实测在拒权返回 `+2.0s` 和 `+10.5s` 时均捕获到同一 `Attention!` 弹窗与单一 `OK` 按钮，形成无法绕过的强迫授权循环。

![阶段 1–3 实景（真机 UTG 9 帧全链路实采）：展示桌面启动、nzpdotxvtw 弹出「Attention!」SVO 弹窗、无障碍列表 40 换行撑开的 SVO 条目、服务详情页开关与系统 Allow 授权框，以及拒权返回 +2.0s/+10.5s 循环重弹](../../../../assets/samples/android/8f0befb9381f_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：

> **【拒权返回后重复弹出的同一诱导文案】**
> * `"Attention! — To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select line in the menu and turn it on!"`（注意！——为了继续在您的手机上观看视频，您必须启用 Streaming Video Optimization (SVO)，请在菜单中选择该行并开启它！）

#### 阶段 4：获权后自动点击 `ALLOW/OK/DONE` 并清空最近任务抹痕

* **行为序列与强迫交互**：
  1. 一旦受害者授权开启无障碍服务，恶意服务即利用无障碍节点识别与自动点击能力，在后续系统授权对话框中自动查找并点击 `ALLOW`、`OK`、`DONE`，完成悬浮窗等权限的自授权。
  2. 完成自授权后，样本进一步自动清空系统最近任务列表以抹除操作痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗全文。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构**：标准未加壳 APK，包含 1 个 DEX（`164,548` 字节），Manifest 声明 13 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`dispatchGesture`。
* **`JobScheduler` 异步拉起规避**：使用 `JobScheduler` 替代前台直接死循环拉起 `ReqPerm`，以规避早期 Android 系统的后台启动限制，同时结合首次 `onCreate` 禁用桌面图标与清空最近任务实现强隐蔽性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为基于本地实测样本与真机 UTG 复现记录的单包案例档案）。
* **真实下载样本**：
  * **SHA-256**：`8f0befb9381f9b0b1253a07487456b585a2352bdbdd0e3cc2e17b29b489a8376`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_8f0befb9381f9b0b.apk`
  * **原始实验归档路径**：[Lucy__8f0befb938.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__8f0befb938.apk)
