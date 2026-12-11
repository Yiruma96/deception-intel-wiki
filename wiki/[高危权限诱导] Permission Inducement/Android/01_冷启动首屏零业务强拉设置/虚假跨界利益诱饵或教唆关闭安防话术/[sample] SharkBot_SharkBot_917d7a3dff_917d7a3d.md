# [sample] SharkBot 伪装杀毒清理应用「Antivirus Y5, Cleaner, Booster」冷启动阻断弹窗与叠层诱导无障碍权限样本剖析（917d7a3dff）

* **攻击类型**：Android 高危权限诱导 · 假杀毒清理工具伪装 + 冷启动无取消原生弹窗 + 压栈全屏引导页与云控无障碍自动化劫持（SharkBot）
* **活跃时间与地区**：2022 年捕获（来源池 `MalwareBazaar_2022_2026`）· 面向英文 Android 用户群 · 单包实样独立剖析（同池 SharkBot 家族样本共 15 例）
* **涉事软件与样本**：伪装应用名 `Antivirus Y5, Cleaner, Booster`（无障碍说明中冒称 `Super Cleaner` 与 `Clean master`） · 包名 `com.fastcleaner.forphoneandroid.freenoads` · 恶意家族 SharkBot · 无障碍服务类 `com.fastcleaner.forphoneandroid.freenoads.service.ForceStopAccessibility`（进程 `:BackgroundService`，`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听） · 高危权限 `CAMERA`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` · SHA-256 `917d7a3dff486a6b2908607dccf5d8a2929e05bb1ce988aec40bcb194d999bd0` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_917d7a3dff486a6b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动伪装展示与前台服务驻留

* **行为序列与强迫交互**：
  1. 受害者安装并冷启动伪装为杀毒与清理加速工具的 `Antivirus Y5, Cleaner, Booster` 后，`SplashActivity` 自动跳转至主界面 `com.fastcleaner.forphoneandroid.freenoads.screen.main.MainActivity`。
  2. `MainActivity.onCreate` 立即启动 `ServiceManager` 前台服务，并构建包含 `Home`、`Toolbox`、`Personal` 三页的 `ViewPager` 面板，在主页展示内存占用（45%）、存储占用（7%）仪表及 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 等功能图标，在工具箱展示应用卸载与游戏加速说明，构建合法清理工具表象。
  3. 每次进入或回到 `MainActivity` 触发 `onResume` 时，立即调用基类检测方法 `d.e.a.a.j.r#W()`，先读取云控 JSON 配置（仅当远端 `status == "skip"` 时静默跳过），否则调用 `this.w.c(this, ForceStopAccessibility.class)` 检测无障碍服务是否已开启。
* **真实诱骗原话 / 界面文案**：

> **【主页与工具箱伪装界面文案】**
> * `"Antivirus Y5, Cleaner, Booster"`（“Antivirus Y5 清理与加速”）
> * `"Memory used"` / `"Storage used"`（“已用内存” / “已用存储”）
> * `"Junk files"` / `"CPU Cooler"` / `"Phone boost"` / `"Antivirus"` / `"Power Saving"` / `"Game Booster"`（“垃圾文件” / “CPU 降温” / “手机加速” / “杀毒” / “省电” / “游戏加速”）
> * `"App Uninstall - Rapidly uninstall useless apps"`（“应用卸载——快速卸载无用应用”）
> * `"Game Booster - Provide you faster and better game experience"`（“游戏加速——为您带来更快更好的游戏体验”）

![阶段 1 实景（本样本实采）：Antivirus Y5, Cleaner, Booster 真机动态运行 8 帧序列，展示主页 45% 内存与 7% 存储仪表、功能图标网格、Toolbox 工具箱页及桌面切换状态](../../../../assets/samples/android/917d7a3dff48_utg_storyboard.png)

#### 阶段 2：零步强阻断原生弹窗与唯一正向按钮逼迫

