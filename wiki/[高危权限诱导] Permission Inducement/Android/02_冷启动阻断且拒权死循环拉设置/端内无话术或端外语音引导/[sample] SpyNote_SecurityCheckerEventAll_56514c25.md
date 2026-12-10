# [sample] SpyNote_SecurityCheckerEventAll_56514c25（假安全工具 Security Checker 零说明重跳与全量窃屏样本）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（假冒安全检查工具 + 泛系统词服务名 + 运行时全量事件监听）
* **活跃时间与地区**：2020 年（出自 `MalRadar_2014_2021` 恶意样本池；公开报告未披露具体受害地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族**：SpyNote（SpyNote / SpyMax 系列）
  * **伪装身份 / 包名 / 服务名**：伪装为通用安全检查工具 `Security Checker`（紫色盾牌图标），混淆包名为 `cmf0.c3b5bm90zq.patch`，系统无障碍列表服务名浓缩为单一泛系统词 `Security`（未声明 `android:description`）
  * **高危权限与组件**：`AndroidManifest.xml` 声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 等
  * **SHA-256**：`56514c259079e72b2e86d81bec3a73be404f480f8cc679c5cf4624c1dfab01e8`
  * **本地样本归档**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_56514c259079e72b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安全工具伪装与无痕透明入口

* **行为序列与强迫交互**：
  1. 样本使用紫色锁盾图标并将桌面应用名设为 `Security Checker`，伪装为手机安全检测与防护工具诱导安装。
  2. 入口 `LAUNCHER` Activity 设置 `excludeFromRecents=true` 并采用 `Theme.Translucent.NoTitleBar` 透明主题，点击后不呈现安全扫描或功能说明界面，直接隐藏任务历史并进入权限引导流程。
* **真实诱骗原话 / 界面文案**：

> **【桌面与无障碍列表伪装名称】**
> * `Security Checker`（桌面应用伪装名）
> * `Security`（系统无障碍列表内的简化服务名，未附带功能描述）

#### 阶段 2：集中权限审阅与无障碍页面强跳

* **行为序列与强迫交互**：
  1. 启动后首先由系统弹出旧版适配权限审阅页（`ReviewPermissionsAct`），以 `Security Checker` 名义一次性索取相机、文件与媒体、通话记录、联系人、麦克风、短信、电话及位置权限，诱导点击 `Continue`。
  2. 透明入口随即无条件直接跳转至系统无障碍设置页，全程未显示取消按键或自定义说明对话框。
* **真实诱骗原话 / 界面文案**：

> **【样本伪装名触发的系统权限审阅页与兼容警告弹窗文案】**
> * `"Choose what to allow Security Checker to access"`（请选择允许 Security Checker 访问的权限）
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新，或联系开发者。）

![阶段 2 实景（本机实拍）：真机运行复现中样本使用紫色盾牌图标并以 Security Checker 名义触发系统权限审阅页](../../../../assets/samples/android/56514c259079_raw_frame.png)

#### 阶段 3：泛系统词误导授权与拒权重跳压迫

* **行为序列与强迫交互**：
  1. 进入系统 `Accessibility` 设置页后，服务以与包名 `cmf0.c3b5bm90zq.patch` 毫无关联的单个词 `Security` 出现，且未配置 `android:description`，容易使普通用户误认为系统内建安全组件。
  2. 若用户未开启服务并返回，样本借助 `onResume` 生命周期持续死循环重拉无障碍设置页（真机复现结论：`RELAUNCHED_A11Y_SETTINGS`），迫使用户放行。
* **真实诱骗原话 / 界面文案**：原文未披露额外的样本自制弹窗话术，仅以 `Security` 服务名与 `onResume` 循环重拉实施诱导。

![阶段 3 实景（本机实拍）：5 帧真机运行序列图，展示 Security Checker 权限审阅页、跳转无障碍设置页与兼容弹窗，以及拒权返回 2 秒后自动重拉无障碍设置页的过程](../../../../assets/samples/android/56514c259079_utg_storyboard.png)

#### 阶段 4：动态开启 `eventTypes=-1` 全量窃屏

* **行为序列与强迫交互**：
  1. 获权后样本根据硬编码开关字符串（`gp="..."`）动态激活恶意逻辑，并通过无障碍服务设置 `eventTypes=-1` 监听所有系统与第三方应用事件。
  2. 持续读取前台应用界面节点信息（`AccessibilityNodeInfo`），实现对全设备屏幕内容、凭据输入及短信通讯数据的窃取与远控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础特征**：标准未加壳 APK（本地体积 `821,918` 字节），内含 1 个未加壳 DEX（`586,436` 字节），无商用加壳特征。
* **命名与运行时监听对抗**：
  * **包名与服务名割裂**：包名混淆为 `cmf0.c3b5bm90zq.patch`，桌面名为 `Security Checker`，而无障碍列表标签浓缩为单个泛系统词 `Security` 且缺失 `android:description`。
  * **无痕重跳与全量事件捕获**：`LAUNCHER` Activity 启用 `excludeFromRecents=true` 与 `Theme.Translucent.NoTitleBar`；获权后动态设置 `eventTypes=-1` 捕获全部无障碍事件，并依据硬编码开关 `gp` 控制功能执行。
* **明文命中核心 API 与权限**：`AndroidManifest.xml` 与 DEX 明文包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`AccessibilityService`、`AccessibilityNodeInfo`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报告（本篇基于本地实样逆向与真机运行取证整理，源自 `MalRadar_2014_2021` 样本池，归属母事件 `[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **真实下载样本**：
  * 样本 SHA-256：`56514c259079e72b2e86d81bec3a73be404f480f8cc679c5cf4624c1dfab01e8`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_56514c259079e72b.apk`
