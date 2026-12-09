# [sample] Anubis 仿冒 TikTok 并以 700ms×25 次 CLEAR_TASK 轰炸式强拉无障碍与统计权限弹窗实样（`anubis.bot.myapplication` / `81446e6a`）

* **攻击类型**：高危权限诱导 · Android 银行木马仿冒 TikTok 短视频应用、俄语更新诱导页、700ms 高频清栈轰炸强拉无障碍及双权限恐吓
* **活跃时间与地区**：2019 年（`MalRadar_2014_2021` 样本池）· 重点面向俄语及英语国际用户（主诱导页直接呈现俄语更新文案，恐吓弹窗与本地化表覆盖俄语/英语及 100+ 语言）· 样本大小 `381,202` 字节（1 个未加壳主 DEX `307,596` 字节，另含 `apps.com.app.utils` socks 模块二阶段载荷）
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面显示名 `TikTok`（使用 TikTok 音符图标，直接仿冒字节跳动短视频应用），包名直接暴露工程原型名 `anubis.bot.myapplication`（`targetSdkVersion=27`）
  * **无障碍服务伪装**：服务类名 `anubis.bot.myapplication.ServiceAccessibility`，系统无障碍列表显示名 `TikTok`（`res/xml/serviceconfig.xml` 缺失 `android:description`，`settingsActivity` 残留 `com.example.root.myapplication.MainActivity`）
  * **恶意家族**：`Anubis`
  * **高危权限（Manifest 声明 23 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`CALL_PHONE` 及 `MediaProjection` 录屏能力
  * **SHA-256**：`81446e6a6f4439b9add71c175bc37cec08c3dda2ed14fe7374be865dead270d8`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_81446e6a6f4439b9.apk`（关联真机 UTG 实测目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__81446e6a6f`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 TikTok 主页俄语更新诱骗与广播定时自启

* **行为序列与强迫交互**：
  1. 样本以 `TikTok` 为桌面应用名与图标，真机实测冷启动 `MainActivity` 展示白底高仿 TikTok 品牌标识页面，以俄语警告用户“为完成更新安装需要为 TikTok 开启无障碍功能”，底部放置通栏蓝色 `"Продолжить"`（继续）按钮，页面无任何关闭、跳过或拒绝出口。
  2. 与此同时，后台通过 `ReceiverBoot`（监听 `BOOT_COMPLETED`、`QUICKBOOT_POWERON`、`USER_PRESENT`、`SCREEN_ON`、`CONNECTIVITY_CHANGE` 等）及 `ReceiverAlarm` 定时器拉起 `StartWhileGlobal` 与 `StartWhileRequest`（`IntentService`）持续驻留巡检。
* **真实诱骗原话 / 界面文案**：

> **【高仿 TikTok 启动诱导页文案（真机实拍提取）】**
> * `"Внимание!"`（“注意！”）
> * `"Для завершение установки обновления Вам нужно включить спец.возможности для TikTok."`（“为完成更新安装，您需要为 TikTok 开启无障碍功能。”）
> * 底部唯一确认按钮：`"Продолжить"`（“继续”）

![阶段 1 实景（本机实拍）：伪装 TikTok 的 MainActivity 启动页面，展示 TikTok 标志、俄语警告 Внимание! 及开启无障碍提示，底部仅设 Продолжить 按钮](../../../../assets/samples/android/81446e6a6f44_raw_frame.png)

#### 阶段 2：700ms × 25 次 `CLEAR_TASK` 轰炸强拉系统无障碍列表

