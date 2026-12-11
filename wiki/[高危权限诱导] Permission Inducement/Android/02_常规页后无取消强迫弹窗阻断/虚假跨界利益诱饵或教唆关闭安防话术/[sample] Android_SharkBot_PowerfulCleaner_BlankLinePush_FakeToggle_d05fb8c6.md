# [sample] SharkBot 假杀毒清理应用 Powerful Cleaner, Antivirus 空行挤出警告与伪开关遮罩诱导样本分析

* **攻击类型**：高危权限诱导 · Android 无障碍服务劫持（假杀毒清理伪装 + 不可取消弹窗循环 + 设置页半透明假开关引导遮罩 + 空行挤出无障碍风险提示）
* **活跃时间与地区**：2022 年样本归档（来源池 `MalwareBazaar_2022_2026`，同批收录 `SharkBot` 家族样本 15 份；未披露具体受害地区分布、发案数与涉案金额）
* **涉事软件与样本**：
  * **伪装应用名称**：`Powerful Cleaner, Antivirus`（引导描述中混用 `Super Cleaner` 与 `Clean master` 品牌名）
  * **包名与 SDK**：`com.pagnotto28.sellsourcecode.supercleaner`（`targetSdkVersion=30`）
  * **签名证书 Subject**：`CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（伪造 `Google Inc.` 自签证书）
  * **恶意家族与服务类**：`SharkBot`；无障碍服务类 `com.pagnotto28.sellsourcecode.supercleaner.service.ForceStopAccessibility`（运行于独立进程 `:BackgroundService`）
  * **声明与命中高危权限/原语**：共声明 32 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`CAMERA`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`）；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`notif_listener_jump`
  * **样本 SHA-256**：`d05fb8c6899c96d1519e46eaea848ead6a17c7ddd0e20228e83c1aa9f264011d`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_d05fb8c6899c96d1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装杀毒清理工具入驻与主界面诱骗展示

* **行为序列与强迫交互**：
  1. 样本以手机清理与杀毒工具 `Powerful Cleaner, Antivirus` 名义运行，安装后在主界面 `MainActivity` 呈现系统仪表盘样式（实采界面显示 `48% Memory used`、`7% Storage used`），提供 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 等功能磁贴诱导交互。
  2. 应用内功能入口与提示文案将“关闭自启动应用”“运行恶意软件扫描”“全面手机扫描”直接与无障碍及应用使用情况权限绑定，并首先弹出权限弹窗索要外部存储、照片与媒体（`Allow Powerful Cleaner, Antivirus to access photos and media on your device?`）及 `App Usage` 权限，随后穿插伪造安全扫描页 `ResultAcitvity`（显示 `89%` 与 `Safety Scanning`，并将系统应用 `com.google.android.googlequicksearchbox` 标记异常）渲染设备风险恐慌。
* **真实诱骗原话 / 界面文案**：

> **【应用内功能入口加速诱导文案（`res/values/strings.xml` `content_permission_1` 等）】**
> * `"Please grant Accessibility to close tollowing auto start apps. Acceleration could be increased by 50%"`（请授予无障碍权限以关闭以下自启动应用，加速效果可提升 50%——原文含拼写错误 `tollowing`）
> * `"Enable now"`（立即启用——`Notificationbarcleanup_RightNow`）
> * `"Grant App Usage Permission for a comprehensive phone scan effect"`（授予应用使用情况权限以获得全面的手机扫描效果——`grant_app_permission`）

#### 阶段 2：不可取消弹窗阻断与 `onResume` 反复重弹

* **行为序列与强迫交互**：
  1. 每次用户进入或返回 `MainActivity`（及其 `d.j.a.a.j.s` 子页），`onResume()` 均会调用 `d.j.a.a.j.s#Y()` 校验 `d.j.a.a.l.d.c` 授权状态；一旦未开启无障碍服务，立即调用 `s#f0()`（在 `atsFull` 条件下 `s#c0()` 同样进入 `f0()`）弹出 `DialogAskPermission`（布局 `res/layout/dialog_ask_permission.xml`）。
  2. 弹窗顶部循环播放机器人 Lottie 动画 `robo_permission.json` 营造“安全扫描”视觉暗示，下方填充“需要权限 / 授予权限以运行一次恶意软件扫描”。
  3. 该对话框布局仅存在单一正向按钮 `tv_action_1`（`Grant now`），彻底剥离“取消”“稍后”或“跳过”控件；即使用户点击弹窗外部或按系统返回键暂时关闭，下一次 `MainActivity.onResume()`（含切后台再切回或从系统设置返回）仍会立即重新触发弹窗。
