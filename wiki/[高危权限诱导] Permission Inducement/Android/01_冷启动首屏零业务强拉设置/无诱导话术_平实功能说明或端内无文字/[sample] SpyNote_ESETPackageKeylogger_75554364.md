# [sample] SpyNote_ESETPackageKeylogger_75554364（冒充 ESET 包名与无害工具 Any Number 的无障碍远控样本）

* **攻击类型**：高危权限诱导 · Android 无障碍服务与设备管理器劫持（伪冒杀毒软件官方包名 + 透明入口直跳诱导 + 键盘记录）
* **活跃时间与地区**：2020 年（出自 `MalRadar_2014_2021` 恶意样本池；公开报告未披露具体受害地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族**：SpyNote（SpyNote / SpyMax 系列）
  * **伪装包名 / 桌面显示名**：包名盗用 ESET 移动安全官方包名 `com.eset.ems2.gp`，桌面显示名及系统无障碍服务名伪装为无害工具 `Any Number`（`@string/service_name` 与 `app_name` 同值，未设置 `android:description`）
  * **高危权限与组件**：`AndroidManifest.xml` 声明 33 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 等
  * **SHA-256**：`755543643680a6aae8e23d223b7ab369c3956b1e07086fef49f9d80a5141575f`
  * **本地样本归档**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_755543643680a6aa.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：包名伪冒与透明入口潜伏

* **行为序列与强迫交互**：
  1. 样本以 ESET 移动杀毒官方包名 `com.eset.ems2.gp` 进行包名级伪冒以规避基于包名的简单白名单核验，同时将桌面图标与服务名设为无害工具 `Any Number`。
  2. 用户安装并点击启动后，入口 Activity 采用 `Theme.Translucent.NoTitleBar` 透明无标题主题且未调用 `setContentView` 加载布局，不向用户展示任何合法功能界面或自制引导说明。
* **真实诱骗原话 / 界面文案**：

> **【桌面与服务伪装名称】**
> * `Any Number`（以通用无害工具名掩盖实际木马身份，无功能描述文案）

#### 阶段 2：运行时权限集中索取与设备管理器/无障碍强跳

* **行为序列与强迫交互**：
  1. 启动后因适配旧版 Android SDK，首先触发系统权限审阅页（`ReviewPermissionsAct`），一次性集中列出并勾选相机（Camera）、文件与媒体（Files and media）、通话记录（Call logs）、短信（SMS）、通讯录（Contacts）、麦克风（Microphone）、电话（Phone）与位置（Location）权限，诱导用户点击 `Continue` 放行。
  2. 透明入口 Activity 先触发设备管理器（Device Admin）激活流程，随后无条件直接拉起系统 `ACCESSIBILITY_SETTINGS`（无障碍设置页），期间不提供跳过或取消入口。
* **真实诱骗原话 / 界面文案**：

> **【样本伪装名触发的系统权限审阅页与兼容警告弹窗文案】**
> * `"Choose what to allow Any Number to access"`（请选择允许 Any Number 访问的权限）
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新，或联系开发者。）

![阶段 2 实景（本机实拍）：真机运行复现中样本以 Any Number 名义触发系统权限审阅页，集中索取相机、媒体、通话记录、短信、联系人、麦克风、电话与位置权限](../../../../assets/samples/android/755543643680_raw_frame.png)

#### 阶段 3：无障碍列表中零说明诱导授权与拒权循环重拉

* **行为序列与强迫交互**：
  1. 跳转至系统 `Accessibility` 设置页后，在 `DOWNLOADED APPS` 列表中以与桌面名相同的 `Any Number` 条目呈现，且因缺失 `android:description` 而无任何用途说明。
  2. 若用户拒绝开启并尝试返回退出，样本在 2.0 秒内自动再次拉起系统无障碍设置页（真机复现结论：`RELAUNCHED_A11Y_SETTINGS`），通过持续重跳迫使用户完成授权；完成跳转后通过 `setComponentEnabledSetting` 隐藏入口组件。
* **真实诱骗原话 / 界面文案**：原文未披露额外的样本自制弹窗话术，主要依靠零界面直跳与拒权后重拉系统设置页实施强迫交互。

![阶段 3 实景（本机实拍）：5 帧真机运行序列图，记录权限审阅页放行、跳转无障碍设置页出现 Any Number 条目及旧版兼容提示、拒权返回 2 秒后重新拉起无障碍设置页的完整流转](../../../../assets/samples/android/755543643680_utg_storyboard.png)

#### 阶段 4：全量击键监听、隐私窃取与防卸载驻留

* **行为序列与强迫交互**：
  1. 一旦用户开启 `Any Number` 的无障碍服务并激活设备管理器，样本立即通过 `AccessibilityService` 与 `AccessibilityNodeInfo` 捕获前台界面文本及全量击键输入。
  2. 结合声明的短信、通话记录与通讯录权限持续读取敏感数据并回传远控端，同时借助设备管理器权限阻碍用户常规卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础特征**：标准未加壳 APK（本地体积 `827,115` 字节），内含 1 个未加壳 DEX（`651,600` 字节），静态字节分析未发现商用加壳特征。
* **身份错配与组件隐匿手法**：
  * 包名盗用 `com.eset.ems2.gp`（ESET 移动安全包名），而应用名与无障碍服务名 `@string/service_name` 均为 `Any Number`，形成包名品牌与可见身份的显式割裂。
  * 无障碍服务声明缺失 `android:description` 属性，导致系统无障碍设置页仅展示服务名称而不披露任何权限用途。
  * 启动 Activity 采用 `Theme.Translucent.NoTitleBar` 透明主题且不加载视图布局（无 `setContentView`），并在跳转后调用 `setComponentEnabledSetting` 调整组件启用状态以隐匿自身。
* **明文命中核心 API 与权限**：`AndroidManifest.xml` 及 DEX 明文包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`AccessibilityService`、`AccessibilityNodeInfo`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报告（本篇基于本地实样逆向与真机运行取证整理，源自 `MalRadar_2014_2021` 样本池，归属母事件 `[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **真实下载样本**：
  * 样本 SHA-256：`755543643680a6aae8e23d223b7ab369c3956b1e07086fef49f9d80a5141575f`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_755543643680a6aa.apk`
