# [sample] SpyNote_OfficeSuiteHeadless_468ad8a7（冒充 OfficeSuite 办公套件的零描述无界面循环重跳样本）

* **攻击类型**：高危权限诱导 · Android 无障碍服务劫持与二阶段载荷投放（品牌图标伪冒 + 无布局透明重跳 + 动态权限拉满）
* **活跃时间与地区**：2020 年（出自 `MalRadar_2014_2021` 恶意样本池；公开报告未披露具体受害地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族**：SpyNote（SpyNote / SpyMax 系列）
  * **伪装品牌 / 包名 / 桌面显示名**：冒充办公套件 `OfficeSuite`（使用 OfficeSuite Pro 图标），真实包名为 `com.android.tester`，桌面显示名与系统无障碍服务名均为 `OfficeSuite`（无障碍服务未声明 `android:label` 而回落至 `@string/s`，且无 `android:description` 与 `accessibilityservice` meta-data）
  * **高危权限与组件**：`AndroidManifest.xml` 声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 等
  * **SHA-256**：`468ad8a78ff8a97d47e3bb9a9cbf5adc10ceb3d1715684b2533ac82e550cb5bf`
  * **本地样本归档**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_468ad8a78ff8a97d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：办公套件品牌伪装与无痕透明入口

* **行为序列与强迫交互**：
  1. 样本以办公文档软件 `OfficeSuite` 的名称与图标伪装诱导用户安装，但底层包名为测试风格命名 `com.android.tester`。
  2. 用户点击桌面图标后，入口 Activity 配置 `Theme.Translucent.NoTitleBar` 与 `excludeFromRecents`，实现“点开无界面”且不在最近任务列表中留痕，直接静默切入权限索取流程。
* **真实诱骗原话 / 界面文案**：

> **【桌面与服务伪装名称】**
> * `OfficeSuite`（借用办公软件品牌名与图标混淆视听，无自制引导页文字）

#### 阶段 2：运行时批量索权与静默直跳无障碍设置

* **行为序列与强迫交互**：
  1. 启动后首先拉起系统旧版兼容权限审阅页（`ReviewPermissionsAct`），以 `OfficeSuite` 名义集中索取相机、文件与媒体、通话记录、联系人、麦克风、短信、电话及位置权限，诱导点击 `Continue`。
  2. 随后透明入口 Activity 在冷启动及每次 `onResume` 生命周期中直接跳转至系统无障碍设置页，全程不向用户提供任何功能说明或取消按钮。
* **真实诱骗原话 / 界面文案**：

> **【样本伪装名触发的系统权限审阅页与兼容警告弹窗文案】**
> * `"Choose what to allow OfficeSuite to access"`（请选择允许 OfficeSuite 访问的权限）
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新，或联系开发者。）

![阶段 2 实景（本机实拍）：真机运行复现中样本伪装 OfficeSuite Pro 图标并触发系统权限审阅页，集中请求相机、媒体、通话记录、联系人、麦克风、短信、电话与位置权限](../../../../assets/samples/android/468ad8a78ff8_raw_frame.png)

#### 阶段 3：无 meta-data 隐匿展示与 `onResume` 死循环重拉

* **行为序列与强迫交互**：
  1. 系统无障碍列表页中 `OfficeSuite` 处于 `Off` 状态，因刻意省略 `android:description` 与 XML `accessibilityservice` meta-data，列表内仅显示品牌名而不展示任何监控能力声明。
  2. 当用户拒绝授权并按返回键退出设置页时，样本在 `onResume` 回调中触发死循环重拉，2.0 秒后再次强制跳回无障碍设置页（真机复现结论：`RELAUNCHED_A11Y_SETTINGS`）。
* **真实诱骗原话 / 界面文案**：原文未披露额外的样本自制弹窗话术，仅借由伪装品牌名与系统设置页循环重拉向用户施压。

![阶段 3 实景（本机实拍）：5 帧真机运行序列图，记录 OfficeSuite 权限审阅页、无障碍设置页条目与兼容提示，以及拒权返回 2 秒后自动重拉无障碍设置页的闭环过程](../../../../assets/samples/android/468ad8a78ff8_utg_storyboard.png)

#### 阶段 4：动态拉满监听能力、自藏图标与二阶段载荷投放

* **行为序列与强迫交互**：
  1. 一旦获得无障碍权限，样本通过代码调用 `setServiceInfo()` 在运行期动态开启完整无障碍事件监听能力，绕过静态 XML meta-data 缺失的限制。
  2. 获权后调用 `setComponentEnabledSetting(C7, DISABLED)` 自禁用桌面图标实现桌面隐身，并继续执行 SpyNote 远控控制及二阶段载荷投放。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础特征**：标准未加壳 APK（本地体积 `790,696` 字节），内含 1 个未加壳 DEX（`586,252` 字节），无商用加壳特征。
* **静态隐匿与运行时对抗特征**：
  * **元配置省略绕过**：无障碍服务组件未配置 `android:label`（回落至应用名 `@string/s`）、未声明 `android:description`，且刻意省略 `accessibilityservice` XML meta-data，转而在运行期调用 `setServiceInfo()` 动态配置监听能力。
  * **无界面与隐身驻留**：入口 Activity 使用 `Theme.Translucent.NoTitleBar` 与 `excludeFromRecents`，授权成功后通过 `setComponentEnabledSetting` 禁用组件以隐藏桌面图标。
* **明文命中核心 API 与权限**：`AndroidManifest.xml` 与 DEX 明文命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`AccessibilityService`、`AccessibilityNodeInfo`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报告（本篇基于本地实样逆向与真机运行取证整理，源自 `MalRadar_2014_2021` 样本池，归属母事件 `[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **真实下载样本**：
  * 样本 SHA-256：`468ad8a78ff8a97d47e3bb9a9cbf5adc10ceb3d1715684b2533ac82e550cb5bf`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_468ad8a78ff8a97d.apk`
