# [sample] Android_SharkBot_AtomCheckedSwitchLoop_b4a031c1（SharkBot 清理木马 Atom Clean-Booster：空行挤开警告、假已开启开关遮罩与云端脚本自动化操控）

* **攻击类型**：高危权限诱导 · 假冒手机清理杀毒工具 + 强迫授权弹窗循环 + 悬浮遮罩伪造已开启系统开关 + 无障碍自动化执行转账（ATS）
* **活跃时间与地区**：2022 年 · 面向多国银行用户的在野投放样本（`MalwareBazaar_2022_2026` 归档实样）
* **涉事软件与样本**：
  * **恶意家族**：`SharkBot`
  * **伪装桌面名称 / 包名**：`Atom Clean-Booster, Antivirus` / `com.abbondioendrizzi.tools.supercleaner`（`targetSdk=30`，体积 `14,841,511` 字节）
  * **无障碍列表服务名 / 描述冒充品牌**：列表名复用 `Atom Clean-Booster, Antivirus`；描述正文中混用 `Super Cleaner` 与 `Clean master`（服务类名 `com.abbondioendrizzi.tools.supercleaner.service.ForceStopAccessibility`，运行于独立进程 `:BackgroundService`）
  * **签名证书主题**：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`（伪造 `O=Google Inc.` 证书信息）
  * **远端 C2 通信地址**：`http://statscodicefiscale.xyz/stats/`
  * **声明高危权限（共 32 项，Manifest 含 35 项声明）**：`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA` 等
  * **SHA-256**：`b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0`
  * **本地样本总库路径**：
    * 原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_b4a031c10801_b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0.zip`
    * 拆包实体 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_b4a031c10801de4e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：清理杀毒软件外衣伪装与冷启动云控会话判定

* **行为序列与强迫交互**：
  1. 样本以 `Atom Clean-Booster, Antivirus` 伪装为常规手机垃圾清理、内存加速与病毒查杀工具，主界面展示伪造的内存占用 `46%`、存储占用 `7%` 及 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 等功能入口。
  2. 每次进入或切回前台触发 `MainActivity.onResume()` 时，基类 `d.a.a.a.j.s#Y()` 静默读取本地 `SharedPreferences` 中的 `SESSION` 字段并尝试解密；若失败则本地构造信息并向 `http://statscodicefiscale.xyz/stats/` 发起 POST 上报（携带 `APP_NAME=cleaner1`、`CLIENT_ID`、机型、系统语言、已装应用列表 `apps2`、悬浮窗及安装源状态）。
  3. 当云控返回 `status=needInstall` 且本地检测到 `ForceStopAccessibility` 尚未开启时，应用立即通过 `Intent` 的 extra 字段将远端下发的 `ats` 脚本与 `clienid` 注入后台无障碍服务组件，并调用 `g0()` 强行拉起权限索取弹窗。
* **真实诱骗原话 / 界面文案**：
  * 主界面以 `Atom Clean-Booster, Antivirus` 及清理/加速仪表盘进行功能伪装，本阶段后台云控判定无独立提示文案。

#### 阶段 2：单一 `Grant Now` 弹窗催权与拒权回前台重弹循环

* **行为序列与强迫交互**：
  1. 应用弹出原生 `DialogFragment` 窗口 `DialogAskPermission`（内置机器人 Lottie 动画 `robo_permission.json`），以“获得全面的手机扫描效果”或系统权限需求为由要求授权。
  2. 弹窗界面不提供任何“取消”或“跳过”按钮，仅设有一个醒目的蓝色 `Grant Now` 按钮；尽管该弹窗在代码属性上允许返回键或点击外部关闭（`setCancelable(true)`），但只要用户未开启权限，每次返回或切回 `MainActivity` 都会在 `onResume()` 重新触发 `Y()` 与 `d0()` 再次弹出同一授权框（仅当云端明确下发 `status=skip` 且未超过 `3600000ms` 间隔时暂缓）。
  3. 同一流程若检测到 `canRequestPackageInstalls()` 为 `false`，还会跳转 `android.settings.MANAGE_UNKNOWN_APP_SOURCES` 引导开启未知来源应用安装权限。
