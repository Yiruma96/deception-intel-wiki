# [sample] Android_SpyNote_2026TG88_MIUIScreenshot_34670aa2（2026 年 SpyNote 仿冒 TG88 结合远端 WebView 与双模无障碍诱导样本分析）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（反模拟器阻断 + 远端 WebView 加载 + 高仿设置页/MIUI 全屏截图双模引导 + 后台服务循环重拉 + `GLOBAL_ACTION` 防撤权）
* **活跃时间与地区**：2026 年在野捕获（`MalwareBazaar_2022_2026` 样本池收录）· 代码内置英语（`en`）、简体中文（`zh`）、土耳其语（`tr`）及阿拉伯语（`ar`）通知与引导文案；具体受害人数与实际投放地区未披露
* **涉事软件与样本**：伪装桌面与无障碍服务名 `TG88`（备用 `app_name` 保留不一致名称 `System Keyboard`，字符串库整体替换自 WhatsApp 文案模板；包名 `dtlaxmiguptaclasses.in.net`，`targetSdk=29`）；恶意家族 `SpyNote`；远端 WebView 与服务描述 URL `https://dtlaxmiguptaclasses.in.net/`；核心组件 `dtlaxmiguptaclasses.in.ycizuxlrfhxzgjtcizwmxswdjjxtfgynwvmhdqycjfrgnqsqwi2.aksnmvsovloyugmwsdtlqnfhfrcgzqsbzucrnjqmxbsuwfmqbc31`（Launcher）、`akkggiqdxjxbsmmldxaeoahntzgxxriknrzianehbninkbjbhb20`（无障碍引导 Activity）；前台服务与 IntentService `zguxtmaoafjyaszmzdqatvfgubxrvqshzrloednyyaafycyokm38`、`Bwschqghnwpuqjmpbobickxtjpuwclgmentobtrhlvggytbkdle9worker`；无障碍服务类 `dtlaxmiguptaclasses.in.ycizuxlrfhxzgjtcizwmxswdjjxtfgynwvmhdqycjfrgnqsqwi2.uwcynvwgdlqtpkqtoaliajvjajjhyjbwdbitrgjctjuycevtvw3.ljdzmgrvnbilsycsdqoogguxwawrsdzuqzhnjqusnqmukadcdt72`；泄露公开 AOSP 测试签名证书 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`、`MediaProjection` 录屏（清单共声明 31 项权限）；APK SHA-256 `34670aa23c3e50240fab2f820652f3f5d6eabf7177c6d6d4bba6c39a7b11aff9`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_34670aa23c3e5024.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动反模拟器拦截、安装通知预置与远端 WebView 加载

* **行为序列与强迫交互**：
  1. 样本以 `TG88` 名称落地桌面并使用泄露的 AOSP 测试证书签名。冷启动入口 `aksnmvsovloyugmwsdtlqnfhfrcgzqsbzucrnjqmxbsuwfmqbc31#onCreate` 首先调用 `Anti_emu()` 与 `isEmu_DIV_ID_lator()` 执行环境检测。
  2. 在真机/模拟器实测中，若命中模拟器环境，样本立即通过 `AsknoEmu()` 弹出印有红色大字 `TG88` 的英文阻断框，仅提供单一圆形红色确认按钮且无取消选项，点击后退出应用返回桌面并在后续拉起尝试中持续拒绝进入业务。
  3. 通过检测后，程序记录屏幕尺寸、读取 `Cantgo` 标记，按系统语种预置「继续安装」系统通知栏诱骗文案（`wschq…9.completeinstallnotifi_title/msg`），并在主界面加载远端 WebView（`https://dtlaxmiguptaclasses.in.net/`）承载云控诱导页面。
* **真实诱骗原话 / 界面文案**：

> **【冷启动反模拟器阻断弹窗实拍原文（`AsknoEmu()`）】**
> * `"Emulator detected. this app does not support emulator devices"`（检测到模拟器。本应用不支持模拟器设备）
>
> **【系统通知栏「继续安装」多语诱骗文案（`aksnmvsovloyugmwsdtlqnfhfrcgzqsbzucrnjqmxbsuwfmqbc31#onCreate`）】**
> * 英文：`"Continue installing"` / `"Click Here to Continue installing"`（继续安装 / 点击此处继续安装）
> * 中文：「继续安装」 / 「单击此处继续安装」
> * 土耳其语：`"kuruluma devam et"` / `"Kuruluma devam etmek için buraya tıklayın"`（继续安装 / 点击此处以继续安装）
> * 阿拉伯语：`"مواصلة التثبيت"`（继续安装）

![阶段 1 实景（本机实拍）：真机/模拟器 UTG 8 帧记录，第 1 帧与第 5 帧展示启动后立即弹出 TG88 红色标识阻断弹窗“Emulator detected. this app does not support emulator devices”，点击后退出返回桌面](../../../../assets/samples/android/34670aa23c3e_utg_storyboard.png)

#### 阶段 2：强制悬浮窗授权与「高仿设置页 / MIUI 全屏截图」双模无障碍引导

