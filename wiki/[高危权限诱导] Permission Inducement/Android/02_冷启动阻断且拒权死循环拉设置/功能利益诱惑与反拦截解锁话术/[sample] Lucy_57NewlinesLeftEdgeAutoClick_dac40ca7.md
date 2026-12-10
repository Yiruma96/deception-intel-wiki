# [sample] Lucy_57NewlinesLeftEdgeAutoClick_dac40ca7

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与 DaaS 勒索投递（57 重换行视觉挤出警示 + 左缘遮罩 + 自动点击授权）
* **活跃时间与地区**：2020 年首次发现（源于 MalRadar 2014–2021 在野样本池；真机 UTG 复现于 2026 年 12 月） · 俄语及英语视频用户群体
* **涉事软件与样本**：
  * **伪装应用名 / 宣称服务**：`Video Player` / `Android Video Optimization`（伪装成系统级视频流优化 / 开源视频播放器组件）
  * **包名 / SHA-256**：`dtlrquunob.ntrbhppvnr.dbawnbxoxz` / `dac40ca71dab0a40ed4d7de64b463f7b91ecd473a279451788369087edfff8d0`（APK 体积 `321,982` 字节，含 1 个未加壳 DEX `164,468` 字节）
  * **高危权限与关键能力**：Manifest 声明 13 项权限，明文包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`AccessibilityService`、`AccessibilityNodeInfo`、`dispatchGesture`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_dac40ca71dab0a40.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：启动伪装与冷启动阻断式诱骗弹窗

* **行为序列与强迫交互**：
  1. 样本以 `Video Player` 名称驻留桌面，诱导想要观看视频的受害者点击启动。
  2. 冷启动后立即在 Activity `uhqpnqvpnt` 上弹出不可取消的原生 `AlertDialog`（`setCancelable(false)`），剥夺关闭与跳过入口，仅保留单个 `OK` 按钮。
  3. 弹窗以“必须启用视频流优化才能继续观看视频”为借口，迫使受害者点击 `OK` 跳转至系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：

> **【俄语阻断式权限诱导弹窗（Activity `uhqpnqvpnt`）】**
> * Title: `"Внимание"`（注意）
> * Message: `"Для того что бы продолжить просмотр видео файла, нужно включить Android Video Optimization (потоковую оптимизацию видео), пожалуйста включите ее."`（为了继续观看视频文件，需要启用 Android Video Optimization（视频流优化），请启用它。）
> * Button: `"OK"`

#### 阶段 2：系统无障碍页视觉挤出与长文稀释诱导

* **行为序列与强迫交互**：
  1. 点击 `OK` 后直接跳转至系统 `Accessibility`（无障碍）列表页；在 `DOWNLOADED APPS` 栏下展示伪装服务项 `Android Video Optimization`。
  2. 该服务标签在 `Android Video Optimization` 后暴力填充约 57 个连续换行符并锚定一个句点 `.`，将列表可视区下方的常规提示与警示信息大幅顶出屏幕外（相较早期 35 换行版本进一步扩容以适配更高分辨率大屏设备）。
  3. 进入服务详情页后，界面仅显示 `Use Android Video Optimization` 开关；服务描述 `android:description` 填入大段“开源视频播放器优越性”论述（涵盖采购门槛、私有源码、许可费用与安全补丁），只字不提读屏与手势派发能力，诱导用户打开开关并在随后弹出的系统高危权限确认框 `Allow Android Video Optimization` 中点击允许。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装服务名（含 57 重换行挤出）】**
> * `"Android Video Optimization \n\n\n\n\n\n\n\n\n \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n."`
>
> **【原文转述话术（`android:description` 服务描述栏）】**
> * 服务说明栏填充大段开源视频播放器相比专有软件优势的良性文案（提及降低采购门槛、免除许可费用、及时安全补丁等），完全隐瞒读取窗口内容与模拟手势能力。

#### 阶段 3：拒权死循环重拉与强迫授权

* **行为序列与强迫交互**：
  1. 若受害者在系统高危控制确认弹窗点击 `Deny`（拒绝）并返回，样本在返回后持续监控授权状态。
  2. 真机 UTG 实测显示，在拒权返回后的 `+2.0s` 与 `+10.5s` 节点，应用均立即重新拉起同一俄语 `Внимание` 单按钮 `AlertDialog`，形成不可跳过的拒权死循环，持续施压直至用户开启无障碍服务。

![阶段 1–3 实景（真机 UTG 9 帧全链路实采）：依次展示桌面启动、uhqpnqvpnt 弹出俄语「Внимание」阻断框、系统无障碍列表中 57 重换行撑开的 Android Video Optimization 条目、服务详情开关与系统 Allow 授权框，以及拒权返回 +2.0s/+10.5s 重弹同一俄语诱导框](../../../../assets/samples/android/dac40ca71dab_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：

> **【拒权返回后重复拉起的同一阻断弹窗】**
> * `"Внимание — Для того что бы продолжить просмотр видео файла, нужно включить Android Video Optimization (потоковую оптимизацию видео), пожалуйста включите ее."`（注意——为了继续观看视频文件，需要启用 Android Video Optimization（视频流优化），请启用它。）

#### 阶段 4：获权后左缘悬浮遮罩与自动点击系统授权弹窗

* **行为序列与强迫交互**：
  1. 一旦受害者开启无障碍服务，恶意应用立即获得 `canRetrieveWindowContent` 与 `dispatchGesture` 能力。
  2. 样本在获权瞬间拉起左缘悬浮遮罩，同时利用无障碍节点查询与手势派发自动点击后续系统授权弹窗，在受害者察觉前完成权限扩张并为后续 DaaS 勒索载荷落地铺路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构**：样本为标准未加壳 APK，包含 1 个 DEX（`164,468` 字节），Manifest 声明 13 项权限，关键类名与调用均明文可读。
* **换行防裁剪锚点**：在服务名称 `Android Video Optimization` 后插入约 57 个连续 `\n` 并以 `.` 结尾，专门防止系统 UI 渲染或字符串修剪函数（`trim`）移除末尾空白，确保将风险提示文字推挤出可视屏幕；从早期 35 换行升级至 57 换行体现对高分辨率大屏机型的适配。
* **描述文本语义稀释**：`android:description` 以长篇开源播放器优劣科普充斥描述栏，对 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 及 `dispatchGesture` 等实际行为只字未提。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为基于本地实测样本与真机 UTG 复现记录的单包案例档案）。
* **真实下载样本**：
  * **SHA-256**：`dac40ca71dab0a40ed4d7de64b463f7b91ecd473a279451788369087edfff8d0`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_dac40ca71dab0a40.apk`
  * **原始实验归档路径**：[Lucy__dac40ca71d.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__dac40ca71d.apk)
