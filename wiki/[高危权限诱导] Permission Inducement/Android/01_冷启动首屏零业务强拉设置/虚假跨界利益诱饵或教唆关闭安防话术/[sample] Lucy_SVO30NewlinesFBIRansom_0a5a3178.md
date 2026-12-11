# [sample] Lucy_SVO30NewlinesFBIRansom_0a5a3178

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与假执法机构勒索投递（SVO 视频优化伪装 + 30 余重换行挤出警示 + 自动放行悬浮窗）
* **活跃时间与地区**：2020 年首次发现（真机 UTG 复现于 2026 年 12 月） · 英语受众地区（内置假 FBI 罚款勒索全屏页）
* **涉事软件与样本**：
  * **伪装应用名 / 宣称服务**：`Video Player` / `Streaming Video Optimization (SVO)`（另有 `JobService` 别名 `Wor...`；后续勒索页冒充 FBI）
  * **包名 / SHA-256**：`wcqrucdpzh.otstodvvsm.vrbnjqrsrr` / `0a5a317859cc0cb52fbf80cb8fce9916cc113193fb56231711cc83a44601ba91`（APK 体积 `318,682` 字节，含 1 个未加壳 DEX `156,444` 字节）
  * **高危权限与关键能力**：Manifest 声明 13 项权限，明文包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`AccessibilityService`、`AccessibilityNodeInfo`、`dispatchGesture`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_0a5a317859cc0cb5.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以播放视频为壳的冷启动不可取消诱导弹窗

* **行为序列与强迫交互**：
  1. 样本以 `Video Player` 为外壳进入设备桌面/应用抽屉。
  2. 冷启动后立即由 Activity `rsyqdappvn` 弹出不可取消的英语 `Attention` 对话框，不提供关闭或跳过按钮，仅留单个 `OK` 按钮。
  3. 弹窗谎称必须先在菜单中开启 `Streaming Video Optimization (SVO)` 才能继续观看视频，诱导用户点击 `OK` 跳转系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【英语阻断式诱导弹窗（Activity `rsyqdappvn`）】**
> * Title: `"Attention"`（注意）
> * Message: `"To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select it in the menu and turn it on!"`（为了继续在您的手机上观看视频，您必须启用 Streaming Video Optimization (SVO)，请在菜单中选择并开启它！）
> * Button: `"OK"`

#### 阶段 2：系统无障碍列表 30 余行空白挤出警告与长文稀释

* **行为序列与强迫交互**：
  1. 跳转系统 `Accessibility`（无障碍）列表后，`DOWNLOADED APPS` 栏仅显示名称 `Streaming Video Optimization (SVO)`，其 `@string/fake_label` 后部填充约 30 余行连续换行与空格并以一个句点 `.` 收尾，将系统“可读取屏幕全部内容”风险警示顶出可视区域。
  2. 用户点入服务详情页可见 `Use Streaming Video Optimization (SVO)` 开关；同时 `android:description` 使用大段关于开源播放器、隐私与及时安全补丁优势的良性文案稀释真实意图。
  3. 开启开关后系统弹出高危权限警告框 `Allow Streaming Video Optimization (SVO)` 提示完全控制风险。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装服务名（`@string/fake_label`）】**
> * `"Streaming Video Optimization (SVO)"` 后接约 30 余行换行符与空格，末尾以 `"."` 结尾。
>
> **【原文转述话术（`android:description` 服务描述栏）】**
> * 以大段阐述开源视频播放器隐私保障与及时补丁优势的良性说明文本，掩盖读取屏幕窗口与模拟点击能力。

#### 阶段 3：拒权返回死循环重拉诱导框

* **行为序列与强迫交互**：
  1. 若受害者在 `Allow Streaming Video Optimization (SVO)` 系统确认弹窗中选择 `Deny`（拒绝）并返回原应用，恶意程序不会恢复播放或退回正常界面。
  2. 真机 UTG 探针测得在拒权返回后的 `+2.0s` 和 `+10.5s` 均重新弹出同一英语 `Attention` 诱导框且仅留 `OK` 按钮，形成持续拒权死循环。

![阶段 1–3 实景（真机 UTG 9 帧全链路实采）：展示桌面启动、rsyqdappvn 弹出英语「Attention」SVO 诱导窗、无障碍列表 30 余行空白撑开的 SVO 条目、详情页开关与系统 Allow 弹窗，以及拒权返回 +2.0s/+10.5s 循环重弹](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：

> **【拒权返回后重复弹出的同一阻断文案】**
> * `"Attention — To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select it in the menu and turn it on!"`（注意——为了继续在您的手机上观看视频，您必须启用 Streaming Video Optimization (SVO)，请在菜单中选择并开启它！）

#### 阶段 4：无障碍自点放行悬浮窗与假 FBI 罚款勒索锁屏

* **行为序列与强迫交互**：
  1. 一旦受害者在循环施压下开启无障碍服务，恶意服务即通过无障碍自动点击能力替用户点击放行悬浮窗授权（`SYSTEM_ALERT_WINDOW`）并关闭系统警告提示。
  2. 随后利用悬浮窗权限锁定手机屏幕并弹出假冒 FBI 的罚款勒索全屏页面，完成“无障碍诱导 → 自动点放悬浮窗 → FBI 勒索锁屏”的三步变现链路。
* **真实诱骗原话 / 界面文案**：原文未披露假 FBI 勒索页具体全文话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构**：标准未加壳 APK，包含 1 个 DEX（`156,444` 字节），Manifest 声明 13 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`dispatchGesture`。
* **多别名与视觉挤出伪装**：主应用使用桌面名 `Video Player`，`JobService` 采用另一伪装标签，无障碍 `@string/fake_label` 通过 30 余行空行/空格加末尾句点 `.` 挤出系统警示，同时以良性开源播放器长文填充 `android:description`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为基于本地实测样本与真机 UTG 复现记录的单包案例档案）。
* **真实下载样本**：
  * **SHA-256**：`0a5a317859cc0cb52fbf80cb8fce9916cc113193fb56231711cc83a44601ba91`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_0a5a317859cc0cb5.apk`
  * **原始实验归档路径**：[Lucy__0a5a317859.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__0a5a317859.apk)
