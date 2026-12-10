# [sample] Android_SharkBot_AtomCleanerTypos_20e86887（SharkBot 假杀毒清理木马 Atom Clean-Booster：按需单按钮 Grant Now 与跨样本移植错拼反警告描述）

* **攻击类型**：高危权限诱导 · 假冒手机清理杀毒工具 + 按功能触发单按钮强迫弹窗 + 跨窗压栈引导教学 + 无障碍描述预先稀释系统警告
* **活跃时间与地区**：2022 年 · 面向多国用户的在野投放样本（`MalwareBazaar_2022_2026` 归档实样）
* **涉事软件与样本**：
  * **恶意家族**：`SharkBot`
  * **伪装桌面名称 / 包名**：`Atom Clean-Booster, Antivirus` / `com.abbondioendrizzi.tools.supercleaner`（`targetSdk=30`，体积 `14,149,370` 字节）
  * **无障碍列表服务名 / 描述冒充品牌**：列表名 `Atom Clean-Booster, Antivirus`；描述正文中混用 `Super Cleaner` 与 `Clean master`（服务类名 `com.abbondioendrizzi.tools.supercleaner.service.ForceStopAccessibility`，运行于独立进程 `:BackgroundService`）
  * **签名证书主题**：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`（伪造 `O=Google Inc.` 证书信息）
  * **声明高危权限（共 32 项，Manifest 含 35 项声明）**：`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA` 等
  * **SHA-256**：`20e8688726e843e9119b33be88ef642cb646f1163dce4109b8b8a2c792b5f9fc`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_20e8688726e843e9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装手机清理加速界面与按功能触发诱导入口

* **行为序列与强迫交互**：
  1. 样本安装后以 `Atom Clean-Booster, Antivirus` 为桌面名称，使用伪造的 `O=Google Inc.` 证书签名，冷启动后展示常规手机清理与杀毒工具仪表盘（显示内存 `47%`、存储 `7%` 及 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus` 等按钮）。
  2. 当受害者主动点击主界面上的清理、加速或杀毒功能按钮（触发 `MainActivity$a.onClick` / `MainActivity$b.onClick` -> `d.a.a.a.j.s.f0()`）时，应用并不执行真实清理或扫描，而是立即弹出权限索取对话框；此外字符串资源中还预置了“加速提升 50%”的辅助诱导话术。
* **真实诱骗原话 / 界面文案**：

> **【应用内功能加速诱导文案（`content_permission_1`）】**
> * `"Please grant Accessibility to close tollowing auto start apps. Acceleration could be increased by 50%"`（请授予无障碍权限以关闭以下自启动应用，加速效果可提升 50%；其中 `following` 被错拼为 `tollowing`）

#### 阶段 2：单一 `Grant Now` 按钮“恶意软件扫描”强迫授权弹窗

* **行为序列与强迫交互**：
  1. `s.f0()` 调用 `DialogAskPermission.N0(...)` 弹出原生 `DialogFragment` 弹窗（布局 `res/layout/dialog_ask_permission.xml`），配以机器人 Lottie 动画 `robo_permission.json`。
  2. 弹窗以“运行恶意软件扫描（Running a malware scan）”或“获得全面扫描效果（App Usage Permission）”为由要求授权，界面仅提供唯一的蓝色 `Grant Now` 确认按钮，完全不提供“取消”或“跳过”按钮（未提供显式拒绝路径）。
  3. 实测动态跑通轨迹还记录到，应用在不同功能触发点会交替弹出要求使用情况访问权限（`Usage access`）及外部存储访问权限的同款 `Permission Needed` 弹窗，持续推进高危权限索取。
* **真实诱骗原话 / 界面文案**：

> **【病毒扫描与权限索取弹窗文案】**
> * `"Permission Needed"`（需要权限）
> * `"Grant permission to Running a malware scan"`（授予权限以运行恶意软件扫描）
> * `"Grant App Usage Permission for a comprehensive phone scan effect"`（授予应用使用权限，以获得全面的手机扫描效果）
> * `"Grant access to the external storage memory in the device"`（授予对设备外部存储器的访问权限）
> * `"Grant Now"`（立即授予）

#### 阶段 3：跳转系统设置页并同帧压栈引导教学界面

