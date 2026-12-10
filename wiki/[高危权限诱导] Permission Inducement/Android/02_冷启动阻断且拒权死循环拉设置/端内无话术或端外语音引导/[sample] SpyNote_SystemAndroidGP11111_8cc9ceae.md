# [sample] SpyNote_SystemAndroidGP11111_8cc9ceae（冒充 System Android 的极简无遮罩透明重跳样本）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（系统组件名伪冒 + 零自制遮罩透明直跳 + `gp="11111"` 无限重拉）
* **活跃时间与地区**：2020 年（出自 `MalRadar_2014_2021` 恶意样本池；公开报告未披露具体受害地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族**：SpyNote（SpyNote / SpyMax 系列）
  * **伪装身份 / 包名 / 服务名**：冒充 Android 系统组件，桌面应用名与无障碍列表服务名均为 `System Android`（`C1` 未声明 `android:label`，回落至 `@string/app_name` / `@string/s`；无 `android:description`），包名混淆为 `cmf0.c3b5bm90zq.patch`
  * **高危权限与组件**：`AndroidManifest.xml` 声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 等
  * **SHA-256**：`8cc9ceaefc3a9aac5b1e1a7e482e92ba67d3dfc37fea6709e2c176a87a9adc61`
  * **本地样本归档**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_8cc9ceaefc3a9aac.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统组件名伪冒与零 UI 透明启动

* **行为序列与强迫交互**：
  1. 样本刻意去除所有复杂 UI 伪装（无空白换行推挤、无同形字符、无多 `activity-alias`、无伪造引导遮罩），仅以高度具有欺骗性的系统通用名称 `System Android` 作为桌面名与服务名。
  2. 用户启动应用后，透明无界面 Launcher Activity 读取本地控制开关字符串 `gp="11111"`，不渲染任何交互页面或说明文字，直接进入系统权限链路。
* **真实诱骗原话 / 界面文案**：

> **【桌面与系统组件伪装名称】**
> * `System Android`（直接冒充系统核心组件名，无任何功能说明文案）

#### 阶段 2：集中权限审阅与直接拉起无障碍设置

* **行为序列与强迫交互**：
  1. 启动先触发系统权限审阅页（`ReviewPermissionsAct`），以 `System Android` 名义批量索取相机、文件与媒体、通话记录、联系人、麦克风、短信、电话与位置权限，诱导点击 `Continue`。
  2. 随后透明入口直接调用 `startActivity` 跳转至系统无障碍设置页，未提供任何跳过或取消入口。
* **真实诱骗原话 / 界面文案**：

> **【样本伪装名触发的系统权限审阅页与兼容警告弹窗文案】**
> * `"Choose what to allow System Android to access"`（请选择允许 System Android 访问的权限）
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新，或联系开发者。）

![阶段 2 实景（本机实拍）：真机运行复现中样本以 System Android 名义触发系统权限审阅页，集中请求 8 类敏感权限](../../../../assets/samples/android/8cc9ceaefc3a_raw_frame.png)

#### 阶段 3：无描述条目诱导与 `onResume` 无限重跳

* **行为序列与强迫交互**：
  1. 系统 `Accessibility` 页面中 `System Android` 显示为 `Off`，因未配置 `android:label` 与 `android:description`，设置页内仅显示冒充的系统名而无任何权限风险说明。
  2. 当用户拒绝开启并返回时，样本在 `onResume` 中持续执行无限重跳，2.0 秒后自动再次拉起系统无障碍设置页（真机复现结论：`RELAUNCHED_A11Y_SETTINGS`），直至用户被迫开启。
* **真实诱骗原话 / 界面文案**：原文未披露额外的样本自制弹窗话术，纯靠系统级伪装名称与死循环重跳迫使授权。

![阶段 3 实景（本机实拍）：5 帧真机运行序列图，记录 System Android 权限审阅页、跳转无障碍设置页与旧版提示，以及拒权返回 2 秒后重新拉起无障碍设置页的完整轨迹](../../../../assets/samples/android/8cc9ceaefc3a_utg_storyboard.png)

#### 阶段 4：无障碍获权后的远控与信息窃取

* **行为序列与强迫交互**：
  1. 在无障碍服务成功开启后，样本依据配置逻辑展开后续监控与远控调用，利用 `AccessibilityNodeInfo` 读取界面内容并结合短信、联系人、通话记录等权限完成数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础特征**：标准未加壳 APK（本地体积 `772,055` 字节），内含 1 个未加壳 DEX（`586,436` 字节），无商用加壳特征。
* **极简代码混淆与对抗设计**：
  * **全混淆组件命名**：包名与内部组件类名混淆为 `cmf0.c3b5bm90zq.patch.C1` 至 `C15`。
  * **极简控制与零 UI 直跳**：通过硬编码本地字符串开关 `gp="11111"` 驱动冷启动及 `onResume` 循环跳转无障碍设置页，不渲染任何布局文件与遮罩文本，从而规避依赖界面文本或浮层识别的静态检查。
  * **服务标签省略**：无障碍服务 `C1` 未声明 `android:label` 与 `android:description`，借系统默认回落机制直接复用伪造的 `System Android` 应用名。
* **明文命中核心 API 与权限**：`AndroidManifest.xml` 与 DEX 明文包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`AccessibilityService`、`AccessibilityNodeInfo`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报告（本篇基于本地实样逆向与真机运行取证整理，源自 `MalRadar_2014_2021` 样本池，归属母事件 `[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **真实下载样本**：
  * 样本 SHA-256：`8cc9ceaefc3a9aac5b1e1a7e482e92ba67d3dfc37fea6709e2c176a87a9adc61`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_8cc9ceaefc3a9aac.apk`