* **行为序列与强迫交互**：
  1. 当 `d.e.a.a.j.r#W()` 检测到 `ForceStopAccessibility` 未开启时，立即将标志位 `s` 置为 `1` 并调用 `e0()`，在冷启动零操作的前提下直接弹出原生 `DialogFragment`（`com.fastcleaner.forphoneandroid.freenoads.dialog.DialogAskPermission`，布局 `res/layout/dialog_ask_permission.xml`）。
  2. 弹窗顶部渲染 `robo_permission.json` 机器人守卫 Lottie 动画强化安全扫描暗示，标题显示 `"Permission Needed"`，底部仅设单一确认按钮 `"Grant Now"`（控件 ID `2131362572`），布局文件内完全不存在取消、跳过或关闭控件。
  3. 与此同时，`d.e.a.a.j.r#a0()` 在无障碍未开启时恒定返回 `true`，使存储、用量统计、悬浮窗等其它功能授权入口（`P`、`Q`、`X`）全部短路返回，用户无法绕过无障碍授权使用任何清理功能。
* **真实诱骗原话 / 界面文案**：

> **【冷启动不可取消原生弹窗文案】**
> * `"Permission Needed"`（“需要权限”）
> * `"Grant Now"`（“立即授予”）
>
> **【应用内其它分支及备用无障碍授权提示文案（`res/values/strings.xml`）】**
> * `"Grant permission to Running a malware scan"`（“授予权限以运行恶意软件扫描”）
> * `"Grant App Usage Permission for a comprehensive phone scan effect"`（“授予应用使用情况权限以获得完整的手机扫描效果”）

#### 阶段 3：跳转系统无障碍设置并压栈全屏引导页

* **行为序列与强迫交互**：
  1. 用户被迫点击唯一的 `"Grant Now"` 按钮后，触发 `DialogAskPermission#click` 并回调 `d.e.a.a.j.c#a`。
  2. 回调函数首先调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 打开系统“无障碍 / 已下载的服务”列表页，紧接着同一回调立即执行 `GuildPermissionActivity.g0(rVar, "android.settings.ACCESSIBILITY_SETTINGS")`，将自绘全屏引导页 `GuildPermissionActivity` 压入系统设置页的任务栈顶。
  3. `GuildPermissionActivity.onCreate` 按传入的 `"permission name"` 参数拼接显示操作指引文案，明确要求用户在系统列表中定位本应用名称并授予无障碍权限，页面附带两个交互按钮（ID `2131362082` 与 `2131362159`）。
* **真实诱骗原话 / 界面文案**：

> **【压栈全屏引导页文案】**
> * `"Find %s and grant %s"` + `"accessibility permission"`（动态格式化为 `"Find Antivirus Y5, Cleaner, Booster and grant accessibility permission"`，即“在列表中找到 Antivirus Y5, Cleaner, Booster 并授予无障碍权限”）