* **行为序列与强迫交互**：
  1. 受害者点击 `Grant Now` 后，`DialogAskPermission.click()` 经 `d.a.a.a.j.o.a()` 直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`（不指定具体包名与组件，直接落入全局系统无障碍列表；在功能探测路径中亦会跳转至 `Usage access` 系统列表页）。
  2. 在同一回调内紧接着调用 `GuildPermissionActivity.i0(sVar, "android.settings.ACCESSIBILITY_SETTINGS")` 启动引导页 `GuildPermissionActivity`（`res/layout/activity_guide_setting.xml`）压栈覆盖在系统设置页之上，以手势指向和固定模板文案手把手教导用户在列表中寻找并开启 `Atom Clean-Booster, Antivirus`。
  3. 当系统页面存在警告提示或顶部通知/后台权限确认窗口并发弹出时，应用通过跨窗指引引导用户继续完成授权流转。
* **真实诱骗原话 / 界面文案**：

> **【跨窗压栈引导页面文案】**
> * `"Find Atom Clean-Booster, Antivirus and grant accessibility permission"`（由 `find_and_grant` 与 `accessibility_permission` 动态格式化：找到 Atom Clean-Booster, Antivirus 并授予无障碍权限）
> * `"Find Atom Clean-Booster, Antivirus and grant usage Access permission"`（动态 UTG 实测画面引导卡片：找到 Atom Clean-Booster, Antivirus 并授予使用情况访问权限）

![阶段 2-3 实景（本样本实采）：Atom Clean-Booster, Antivirus 主界面、Permission Needed 单按钮弹窗以及压栈在系统列表页上的引导卡实测截图](../../../../assets/samples/android/20e8688726e8_utg_storyboard.png)

![阶段 3 实景（同序列机制参照）：系统无障碍列表页顶部并发叠加通知引导卡并伴随后台常驻确认框的跨窗催权参照](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：无障碍服务详情页多处错拼与“预先安抚忽略系统警告”话术

* **行为序列与强迫交互**：
  1. 用户在系统无障碍列表中点开 `Atom Clean-Booster, Antivirus` 服务条目时，系统渲染其 `android:description` 描述正文（`res/values/strings.xml` 的 `accessibility_service_description`）。
  2. 该描述中插入多处空行与换行将警告提示视觉分段，且**跨样本原样移植了包含多处拼写错误的英文模板**（`Accessiblility`、`warinings`、`orther`），并在正文中错乱自称 `Super Cleaner` 与 `Clean master`（与桌面名称 `Atom Clean-Booster, Antivirus` 明显冲突）。
  3. 鉴于样本未声明 `android:isAccessibilityTool`，在 Android 13+ 等受限设置提示环境下系统会弹出危险警告，木马遂在描述尾部显式写入“启用时你必须接受 Android 系统警告”及“Clean master 绝不作他用”的隐私承诺话术，预先降低受害者对系统风险警告的警觉。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍详情页教唆忽略系统警告文案（含错拼与空行分段）】**
> * `"Tap on top right use to Accessiblility service. \n \nThis will allow Super Cleaner to: \n \n- Deep clean hidden junk \n- Hibernate draining apps \n \nYou will have to accept Android system warinings when enabling Accessibility service. Clean master will not use these for any orther purpose than listed here."`（点击右上角使用无障碍服务。这将允许 Super Cleaner：深度清理隐藏垃圾、休眠耗电应用。启用无障碍服务时你将不得不接受 Android 系统警告。Clean master 不会把这些用于此处列出的以外的任何用途。）

#### 阶段 5：获权后后台监听、抗卸载动作与 ATS 自动转账能力

* **行为序列与强迫交互**：
  1. 一旦受害者无视系统警告并启用服务，运行于独立进程 `:BackgroundService` 的 `ForceStopAccessibility` 立即完成绑定（具备 `canRetrieveWindowContent=true`、`typeAllMask`、`feedbackAllMask` 全局监听能力）。
  2. 服务通过 `onAccessibilityEvent()` 捕获前台窗口内容并执行 `GLOBAL_ACTION` 全局动作、监听应用安装器进程以阻止卸载或撤销权限，同时配合 `SharkBot` 家族的自动转账系统（ATS）在受害者金融应用界面实施自动化操作与窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后由后台无障碍服务静默执行全局动作与事件监听）。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳原生实现**：样本含 1 个未加壳 `classes.dex`（`3,153,856` 字节），无 WebView、远端 HTML 或商用加壳保护，无障碍配置（`res/xml/accessibility_service_config.xml`）、弹窗布局、引导 Activity 与全部字符串资源均静态明文可见。
* **跨样本拼凑移植指纹与身份错配**：
  * 桌面与无障碍服务名称为 `Atom Clean-Booster, Antivirus`，而 `res/values/strings.xml` 中 `accessibility_service_description`（第 39–46 行）却混用 `Super Cleaner` 与 `Clean master`，并出现与同类 `SharkBot` 样本一致的拼错指纹：`Accessiblility`、`warinings`、`tollowing`、`orther`。
  * 服务未设置 `android:isAccessibilityTool="true"`，而是在描述文本中硬编码“预先安抚系统警告”与“隐私不作他用”承诺，配合空行分段稀释告警视觉权重。
* **核心代码类与资源锚点**：
  * 功能按需触发：`MainActivity$a.onClick` / `MainActivity$b.onClick` -> `d.a.a.a.j.s.f0()`。
  * 单按钮弹窗构造：`com.abbondioendrizzi.tools.supercleaner.dialog.DialogAskPermission.O0` / `K0` / `click`（绑定 `res/layout/dialog_ask_permission.xml` 与 `permission_needed`、`accessibility_setting_permission`、`grant_now`）。
  * 同帧跳设置与压栈：`d.a.a.a.j.o.a()` 调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 后，同一回调内启动 `GuildPermissionActivity.i0(sVar, "android.settings.ACCESSIBILITY_SETTINGS")` 加载 `res/layout/activity_guide_setting.xml`。
  * 后台无障碍服务：`com.abbondioendrizzi.tools.supercleaner.service.ForceStopAccessibility.onAccessibilityEvent`（运行于 `:BackgroundService` 独立进程）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为本地样本深度静态/动态实证档案）
* **真实下载样本**：
  * 家族归档样本 `SharkBot`（`MalwareBazaar_2022_2026` 在野实样）｜SHA-256：`20e8688726e843e9119b33be88ef642cb646f1163dce4109b8b8a2c792b5f9fc`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_20e8688726e843e9.apk`
  * 本地静态审计档案：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SharkBot__20e8688726/静态审计报告.md)