* **行为序列与强迫交互**：
  1. 当用户点击 `"Продолжить"` 或后台 `StartWhileRequest#onHandleIntent` 检测到 `i.e(context)` 为 `false`（即 `getEnabledAccessibilityServiceList()` 未包含本包服务，且服务端开关 `s ∈ {1, 5, 6}` 或预置 `startRequest` 含 `Access=1`）时，立即启动采用 `Theme.NoDisplay` 隐形过渡的 `ActivityAccessibility#onCreate`。
  2. `ActivityAccessibility` 加载空过渡布局 `2130968576` 后无任何说明直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入系统无障碍列表，其中可见带有 TikTok 图标的 `TikTok` 服务处于 `Off` 状态，点入详情页显示 `"No description provided."`（`res/xml/serviceconfig.xml` 未配置 `android:description`）。
  3. 若用户未开启服务而按返回键退出设置页，`StartWhileRequest` 的 `while` 循环每 `700ms`（间隔 `500~700ms`）以 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TASK` 强行清栈重拉系统无障碍页，最多连续轰炸 `25` 次（计数器 `e <= 25`），迫使用户在反复弹回的压力下妥协。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装名称】**
> * `"TikTok"`（`android:description` 缺失，详情页显示 `"No description provided."`）

#### 阶段 3：不可取消统计/定位双权限恐吓弹窗与电池优化追压

* **行为序列与强迫交互**：
  1. 真机 UTG 实测显示，在系统无障碍全控制弹窗（`Allow TikTok to have full control of your device?`）点击 `Deny` 拒权返回后，`+2.0s` 至 `+10.5s` 持续弹窗以 `TikTok` 名义索要忽略电池优化权限（`Let app always run in background?` / `Allowing TikTok to always run in the background may reduce battery life.`）。
  2. 静态逆向证实，当 `ActivityAlert2` 收到 `start="statistic"`（或由 `ServiceCommands` 下发指令）时，会调用 `i#f(Context, "statistic")` 按系统语言构建 `setCancelable(false)` 的不可取消 `AlertDialog`（屏蔽返回键），以“系统运行不正常”话术威胁用户点击唯一按钮 `"Enable now"` / `"Включить сейчас"` 跳转 `android.settings.USAGE_ACCESS_SETTINGS` 授予 `PACKAGE_USAGE_STATS`（`gps` 分支则逼开地理定位）；此外 `StartWhileRequest` 还会检测 `PowerManager.isIgnoringBatteryOptimizations` 强跳电池优化设置。
  3. 当 `StartWhileRequest` 首次拉起 `ServiceToast#onStartCommand` 时，在屏幕正中（`Gravity.CENTER`）弹出 Toast `"Enable access for 'TikTok'"` 进行跨窗诱导。
* **真实诱骗原话 / 界面文案**：

> **【统计/定位恐吓弹窗与居中 Toast 诱导文案】**
> * 英文统计权限弹窗（`i#f`）：`Get permission` / `"The system does not work correctly, you need to enable access to the statistics 'TikTok'"` / 唯一按钮 `"Enable now"`（“获取权限 / 系统运行不正常，你需要开启对统计信息的访问权限‘TikTok’/ 立即启用”）
> * 俄语统计权限弹窗（`i#f` RU 分支）：`Получить разрешение` / `"Система не корректно работает, вам необходимо включить доступ к статистике 'TikTok'"` / 唯一按钮 `"Включить сейчас"`（“获取权限 / 系统运行不正确，你需要开启对统计信息的访问权限‘TikTok’/ 立即启用”）
> * 英文定位权限弹窗（`i#f` `gps` 分支）：`"For correct operation of the system, you need to get the coordinates, you need to enable geolocation"`（“为使系统正常运行，需要获取坐标，你需要开启地理定位”）
> * 居中 Toast（`ServiceToast`）：`"Enable access for 'TikTok'"`（“为‘TikTok’启用访问权限”）

![阶段 3 实景（本机实拍）：8 帧真机 UTG 完整行为序列——从高仿 TikTok 俄语诱导页跳转系统无障碍列表与无描述详情页，在全控制权限弹窗点击 Deny 后于 +2.0s/+10.5s 持续驻留索要 TikTok 后台常驻白名单](../../../../assets/samples/android/81446e6a6f44_utg_storyboard.png)

#### 阶段 4：获权后监听抗撤权与「系统错误 495」假故障框阻断卸载

