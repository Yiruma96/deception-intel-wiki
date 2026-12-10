# [sample] DoNot Team（APT-C-35）零应用内引导自隐藏桌面图标冒充 Google Play Service 无障碍键盘记录样本（com.system.android.updater / cf590127）

* **攻击类型**：高危权限诱导 · Android 国家级 APT 静默无障碍权限滥用、品牌仿冒（伪装系统组件）与全量键盘记录窃密
* **活跃时间与地区**：南亚地区（360 威胁情报中心披露链路；MalRadar 实测入库）· 具体在野发案量、感染设备数与涉案损失原文未披露
* **涉事软件与样本**：恶意家族 `DoNot Team`（APT-C-35）；Android 包名 `com.system.android.updater`、伪装应用名与无障碍服务显示名 `Google Play Service`（`targetSdk=22`）；无障碍服务类 `com.system.android.updater.nine.ninere`、后台总控服务 `com.system.android.updater.ten.ten`；涉及高危权限 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`WRITE_SETTINGS`、定位与存储共 21 项权限；内置局域网 C2 与载荷地址 `hxxp://192[.]168[.]1[.]23:46/hello/upload`、`hxxps://docs[.]google[.]com/uc?id=0B7XnkW5Cp2z4YTVRTnR2M3lIQ2M`；SHA-256 `cf59012780efc61b5b43f871b930f641aefe5f8ec87290c20ab643fb60d86fc3`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DoNot_Team_cf59012780efc61b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动伪装系统组件打包申请旧版全量敏感权限

* **行为序列与强迫交互**：
  1. 样本刻意维持低 `targetSdk`（`22`），在目标设备首次安装运行后由系统触发旧版权限审查页面 `com.google.android.permissioncontroller/ReviewPermissionsActivity`。
  2. 页面顶部以 `Google Play Service`（仅与官方 `Google Play services` 相差末尾字母 `s`）伪装系统底层服务，将短信收发查看、文件与媒体、通讯录、通话记录、拨打电话、麦克风录音及设备定位等敏感权限打包展示，诱导受害者一次性点击 `Continue` 放行。
* **真实诱骗原话 / 界面文案**：

> **【权限审查界面身份伪装与权限清单】**
> * `"Choose what to allow Google Play Service to access"`（选择允许 Google Play Service 访问的内容）
> * `"SMS: send and view SMS messages"`（短信：发送和查看短信）
> * `"Files and media: access photos, media, and files on your device"`（文件和媒体：访问设备上的照片、媒体和文件）
> * `"Contacts: access your contacts"`（通讯录：访问您的联系人）
> * `"Call logs: read and write phone call log"`（通话记录：读取和写入通话记录）
> * `"Phone: make and manage phone calls"`（电话：拨打和管理通话）
> * `"Microphone: record audio"`（麦克风：录制音频）
> * `"Location: access this device's location"`（位置：访问此设备的位置信息）

![阶段 1 实景（本机真机实拍）：伪装 Google Play Service 权限审查页一次性列出短信、文件媒体、通讯录、通话记录、电话、录音与定位权限](../../../../assets/samples/android/cf59012780ef_raw_frame.png)

#### 阶段 2：冷启动零应用内界面自隐藏桌面图标

* **行为序列与强迫交互**：
  1. 权限审查页点击确认后进入 `com.system.android.updater.MainActivity#onCreate`，代码不调用 `setContentView` 渲染任何应用内引导或功能界面。
  2. 桌面仅弹出系统针对低版本 APK 的旧版兼容提示框，待用户点击 `OK` 后，应用无主界面呈现。
  3. 样本先拉起后台总控服务 `com.system.android.updater.ten.ten`（`IntentService`），随即调用 `PackageManager.setComponentEnabledSetting(getComponentName(), COMPONENT_DISABLED, DONT_KILL_APP)` 禁用自身入口组件，并通过 `#removeShortcut()` 发送 `UNINSTALL_SHORTCUT` 广播清除 `"ServiceUpdate"` 快捷方式，令桌面图标消失，制造「安装失败」或「已在后台完成系统更新」的错觉。
* **真实诱骗原话 / 界面文案**：