* **真实诱骗原话 / 界面文案**：

> **【不可取消原生弹窗文案（`DialogAskPermission#O0` 填充 `dialog_ask_permission.xml`）】**
> * 标题（`permission_needed`）：`"Permission Needed"`（需要权限）
> * 正文（`accessibility_setting_permission`）：`"Grant permission to Running a malware scan"`（授予权限以运行一次恶意软件扫描）
> * 唯一按钮（`grant_now`）：`"Grant now"`（立即授予）

#### 阶段 3：跳转系统设置页并发压栈半透明“假已开启开关”遮罩与空行文本对抗

* **行为序列与强迫交互**：
  1. 用户点击 `Grant now`（控件 ID `2131362572`）后，经 `DialogAskPermission$a#a` 调用 `d.j.a.a.j.e#a()`，通过裸 Intent Action `android.settings.ACCESSIBILITY_SETTINGS`（不指定包名）拉起系统无障碍服务列表页。
  2. **紧接着**，应用调用 `GuildPermissionActivity#i0()` 启动采用 `Theme.AppCompat.Translucent` 主题的半透明全屏遮罩页（布局 `res/layout/activity_guide_setting.xml`，背景 `#66000000`），直接压栈叠放在系统设置页之上。遮罩顶部显示“找到 `Powerful Cleaner, Antivirus` 并授予无障碍权限”与警告图标 `ic_warning`，底部绘制应用图标、应用名、一个硬编码 `android:checked="true"` 且 `android:clickable="false"` 的静态假开关 `SwitchCompat`，以及 `pointing_hand` 指手图标，误导用户照图在底层系统列表中开启本应用开关（同套 `GuildPermissionActivity` / `find_and_grant` 教学组件亦复用于 `USAGE_ACCESS_SETTINGS`、`ACTION_NOTIFICATION_LISTENER_SETTINGS`、`MANAGE_OVERLAY_PERMISSION`、`MANAGE_WRITE_SETTINGS`）。遮罩右上角虽有 `ic_close` 关闭图标，但退出后下一次 `onResume` 仍会重弹。
  3. 在系统无障碍服务列表中，`res/xml/accessibility_service_config.xml` 引用 `strings.xml` 第 39–46 行的 `accessibility_service_description` 作为 `android:description`：作者在首句后插入两段空白行将“深度清理/休眠省电”及“必须接受安卓系统警告”的提示挤出默认视口，并将服务品牌混写为 `Super Cleaner` 与 `Clean master`，同时故意拼错 `Accessiblility`、`warinings`、`orther` 以干扰文本关键字检测。
* **真实诱骗原话 / 界面文案**：

> **【系统设置页上方叠加半透明遮罩文案（`GuildPermissionActivity#onCreate` / `activity_guide_setting.xml`）】**
> * `"Find Powerful Cleaner, Antivirus and grant accessibility permission"`（找到 Powerful Cleaner, Antivirus 并授予无障碍权限——`find_and_grant` 格式化 `accessibility_permission`）
>
> **【系统无障碍列表项描述原文（`res/values/strings.xml` L39-L46，`accessibility_service_description`）】**
> * `"Tap on top right use to Accessiblility service.\n\nThis will allow Super Cleaner to:\n\n- Deep clean hidden junk\n- Hibernate draining apps\n\nYou will have to accept Android system warinings when enabling Accessibility service. Clean master will not use these for any orther purpose than listed here."`（点右上角使用无障碍服务。这将允许 Super Cleaner：深度清理隐藏垃圾、休眠耗电应用。启用无障碍服务时你将不得不接受安卓系统的警告。Clean master 不会将这些用于此处所列以外的任何用途。）

![阶段 3 实景（本机实拍）：SharkBot（d05fb8c6899c）8 帧动态 UTG 实采序列，展示清理首页（48% 内存/7% 存储）、无取消键 Permission Needed 弹窗、媒体权限弹窗、伪造扫描页（com.google.android.googlequicksearchbox）、App Usage 权限弹窗，以及在系统 Usage access 设置页底部叠加蓝条“Find Powerful Cleaner, Antivirus and grant usage Access permission”与指手引导图标的完整画面](../../../../assets/samples/android/d05fb8c6899c_utg_storyboard.png)