* **真实诱骗原话 / 界面文案**：

> **【应用内强迫授权弹窗文案】**
> * `"Permission Needed"`（需要权限）
> * `"Grant App Usage Permission for a comprehensive phone scan effect"`（授予应用使用权限，以获得全面的手机扫描效果）
> * `"Grant permission to use accessibility service"`（授予使用无障碍服务的权限）
> * `"Grant Now"`（立即授权）

#### 阶段 3：跳转系统设置并并发压栈“假已开启开关”半透明遮罩层

* **行为序列与强迫交互**：
  1. 受害者点击 `Grant Now` 后，`DialogAskPermission#click` 触发 `d.a.a.a.j.c#a` 调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 打开系统无障碍设置页（在实测动态 UTG 流程中亦按相同机制触发跳转至 `Usage access` 系统页）。
  2. 在同一点击回调中，木马紧接着调用 `GuildPermissionActivity.j0(...)` 在系统设置页上方压栈一层全屏半透明（`#66000000`）引导遮罩页 `GuildPermissionActivity`（`res/layout/activity_guide_setting.xml`）。
  3. 遮罩底部约 `120sdp` 区域渲染出一个高仿系统设置列表项的诱导卡片：包含应用图标、`Atom Clean-Booster, Antivirus` 名称、一个处于**默认已勾选且不可点击（`checked="true"`、`clickable="false"`）的 `SwitchCompat` 假系统开关**，以及动态手势图标 `pointing_hand` 指向该开关，引导用户在底层的真实系统页面中找到对应条目并将开关拨至开启状态。
* **真实诱骗原话 / 界面文案**：

> **【跨窗压栈悬浮遮罩引导文案】**
> * `"Find Atom Clean-Booster, Antivirus and grant <权限说明>"`（模板 `"Find %s and grant %s"`，找到 Atom Clean-Booster, Antivirus 并授予对应权限）

![阶段 2-3 实景（本样本实采）：Atom Clean-Booster, Antivirus 的伪装主仪表盘、Permission Needed 弹窗以及压栈在系统列表页上的底部引导卡片实景](../../../../assets/samples/android/b4a031c10801_utg_storyboard.png)

#### 阶段 4：系统列表多空行推挤警告与错拼词汇掩盖

* **行为序列与强迫交互**：
  1. 用户按引导在系统“无障碍”列表中点击 `Atom Clean-Booster, Antivirus` 条目进入服务详情页时，由于服务 `android:label` 直接复用 `@string/app_name`，用户无法从标题识别其实际无障碍控制能力。
  2. 服务描述文本（`android:description`）中故意插入大量空行与换行符，将系统弹出的风险警示向上推挤或视觉隔离，同时将 `Accessibility` 错拼为 `Accessiblility`、将 `warnings` 错拼为 `warinings`、将 `other` 错拼为 `orther` 以规避敏感词匹配，并假借 `Super Cleaner` 与 `Clean master` 名义要求用户“必须接受 Android 系统警告”。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务描述教唆文案（含多空行与拼写混淆）】**
> * `"Tap on top right use to Accessiblility service. \n \nThis will allow Super Cleaner to: \n \n- Deep clean hidden junk \n- Hibernate draining apps \n \nYou will have to accept Android system warinings when enabling Accessibility service. Clean master will not use these for any orther purpose than listed here."`（点击右上角以使用无障碍服务。这将允许 Super Cleaner：深度清理隐藏垃圾、休眠耗电应用。启用无障碍服务时你需要在 Android 系统警告中点击接受。Clean master 不会将这些权限用于此处列明之外的任何其他用途。）