* **行为序列与强迫交互**：
  1. 入口组件请求悬浮窗权限，并在确认（`$1#onClick`）与取消（`$3#onCancel`）两处回调中均执行 `startActivityForResult(new Intent("android.settings.action.MANAGE_OVERLAY_PERMISSION", package:...), 0)`，强迫授予「显示在其他应用上层」权限。
  2. 当 `isAccessibilityServiceEnabled()==false` 时，后台服务 `zguxt…38` 与 `Bwschq…worker` 以 `NEW_TASK|CLEAR_TOP` 拉起无标题空白标签引导页 `akkggiqdxjxbsmmldxaeoahntzgxxriknrzianehbninkbjbhb20`（`android:label=" "`、`excludeFromRecents="true"`）。
  3. 该引导页采用双分支渲染：在非 MIUI 机型加载 `res/layout/activity_req_access.xml` 高仿系统「应用信息 + 无障碍开关」页（深色标题栏 `TG88`、开关图 `@drawable/toggle`、应用图标、名称 `TG88`、裸 URL 说明及底部确认按钮 `TG88`），全页任意控件均绑定同一跳转监听；在 MIUI 机型加载 `res/layout/miui_access_act.xml`，展示全屏位图（`@drawable/en_access`、`cn_access`、`ar_access`）与唯一确认按钮（无取消或跳过控件）。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍开关页与 MIUI 引导按钮文案（`activity_req_access.xml` / `miui_access_act.xml`）】**
> * 标题栏、应用名与底部按钮：`TG88`；说明区显示裸域名：`"https://dtlaxmiguptaclasses.in.net/"`
> * MIUI 引导按钮文案：`"Next"`（英文）/ 「下一个」（中文）/ `"التالي"`（阿拉伯语）

#### 阶段 3：`EXTRA_COMPONENT_NAME` 直达系统开关与后台服务拒权循环拉起

* **行为序列与强迫交互**：
  1. 点击引导页任意位置后，`akkggiqdx…b20$2#onClick`（由 `$1#onClick` 转发）依次尝试 `com.samsung.accessibility…installed_service` 伪三星意图、混淆拼接意图及原生 `android.settings.ACCESSIBILITY_SETTINGS`，携带 `EXTRA_COMPONENT_NAME` 精准定位到 `TG88` 服务条目；随后以 `setFlags(1350565888)` 启动系统设置页，并立即 `finish()` 销毁自身及将 `Trys` 归零以抹去跳转来源。
  2. 在系统无障碍服务列表中，条目名显示为 `TG88`，而 `android:description` 仅填入裸域名 `https://dtlaxmiguptaclasses.in.net/`，未提供任何功能说明。
  3. 只要 `isAccessibilityServiceEnabled()` 仍为 `false`，前台服务 `zguxtmaoafjyaszmzdqatvfgubxrvqshzrloednyyaafycyokm38$…con_#doInBackground` 与 `IntentService` `Bwschq…worker#onHandleIntent` 便结合 `Cantgo`/`Trys` 计数及通知栏持续重复拉起引导页，形成不可取消的拒权循环。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称与描述（`res/xml/accessdiecrip.xml` / `strings.xml`）】**
> * 服务名称：`TG88`（`rallyceconomick59`）
> * 服务描述：`"https://dtlaxmiguptaclasses.in.net/"`（`Descrip`，以裸 URL 替代真实功能说明）

![阶段 3 实景（系统机制参照：同序列样本 d079d95e295d 实拍）：展示系统无障碍列表页顶部叠加跨窗通知提示卡片“Update / Attention required”及后台运行授权弹窗的跨窗催权场景](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权后 `GLOBAL_ACTION` 防撤权拦截与全量远控监视

* **行为序列与强迫交互**：
  1. 一旦受害者开启无障碍开关，`ljdzmgrvnbilsycsdqoogguxwawrsdzuqzhnjqusnqmukadcdt72` 获权运行，其内部 `SW()` 方法可调用 `performGlobalAction(1/2/3/8/9)`（对应 `GLOBAL_ACTION_BACK`、`HOME`、`RECENTS` 等全局动作），用于在系统设置页或卸载界面实施强制返回、回主页等防撤权拦截。
  2. 配合清单声明的 `BIND_DEVICE_ADMIN`、`MediaProjection` 录屏、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CAMERA` 与 `RECORD_AUDIO`，实现全量端侧监视与数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与静态边界**：未加壳标准 APK（`3,791,533` 字节），清单共声明 31 项权限。Java 侧无障碍引导、循环重拉及 `GLOBAL_ACTION` 防撤权逻辑静态完整可见；主界面依托远端 WebView（`https://dtlaxmiguptaclasses.in.net/`）动态下发，部分 `onCreate` 的 `AskDraw` 弹窗逻辑在静态反编译中呈指令级回落；MIUI 引导分支正文封装于位图资源 `en_access`/`cn_access`/`ar_access`。
* **空白隐身与混杂文本**：引导 Activity `akkggiqdx…b20` 使用单空格 `android:label=" "` 并设定 `excludeFromRecents="true"`；布局 `activity_req_access.xml` 使用多空格字符串 `TextView text="                "` 辅助占位排版；`res/values/strings.xml` 保留不一致的 `app_name="System Keyboard"` 及整套由 WhatsApp 文本整体置换为 `TG88` 的设备验证、双卡 SIM 与备份字符串。
* **包名类名与无障碍能力位**：包名直接使用域名 `dtlaxmiguptaclasses.in.net`，类名采用长随机串（夹杂 `.vending.`/`.apk.`/`.id` 伪包名查询特征）并配合字符串混淆函数拼接系统设置动作；无障碍服务配置为 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围 `@00000000`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://dtlaxmiguptaclasses.in.net](https://dtlaxmiguptaclasses.in.net)（样本内置远端 WebView 载荷域名与无障碍描述 URL）
* **真实下载样本**：
  * `SpyNote` APK（SHA-256：`34670aa23c3e50240fab2f820652f3f5d6eabf7177c6d6d4bba6c39a7b11aff9`）：
    * 样本总库归档：[SpyNote_34670aa23c3e5024.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_34670aa23c3e5024.apk)
    * 原始样本文件：[SpyNote__34670aa23c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__34670aa23c.apk)
    * 本地静态审计与 UTG 目录：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyNote__34670aa23c/静态审计报告.md)