> **【旧版兼容性提示弹窗与隐藏快捷方式名】**
> * `"Google Play Service"` / `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."` / `"OK"`（Google Play Service / 此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。/ 确定）
> * `"ServiceUpdate"`（源码硬编码清除桌面快捷方式目标名）

#### 阶段 3：零主动跳转规避监控，系统无障碍列表高仿名潜伏诱开

* **行为序列与强迫交互**：
  1. 静态源码显示，该样本虽保留了检测无障碍是否开启的方法 `com.system.android.updater.nine.nine#isAccessibilitySettingsOn`，但该方法交叉引用为空，且全包代码从不主动调用 `ACTION_ACCESSIBILITY_SETTINGS`，亦无拒权弹窗循环或悬浮遮罩（真机拒权探针下呈 `GRACEFUL_STAY_OR_DEGRADE` 静默降级）。
  2. 样本将 `AndroidManifest.xml` 中的 `<service android:label="@string/app_name">` 与 `res/xml/accessibility.xml` 中的 `android:description="@string/app_name"` 均设置为 `Google Play Service`，在系统「设置 → 无障碍 → 已下载的服务」中以高仿系统核心组件名称长期潜伏。
  3. 依赖受害者在日常排查系统设置时误认为是官方组件而手动开启，或由外围定向社工聊天/语音指导受害者前往系统设置启用该名为 `Google Play Service` 的无障碍条目。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项名称与描述】**
> * `"Google Play Service"`（无障碍服务标题与描述均复用 `@string/app_name`）

![阶段 3 实景（本机真机实拍 UTG 全流转图）：记录旧版权限审查、兼容提示、桌面图标自隐藏后跳转系统设置无障碍列表及静默停驻状态](../../../../assets/samples/android/cf59012780ef_utg_storyboard.png)

#### 阶段 4：全局无障碍键盘记录与后台多模块静默窃密外传

* **行为序列与强迫交互**：
  1. 一旦受害者手动开启 `Google Play Service`（`com.system.android.updater.nine.ninere`）无障碍服务，该服务全局通配监听窗口内容（未限定 `packageNames`，`canRetrieveWindowContent=True`）。
  2. 在 `ten.fg.klog.wm` 标志启用期间，持续捕获 `TYPE_VIEW_TEXT_CHANGED (16)` 事件，记录用户在即时通讯应用（如 WhatsApp、Telegram、Signal 等）与密码输入框中的全量键入内容。
  3. 后台服务 `com.system.android.updater.ten.ten` 同步调度多模块采集器（`One/two/three/four/five/nine/eleven/thirteen`）收集短信、联系人、通话记录、录音与位置信息，并向内置上传端点外发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **非加壳全明文结构**：`classes.dex` 未加壳、无加密载荷，反编译源码直接可读。
* **入口组件自禁用与反快捷方式痕迹**：`MainActivity#onCreate` 无 `setContentView`，拉起 `ten.class` 服务后调用 `PackageManager.setComponentEnabledSetting(..., COMPONENT_DISABLED, DONT_KILL_APP)` 并广播 `UNINSTALL_SHORTCUT` 清除 `"ServiceUpdate"`。
* **规避动态 Intent 钩子的死代码设计**：包内存在 `com.system.android.updater.nine.nine#isAccessibilitySettingsOn` 辅助检测方法但无任何调用点，且全包不发起 `ACTION_ACCESSIBILITY_SETTINGS` 跳转。
* **无障碍配置与能力位**：无障碍服务类名 `com.system.android.updater.nine.ninere`，配置位于 `res/xml/accessibility.xml`；声明 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，未配置 `packageNames` 限定范围。
* **外联与载荷端点**：硬编码本地/测试及云端载荷地址 `hxxp://192[.]168[.]1[.]23:46/hello/upload` 与 `hxxps://docs[.]google[.]com/uc?id=0B7XnkW5Cp2z4YTVRTnR2M3lIQ2M`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部网页链接（本档案基于本地静态逆向与真机 UTG 实测取证生成，关联上游情报披露组织为 360 威胁情报中心 / MalRadar）
* **真实下载样本**：
  * SHA-256：`cf59012780efc61b5b43f871b930f641aefe5f8ec87290c20ab643fb60d86fc3`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DoNot_Team_cf59012780efc61b.apk`