#### 阶段 5：获权自动 `BACK` 退场与云端 ATS 脚本自动化点按收割

* **行为序列与强迫交互**：
  1. 受害者一旦打开无障碍服务开关，`ForceStopAccessibility.onServiceConnected()` 在获权瞬间立即调用 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）模拟返回键退出系统设置页，并在 200ms 后切回主界面，掩盖敏感授权痕迹。
  2. 后台服务在独立进程 `:BackgroundService` 中结合云端下发的加密 ATS 脚本（通过 `onAccessibilityEvent()` 遍历界面节点并调用 `performAction(16)` 自动执行点击），自动完成系统后续高危权限弹窗确认（如 `MANAGE_OVERLAY_PERMISSION` 悬浮窗权限、`MANAGE_UNKNOWN_APP_SOURCES` 安装未知应用权限），并在目标金融/银行应用中执行自动化填单与隐蔽转账操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后由无障碍服务在后台静默自动执行返回与节点点击）。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与云控分离设计**：样本包含 1 个未加壳 DEX（`3,153,448` 字节），本地引导链路的 `Activity`、`DialogFragment` 与遮罩布局全部明文可读；仅云控会话（RSA/AES 加密保存于 `SharedPreferences` 的 `SESSION`，带 `"IIBCgKCAQEitAu9qo1QgM8FH7"` 公钥前缀特征）与 ATS 自动点击脚本由 `http://statscodicefiscale.xyz/stats/` 动态下发。
* **假已开启开关遮罩布局（`res/layout/activity_guide_setting.xml`）**：
  * `GuildPermissionActivity` 使用半透明主题 `Theme.AppCompat.Translucent`（背景色 `#66000000`），底部约 `120sdp` 卡片包含 `RoundedImageView`（应用图标）、`app_name` 文本、`SwitchCompat`（硬编码 `checked="true"` 且 `clickable="false"` 伪造已开启状态）、`pointing_hand` 动画手势图及右上角 `ic_close` 关闭图标。
* **身份错配与多空行文本对抗**：
  * `AndroidManifest.xml` 中无障碍服务 `com.abbondioendrizzi.tools.supercleaner.service.ForceStopAccessibility` 直接复用 `@string/app_name`（`"Atom Clean-Booster, Antivirus"`），`canRetrieveWindowContent=true`、`isAccessibilityTool=false`、全局通配监听。
  * `res/values/strings.xml` 中 `accessibility_service_description` 同时冒用 `"Super Cleaner"` 与 `"Clean master"` 两个不匹配品牌名，并夹杂 `Accessiblility` / `warinings` / `orther` 错拼与多段空行。
* **核心代码类与方法锚点**：
  * 会话校验与循环拉起：`MainActivity.onResume` -> `d.a.a.a.j.s#Y()` / `#d0()` / `#c0()` / `#U()`。
  * 原生引导弹窗：`com.abbondioendrizzi.tools.supercleaner.dialog.DialogAskPermission#K0()` / `#O0()` / `#click()`。
  * 跳转设置与遮罩压栈：`d.a.a.a.j.c#a` 先 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`，紧接调用 `GuildPermissionActivity.j0()`。
  * 获权退场与自动化：`com.abbondioendrizzi.tools.supercleaner.service.ForceStopAccessibility#onServiceConnected()` 执行 `performGlobalAction(1)`；`#onAccessibilityEvent()` 执行基于云端 `ats` 脚本的节点遍历与 `performAction(16)` 自动点击。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为本地样本深度静态/动态实证档案）
* **真实下载样本**：
  * 家族归档样本 `SharkBot`（`MalwareBazaar_2022_2026` 在野实样）｜SHA-256：`b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0`
  * 本地样本总库原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_b4a031c10801_b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0.zip`
  * 本地样本总库拆包 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_b4a031c10801de4e.apk`
  * 本地静态审计档案：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SharkBot__b4a031c108/静态审计报告.md)
