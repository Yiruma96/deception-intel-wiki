# [sample] Anubis 伪装 Chrome 更新自禁图标并 1 秒循环静默跳无障碍与自点击勾选防卸载实样（`wocwvy.czyxoxmbauu.slsa` / `c7411c0d`）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装浏览器更新、无障碍自我点击授权、使用情况访问恐吓及桌面强退防卸载
* **活跃时间与地区**：2025 年（`MalwareBazaar_2022_2026` 样本池）· 针对土耳其语与英语 Android 用户（内置土耳其语/英语双语恐吓分支）· 样本大小 `268,344` 字节（单 DEX 未加壳）
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面显示名 `Chrome Güncellemesi`（土耳其语“Chrome 更新”），包名 `wocwvy.czyxoxmbauu.slsa`，入口类 `wocwvy.czyxoxmbauu.slsa.ncec.myvbo`
  * **无障碍服务伪装**：服务类名 `wocwvy.czyxoxmbauu.slsa.egxltnv`，系统无障碍列表显示名 `Android Security`（使用 Chrome 浏览器图标；`res/xml/mihaf.xml` 缺失 `android:description`，`settingsActivity` 残留 `com.example.root.myapplication.MainActivity`）
  * **恶意家族**：`Anubis`
  * **C2 与外连域名**：`e-kasimaydin[.]xyz`（路径 `/o1o/aN.php`、`/o1o/a3.php` 下发引导文案与 WebView URL）、`en[.]utrace[.]de`
  * **高危权限（Manifest 声明 23 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`RECORD_AUDIO`、`CALL_PHONE`
  * **SHA-256**：`c7411c0daff520468c3accff4318076a66034b2d14cbae08a5d3ecec2c6ce9ed`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_c7411c0daff52046.apk`（关联真机 UTG 实测目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__c7411c0daf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装浏览器更新落地、冷启动隐身与后台高频轮询

* **行为序列与强迫交互**：
  1. 样本以土耳其语 `Chrome Güncellemesi`（Chrome 更新）及 Chrome 浏览器图标诱导用户安装。
  2. 用户首次点击桌面图标启动入口 `wocwvy.czyxoxmbauu.slsa.ncec.myvbo#onCreate`（采用透明无标题主题 `Theme.Translucent.NoTitleBar`）时，应用不渲染任何自有引导页或功能界面（仅当远端开关 `b.o=true` 时才用 WebView 加载服务端 URL `b.p`），而是立即调用 `startService(jtfxlnc)` 启动后台轮询服务。
  3. 紧接着 `myvbo` 调用 `setComponentEnabledSetting(myvbo, 2, 1)` 将自身启动器组件禁用，使桌面图标瞬间消失以躲避用户查找与卸载，并调用 `startAlarm(10000)` 设置每 10 秒兜底唤醒定时器后立即 `finish()`。
  4. 当设备处于锁屏状态且 `foregroundwhile=true` 时，后台服务 `jtfxlnc` 会调用 `b.a` 弹出伪装为 Google 官方的通知栏消息诱导用户再次点击唤醒。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器与锁屏伪造更新通知文案】**
> * 桌面应用名：`"Chrome Güncellemesi"`（“Chrome 更新”）
> * 锁屏通知标题与正文：`"Google"` / `"Update Google Play Service"`（“Google / 更新 Google Play 服务”）

#### 阶段 2：1 秒周期静默直跳无障碍列表与不可取消权限恐吓

* **行为序列与强迫交互**：
  1. 后台 `IntentService` `jtfxlnc#onHandleIntent`（以及并行服务 `kldqwysgkfcrmq`）以 `TimeUnit.MILLISECONDS.sleep(1000)` 进入 1 秒一次的死循环，每轮通过 `b.g()` 查询 `getEnabledAccessibilityServiceList` 检测自身无障碍服务 `egxltnv` 是否已启用。
  2. 若未开启，循环一方面拉起 `dzudmx` 弹出 `setCancelable(false)` 的不可取消 `AlertDialog` 恐吓用户无权使用应用（仅有单一 `"ОК"` 按钮），另一方面持续拉起无界面 Activity `fymeshs#onCreate`，无任何前置说明直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 将用户强行丢入系统无障碍设置页。
  3. 在系统无障碍列表中，恶意服务以 Chrome 图标搭配英文名称 `Android Security` 伪装为系统安全组件，且因 `res/xml/mihaf.xml` 缺失 `android:description`，详情页下方显示 `"No description provided."`。
* **真实诱骗原话 / 界面文案**：

> **【不可取消恐吓弹窗与系统列表伪装文案】**
> * `dzudmx` 恐吓弹窗：`Sorry!` / `"You have no permission to use this app!"` / 唯一按钮 `"ОК"`（“抱歉！您没有使用本应用的权限！/ 确定”）
> * 系统无障碍列表伪装服务名：`"Android Security"`（“安卓安全”，详情页无说明）

![阶段 2 实景（本机实拍）：系统 Accessibility 设置页的 DOWNLOADED APPS 栏中出现挂着 Chrome 图标却自称 Android Security 的恶意无障碍服务（状态为 Off）](../../../../assets/samples/android/c7411c0daff5_raw_frame.png)

#### 阶段 3：跨窗 Toast 追压、无障碍自我勾选与使用情况访问权限胁迫

