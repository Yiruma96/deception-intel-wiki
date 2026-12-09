# [sample] StealJob DoNot APT-C-35 包名形近字冒充 Google 更新借单按钮弹窗诱开无障碍与拒权自隐身实样（d86e5400）

* **攻击类型**：APT 定向间谍攻击 · Android 包名拼写混淆仿冒系统更新组件（`com.update.gooqle`）、不可取消单按钮弹窗强导无障碍授权与退出口令自隐藏（StealJob）
* **活跃时间与地区**：2019 年（样本构建年份） · 南亚地区（`DoNot Team / APT-C-35` 定向间谍行动） · 原文未披露具体发案数量与感染规模
* **涉事软件与样本**：
  * **恶意家族 / 组织**：`StealJob` / `DoNot Team (APT-C-35)` · 平台：Android
  * **伪装名称与包名**：桌面图标名、无障碍服务名与说明三处统一伪装为 `Google Update Service`（`android:description="@string/app_name"`）；包名 `com.update.gooqle`（以字母 `q` 仿冒 `google`），内部服务类位于 `com.jgoogle.android.gservicekns.nine.ninere`（体积 `1,040,491` 字节，未加壳，1 个 `classes.dex` `434,208` 字节）
  * **高危权限（Manifest 共声明 24 项权限）**：含 `BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`WRITE_SETTINGS`
  * **SHA-256**：`d86e540090342256986bfb56795f5d6ae3a3fb2814c2a3f3f85d8fb98929fcf9`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/StealJob_d86e540090342256.apk`（关联本地样本及真机 UTG 审计目录：[StealJob__d86e540090.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/StealJob__d86e540090.apk)、[StealJob__d86e540090](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/StealJob__d86e540090)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：包名形近字伪装与大批量敏感权限前置索取

* **行为序列与强迫交互**：
  1. 攻击者使用视觉形近字包名 `com.update.gooqle` 构造恶意 APK，将应用名称、无障碍服务标签和描述统一伪装为 `Google Update Service`。
  2. 目标用户安装并首次启动后（真机 UTG Step 1–2），应用利用旧版 `targetSdk=22` 特性在系统权限审查界面一次性索取短信、文件媒体、联系人、通话记录、电话、麦克风与定位 7 大敏感权限组。
* **真实诱骗原话 / 界面文案**：

> **【应用及系统无障碍服务列表展示文案】**
> * `"Google Update Service"`（借用系统更新服务名掩盖形近拼写包名）

#### 阶段 2：不可取消单按钮弹窗强导开启无障碍服务

* **行为序列与强迫交互**：
  1. `MainActivity.onCreate` 注册周期任务（`job_demo_tag`）后，检查 `enabled_accessibility_services` 是否已包含 `com.jgoogle.android.gservicekns.nine.ninere`。
  2. 若尚未授权，应用调用 `AlertDialog.Builder.setCancelable(false)` 弹出无法通过点击空白处或返回键常规取消的单按钮强制引导框（真机 UTG Step 3），仅提供唯一 `Ok` 按钮逼迫用户跳转设置页。
* **真实诱骗原话 / 界面文案**：

> **【应用内硬编码不可取消弹窗逐字原话（来源：APK 代码静态提取）】**
> * `"Please enable 'Accessibility' for 'Google Update Service' to get this working. Tap on 'Ok' to go to Accessibility Settings."`（请为“Google Update Service”启用“无障碍”以使其正常工作。点击“Ok”前往无障碍设置。）
> * 唯一按钮文案：`"Ok"`

#### 阶段 3：跳转系统设置与拒权退出即抹除桌面图标

* **行为序列与强迫交互**：
  1. 用户点击 `Ok` 后，`MainActivity$1#onClick` 立即执行 `startActivity` 跳转系统无障碍设置页（`android.settings.ACCESSIBILITY_SETTINGS`）。
  2. 若用户拒绝授权或触发 `onBackPressed` / `onDestroy` 退出，`MainActivity#a()` 立即调用 `setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 并发送 `UNINSTALL_SHORTCUT` 广播自毁桌面图标，阻碍受害者后续查找与撤权；真机点 `Deny` 后界面在 +2.0s / +5.5s / +10.5s 持续困于空白 `MainActivity` 中且无正常业务功能出口（7 节点 / 8 边）。
* **真实诱骗原话 / 界面文案**：本阶段主要为系统无障碍设置列表项 `"Google Update Service"` 展示及组件自隐藏，无额外对话文案。

#### 阶段 4：全局无障碍监听与多维隐私信息窃取

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务，后台服务 `com.jgoogle.android.gservicekns.nine.ninere#onAccessibilityEvent` 依据配置文件全局无包名限制监听窗口与文本变化事件（事件类型 `8/16/32/2048`），并可读取屏幕窗口内容。
  2. 结合前置已获取的短信、通话记录、联系人与录音高危权限，在后台静默实施多维隐私信息采集。
* **真实诱骗原话 / 界面文案**：本阶段全程后台静默执行，无用户可见界面与文案。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与 Manifest 配置（实样 `d86e5400...apk`，1,040,491 字节）**：
  * **字节取证概貌**：标准未加壳 APK，含 1 个明文 `classes.dex`（`434,208` 字节），`AndroidManifest.xml` 共声明 24 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。
  * **无障碍能力位与服务配置（`res/xml/accessibility.xml`）**：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，未限制 `packageNames`，`android:description` 复用 `@string/app_name`（`"Google Update Service"`）。
  * **核心代码锚点**：`com.jgoogle.android.gservicekns.MainActivity#onCreate`（状态检测与不可取消弹窗）、`MainActivity$1#onClick`（跳转 `ACCESSIBILITY_SETTINGS`）、`MainActivity#a()`（桌面图标自隐藏）、`com.jgoogle.android.gservicekns.nine.ninere#onAccessibilityEvent`（全局无障碍事件监听）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇依据原样本归档记录及本地 APK 静态/真机取证整理，关联母页 `wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md`）
* **真实下载样本**：
  * SHA-256：`d86e540090342256986bfb56795f5d6ae3a3fb2814c2a3f3f85d8fb98929fcf9`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/StealJob_d86e540090342256.apk`
  * 本地关联样本及真机 UTG 审计目录：[StealJob__d86e540090.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/StealJob__d86e540090.apk)、[StealJob__d86e540090](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/StealJob__d86e540090)