* **行为序列与强迫交互**：
  1. 一旦无障碍服务 `ServiceAccessibility` 被激活，服务通过 `onServiceConnected` 读取由 `f` 类 100+ 语言数组注入的 `StringActivate`（默认 `activate`）、`StringPermis`（默认 `Allow`）、`StringYes`（默认 `Yes`）以及 `uninstall1/2`（如 `"uninstall ... to remove"`）等关键操作词，进入全局窗口监听状态。
  2. 当监测到受害者试图进入设置页或包安装器进行撤权/卸载（`WATCH_SETTINGS` / `WATCH_PKG_INSTALLER`）时，`ServiceAccessibility#a()` 立即发送 `ACTION_MAIN + HOME` Intent 将用户强行踢回桌面，并以 `NEW_TASK` 拉起 `ActivityAlert2(extra start="blockDelete")` 弹出不可取消的 `"Sorry! / System Error 495"` 假系统故障弹窗打断卸载操作（`deleteApp` 分支则跳转 `APPLICATION_DETAILS_SETTINGS`）。
* **真实诱骗原话 / 界面文案**：

> **【防撤权 / 防卸载假系统故障弹窗（`ActivityAlert2` `blockDelete` 分支）】**
> * `Sorry!` / `"System Error 495"` / 唯一按钮 `"ОК"`（“抱歉！/ 系统错误 495 / 确定”）

---

### 真实样本静态逆向与代码对抗特征

* **700ms 高频清栈循环与无感过渡**：
  * `anubis.bot.myapplication.StartWhileRequest#onHandleIntent` 在 `while` 循环中每 `700ms` 校验 `i.e()`，未授权时以 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TASK` 连续拉起 `ActivityAccessibility`（上限 `e <= 25` 次）。
  * `anubis.bot.myapplication.Activity.ActivityAccessibility` 使用 `Theme.NoDisplay`，全部辅助 Activity 设 `android:label=""` 隐藏最近任务名称，应用整体采用 `Theme.Translucent.NoTitleBar`。
* **多语本地化词库与双权限诱导**：
  * `f` 类内置 100+ 语言的 `[lang]` 前缀字符串数组（`f.a`、`f.b`、`f.c`、`f.e`、`f.f`），启动后按系统 Locale 写入 `SharedPreferences` 键 `StringActivate`、`StringAccessibility`、`StringPermis`、`StringYes`、`uninstall1`、`uninstall2`、`vkladmin`、`straccessibility`、`straccessibility2`。
  * `i#f(Context, String)` 与 `g#onClick` 负责不可取消的统计/定位权限弹窗及 `USAGE_ACCESS_SETTINGS` 强制跳转；`ServiceToast#onStartCommand` 拼接 `StringAccessibility + " 'TikTok'"` 弹出居中 Toast。
* **无障碍配置与残留特征（`res/xml/serviceconfig.xml`）**：
  * `anubis.bot.myapplication.ServiceAccessibility` 声明 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听，缺失 `android:description`，`settingsActivity` 仍残留 `com.example.root.myapplication.MainActivity`。
  * 另有二阶段 socks 代理模块（`apps.com.app.utils`）通过 `DexClassLoader` 从应用私有目录加载独立 APK。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于本地归档实样静态逆向与真机 UTG 实测分析；关联事件档案见同目录 `[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md`，样本池原始来源标识：[360 威胁情报中心：Anubis 银行木马仿冒国际版活动披露](https://ti.360.net/blog/articles/anubis-bank-trojan-counterfeiting-international-edition-attack-activity-disclosure/)）
* **真实下载样本**：
  * 来源池：`MalRadar_2014_2021`
  * SHA-256：`81446e6a6f4439b9add71c175bc37cec08c3dda2ed14fe7374be865dead270d8`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_81446e6a6f4439b9.apk`
  * 本地原归档实测目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__81446e6a6f.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__81446e6a6f`