* **行为序列与强迫交互**：
  1. 真机动态 UTG 实测显示，在点击系统弹窗 `Allow Android Security to have full control of your device?` 的 `Deny` 拒权退回桌面后，`+10.5s` 时桌面正中弹出悬浮 Toast `"Enable access for 'Android Security'"` 进行跨窗催促。
  2. 静态逆向进一步证实：一旦服务获得初步回调或辅助触发，其核心服务 `egxltnv#onAccessibilityEvent` 会在 `com.android.settings` 窗口中通过 `findAccessibilityNodeInfosByText` 检索 `"Enable access for"`、`"activate"`、远端下发的 `straccessibility/straccessibility2` 及本应用名称（`Chrome Güncellemesi`），直接对匹配节点执行自动点击，代用户完成确认勾选。
  3. 与此同时，业务侧多处（`jtfxlnc`、`egxltnv` 等）调用 `b#d(ctx, "statistic")` 弹出不可取消的 `AlertDialog`，以“系统运行不正常”为由强制跳转 `android.settings.USAGE_ACCESS_SETTINGS` 索要使用情况访问权限（同类 `gps` 分支则强跳定位设置）。
* **真实诱骗原话 / 界面文案**：

> **【跨窗居中 Toast 与使用情况访问恐吓弹窗文案】**
> * 居中 Toast 提示：`"Enable access for 'Android Security'"`（“为 ‘Android Security’ 启用访问权限”）
> * 英文分支统计权限弹窗：`Get permission` / `"The system does not work correctly, you need to enable access to the statistics '<应用名>'"` / 唯一按钮 `"Enable now"`（“获取权限 / 系统运行不正常，您需要开启对统计信息的访问权限 / 立即启用”）
> * 土耳其语分支弹窗：`"Sistem düzgün çalışmıyor, istatistiklere erişim etkinleştirmeniz gerekir '<uygulama>' / Şimdi etkinleştir"`（“系统运行不正常，您需要开启对统计信息的访问 / 立即启用”）

![阶段 3 实景（本机实拍）：7 帧真机 UTG 实测序列——展现 Android Security 无描述详情页、全控制风险弹窗拒权后退回桌面，以及 +10.5s 时桌面上弹出的居中 Toast Enable access for 'Android Security'](../../../../assets/samples/android/c7411c0daff5_utg_storyboard.png)

#### 阶段 4：全量击键窃密、金融覆盖劫持与回桌面防卸载对抗

* **行为序列与强迫交互**：
  1. 获权后 `egxltnv#onServiceConnected` 设置 `eventTypes=-1`、`flags=1` 开启全量无障碍事件监听；当 `keylogger=true` 时，将文本框输入、焦点与点击内容按 `KEY1|(TEXT)|`、`KEY2|(FOCUSED)|`、`KEY3|(CLICKED)|` 格式记录至 `keys.log` 并回传 C2 `e-kasimaydin[.]xyz`。
  2. DEX 中内置 `login` / `bank` / `webview` 关键字及 `MediaProjection` 录屏、短信拦截（`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`/`WRITE_SMS`）与录音（`RECORD_AUDIO`）能力，配合 `SYSTEM_ALERT_WINDOW` 与 `PACKAGE_USAGE_STATS` 实施银行应用覆盖窃密。
  3. 若受害者试图进入 `com.android.settings` 关闭无障碍或卸载应用，一旦窗口文本命中服务端下发的 `uninstall1` / `uninstall2` 关键词，`egxltnv` 立即调用 `a()` 发送 `ACTION_MAIN + CATEGORY_HOME` 强行踢回桌面阻断操作，并向 C2 上报 `"|Attempt to remove malware 2|"` 或 `"|Attempt to remove malware 3|"`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前端诱骗话术（以强退回桌面阻断与后台静默回传为主）。

---

### 真实样本静态逆向与代码对抗特征

* **关键调用链与自隐匿机制**：
  * 启动自禁用与后台保活：`wocwvy.czyxoxmbauu.slsa.ncec.myvbo#onCreate` -> `startService(jtfxlnc)` -> `setComponentEnabledSetting(myvbo, 2, 1)` -> `startAlarm(10000)` -> `finish()`。
  * 静默跳转与循环重拉：`jtfxlnc#onHandleIntent` 每 `1000ms` 轮询 `b#g()` -> 拉起 `dzudmx#onCreate`（`AlertDialog.setCancelable(false)`）与 `fymeshs#onCreate`（`startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`）。
  * 使用情况访问恐吓弹窗：`wocwvy.czyxoxmbauu.slsa.b#d(Context, String)` 构造无取消按钮的 `AlertDialog`（仅设 `setNegativeButton("Enable now", ...)`），点击经 `b$1#onClick` 强制跳转 `USAGE_ACCESS_SETTINGS`。
* **无障碍自动化与防撤权（`res/xml/mihaf.xml` & `egxltnv`）**：
  * 配置声明 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，未限定 `packageNames`，`android:description` 为空，`settingsActivity` 为 `com.example.root.myapplication.MainActivity`。
  * `egxltnv#onAccessibilityEvent` 在 `com.android.settings` 中调用 `findAccessibilityNodeInfosByText` 实现自动点击授权，并在命中卸载关键词后执行 `egxltnv#a()` 触发 `ACTION_MAIN + CATEGORY_HOME` 退回桌面。
  * 远端 C2 `e-kasimaydin[.]xyz` 的 `/o1o/aN.php` 与 `/o1o/a3.php` 接口动态控制 `straccessibility`、`straccessibility2`、`StringActivate`、`uninstall1`、`uninstall2` 与 WebView URL `b.p`；全包无 `assets/` 目录与本地 HTML 资源。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于本地归档实样静态逆向与真机 UTG 实测分析；关联事件档案见同目录 `[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md`）
* **真实下载样本**：
  * 来源池：`MalwareBazaar_2022_2026`
  * SHA-256：`c7411c0daff520468c3accff4318076a66034b2d14cbae08a5d3ecec2c6ce9ed`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_c7411c0daff52046.apk`
  * 本地原归档实测目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__c7411c0daf.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__c7411c0daf`