![阶段 3 实景（同序列机制参照）：系统无障碍列表页顶部并发叠加跨窗引导通知与后台运行授权对话框，展示在系统设置页上方压栈催权与持续施压的交互模式](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：系统无障碍说明排版挤占、错拼规避与拒权循环

* **行为序列与强迫交互**：
  1. 用户在系统无障碍列表看到服务名称为 `Antivirus Y5, Cleaner, Booster` 的条目，点入详情页后，其 `android:description`（`accessibility_service_description`）借助连续 `\n \n` 空行把提示正文挤出首屏可视区，并冒名自称为 `"Super Cleaner"` 与 `"Clean master"`，将无障碍权限包装为“深度清理隐藏垃圾、休眠耗电应用”。
  2. 描述正文预先教导用户“开启无障碍服务时你必须接受 Android 系统警告”，以提前矮化系统高危权限警示框的威慑作用；同时刻意将关键词拼错为 `Accessiblility`、`warinings`、`orther`。
  3. 若用户未开启开关即从系统设置页按返回键，退出后立即触发 `MainActivity.onResume -> W() -> a0() -> e0()`，1 秒内再次弹出完全相同的 `"Permission Needed / Grant Now"` 弹窗，形成无法跳过或降级的拒权死循环。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务说明逐字原文（含排版空行与刻意错拼）】**
> * `"Tap on top right use to Accessiblility service. \n \nThis will allow Super Cleaner to: \n \n- Deep clean hidden junk \n- Hibernate draining apps \n \nYou will have to accept Android system warinings when enabling Accessibility service. Clean master will not use these for any orther purpose than listed here."`（“点击右上角以使用无障碍服务。这将允许 Super Cleaner：- 深度清理隐藏垃圾 - 休眠耗电应用。开启无障碍服务时你须接受 Android 系统警告。Clean master 不会将其用于此处列明之外的任何其他用途。”）

#### 阶段 5：获权后云控自动化操作与未知来源安装续跳

* **行为序列与强迫交互**：
  1. 一旦用户开启 `ForceStopAccessibility`，服务连接后在 `:BackgroundService` 独立进程中监听全局窗口事件（`typeAllMask`）。
  2. `ForceStopAccessibility#onAccessibilityEvent` 从加密存储（`SharedPreferences "lopanel"` 经 `d.e.a.a.e.a#c` 解密）或远端接口 `this.w.b()` 读取云控 `JSONArray` 任务脚本，按脚本定义的 `event`、`action`、`nodes` 在第三方应用窗口内按 ID 或文本查找节点并模拟执行点击（`performAction(16)`）、滚动（`performAction(8192)`）及返回（`performGlobalAction(1)`）。
  3. 与此同时，`d.e.a.a.j.r#W()` 在确认无障碍服务已开启后继续自动跳转 `android.settings.MANAGE_UNKNOWN_APP_SOURCES` 引导放行未知来源应用安装权限；`onAccessibilityEvent` 中的 `intent` 动作同样可拉起该页，任务脚本结束后主动执行 `performGlobalAction(1)` 返回并跳回 `MainActivity`。
* **真实诱骗原话 / 界面文案**：本阶段为后台静默自动化操作与系统未知来源设置跳转，原文未披露额外应用内诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态代码可见性与云控分离**：无障碍诱导链路（弹窗、跳转、压栈引导页、服务配置、事件处理框架）在包内全部明文可见、无商用加壳与字节码加密；仅具体任务脚本位于加密的 `SharedPreferences "lopanel"`（经 `d.e.a.a.e.a#c` 解密）或服务端下发通道（`this.w.b()`），以及云控开关字段 `status == "skip"` 位于服务端（导致首启在特定环境下可能暂不弹窗）。
* **核心代码与资源锚点**：
  * 入口与循环检测：`com.fastcleaner.forphoneandroid.freenoads.screen.main.MainActivity#onCreate / #onResume`、`d.e.a.a.j.r#W`、`d.e.a.a.j.r#a0`、`d.e.a.a.j.r#e0`
  * 不可取消弹窗：`com.fastcleaner.forphoneandroid.freenoads.dialog.DialogAskPermission#K0 / #O0 / #click`、`res/layout/dialog_ask_permission.xml`（嵌入 Lottie 资源 `robo_permission.json`）
  * 设置跳转与叠层引导：`d.e.a.a.j.c#a`、`com.fastcleaner.forphoneandroid.freenoads.screen.guildPermission.GuildPermissionActivity#onCreate / #g0`
  * 无障碍服务与配置：`com.fastcleaner.forphoneandroid.freenoads.service.ForceStopAccessibility#onAccessibilityEvent / #b`、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml#accessibility_service_description`
* **身份错配与多套平行引导冗余**：桌面与无障碍服务名称均为 `Antivirus Y5, Cleaner, Booster`，但 `android:description` 中却混用 `Super Cleaner` 与 `Clean master` 两个完全不同的清理软件品牌名，且插入 `\n \n` 空行与错拼词（`Accessiblility`、`warinings`、`orther`）逃避关键字匹配；此外，`AndroidManifest.xml` 中同时内置 `com.security.applock.*` 与 `com.testapp.duplicatefileremover.*` 两套平行无障碍引导与组件入口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本案为本地捕获安装包独立静态与实测剖析档案，未关联外部单篇网页报告。
* **真实下载样本**：
  * 完整 SHA-256：`917d7a3dff486a6b2908607dccf5d8a2929e05bb1ce988aec40bcb194d999bd0`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_917d7a3dff486a6b.apk`