#### 阶段 4：获权后自动弹离设置页与云控自动点击收割

* **行为序列与强迫交互**：
  1. 一旦用户打开无障碍开关，独立进程 `:BackgroundService` 中的 `ForceStopAccessibility#onServiceConnected()` 在脚本态下立即执行 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`），并在 `200ms` 后继续后续操作，在用户尚未回看或复核风险提示前即将其强制弹出系统设置页。
  2. 随后 `ForceStopAccessibility#onAccessibilityEvent` 从 `SharedPreferences` 的 `SESSION` 字段读取经密钥 `IIBCgKCntNatAu9qo1QgM8FH7` 解密的云控 JSON 指令表，监听任意第三方应用窗口（`accessibility_service_config.xml` 未限定 `packageNames`，`canRetrieveWindowContent=True`），定位控件并执行 `performAction(16)` 自动点击，或按脚本指令跳转 `MANAGE_OVERLAY_PERMISSION`、`MANAGE_UNKNOWN_APP_SOURCES`，进而配合 `SharkBot` 的 ATS 自动填单与转账机制实施资金窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心引导与执行代码锚点**：
  * `com.pagnotto28.sellsourcecode.supercleaner.screen.main.MainActivity#onResume` → `d.j.a.a.j.s#Y()` / `d.j.a.a.j.s#f0()` / `s#c0()`：实现切回前台即重弹的无障碍检查与诱导入口。
  * `com.pagnotto28.sellsourcecode.supercleaner.dialog.DialogAskPermission#K0` / `#O0` / `#click`：加载 `res/layout/dialog_ask_permission.xml`（仅含单一按钮 `tv_action_1`），点击后经 `DialogAskPermission$a#a` → `d.j.a.a.j.e#a()` 发起 `android.settings.ACCESSIBILITY_SETTINGS` 跳转。
  * `com.pagnotto28.sellsourcecode.supercleaner.screen.guildPermission.GuildPermissionActivity#onCreate` / `#i0`：加载 `res/layout/activity_guide_setting.xml`（`#66000000` 遮罩层、伪 `checked="true"` 且 `clickable="false"` 的 `SwitchCompat`、`pointing_hand` 引导图标与 `ic_close`）。
  * `com.pagnotto28.sellsourcecode.supercleaner.service.ForceStopAccessibility#onServiceConnected` / `#onAccessibilityEvent`：配置 `res/xml/accessibility_service_config.xml`（`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配无包名白名单）；获权即时调用 `performGlobalAction(1)` 弹离设置页，并通过 `SESSION` 解密 JSON 脚本驱动 `performAction(16)` 自动点击。
* **文本对抗、伪造签名与多入口同构特征**：
  * **空行视口挤出与蓄意拼写变异**：`strings.xml` 中 `accessibility_service_description` 插入两处连续空行将警告说明下推至滚动区外，同时故意使用 `Accessiblility`、`warinings`、`orther` 与 `tollowing` 等畸形拼写，并在描述正文中穿插 `Clean master` 暴露多套模板拼接痕迹。
  * **伪造大厂证书与同源复制类**：自签证书 `Organization` 伪造为 `Google Inc.`（与同族 `Antivirus Y5` 等样本共享一致的伪造证书及换行挤出模板）；此外包内残存 `com.security.applock.ui.guildPermission.GuildPermissionActivity` 与 `com.testapp.duplicatefileremover.*` 等同源复制工程类，形成多入口代码复用结构。
  * **未加壳明文边界**：全包无商用加壳（含 1 个未加壳 DEX），诱导弹窗、遮罩布局与描述文案均以明文 Java/XML 存在于包内，仅后续远端自动点击指令表通过云端加密下发。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为在野恶意 APK 样本静态逆向与真机/模拟器动态 UTG 实测档案（原始来源标识：`MalwareBazaar_2022_2026`，无独立公开厂商博客链接）
* **真实下载样本**：
  * **样本 SHA-256**：`d05fb8c6899c96d1519e46eaea848ead6a17c7ddd0e20228e83c1aa9f264011d`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_d05fb8c6899c96d1.apk`
  * **关联主事件档案**：`[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md`
