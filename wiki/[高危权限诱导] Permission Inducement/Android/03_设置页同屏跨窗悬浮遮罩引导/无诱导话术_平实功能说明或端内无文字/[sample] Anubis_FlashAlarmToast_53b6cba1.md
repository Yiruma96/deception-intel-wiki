# [sample] Anubis 伪装 Flash Player 自禁用图标并借 Alarm 驱动云控居中 Toast 引导与假系统错误防卸载实样（`kovvkynlzyyy.dfpn.iablbixbxg` / `53b6cba1`）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装 Adobe Flash Player、后台 Alarm 定时轮询、系统设置页居中 Toast 跨窗引导与假系统错误防卸载
* **活跃时间与地区**：2019 年（`MalRadar_2014_2021` 样本池）· 面向全球多语种用户（内置 100+ 语言本地化引导词表，默认英文/俄文等）· 样本大小 `204,938` 字节（1 个未加壳 DEX `269,824` 字节）
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面显示名 `Flash Player`（使用红色 Adobe Flash `"f"` 图标，冒充 Adobe Flash Player 播放器），包名 `kovvkynlzyyy.dfpn.iablbixbxg`，入口类 `kovvkynlzyyy.dfpn.iablbixbxg.qycizhfz.lubvupaubifhedty`（`targetSdkVersion=27`）
  * **无障碍服务伪装**：服务类名 `kovvkynlzyyy.dfpn.iablbixbxg.gameaitvkv`，系统无障碍列表显示名 `Flash Player Service`（`android:description` 缺失，详情页无任何用途说明）
  * **恶意家族**：`Anubis`
  * **C2 与外连接口**：`/private/datakeylogger.php`（加密上报键盘记录 `keys.log`）、默认 WebView URL `https://comicwalker[.]at`（可由 C2 键 `urls` 覆盖）
  * **高危权限（Manifest 声明 23 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`CALL_PHONE` 及 `MediaProjection` 录屏与设备管理器（`DevicePolicyManager.isAdminActive`）
  * **SHA-256**：`53b6cba10003af1392b9f30c98699b891711ffb94be2812d184a40abfd890641`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_53b6cba10003af13.apk`（关联真机 UTG 实测目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__53b6cba100`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒 Flash Player 落地、冷启动自毁桌面图标与 Alarm 常驻轮询

* **行为序列与强迫交互**：
  1. 样本以知名播放器 `Flash Player` 名称与红色 `"f"` 图标诱装。
  2. 点击桌面图标后，启动入口 `qycizhfz.lubvupaubifhedty#onCreate` 加载空布局 `2130968580`（仅当远端开关 `b.n=true` 时才整屏替换为 WebView 加载服务端 URL，默认 `https://comicwalker[.]at`），不向用户提供任何功能说明或取消按钮，随即启动后台服务 `dokmzmwozhpobpu`。
  3. 入口末尾立即调用 `setComponentEnabledSetting(自身, DISABLED)` 使 `Flash Player` 图标从桌面消失，并调用 `a.a(this, "startAlarm", Interval)`（默认 `10000ms`）注册定时唤醒后 `finish()`。
  4. `dokmzmwozhpobpu#onHandleIntent` 获取 `WakeLock` 后进入 `TimeUnit.MILLISECONDS.sleep` 循环，每轮通过 `a.g(Context)` 检查 `getEnabledAccessibilityServiceList` 是否存在 `包名/gameaitvkv`；若未授权且设备管理器未激活（`urls` 为空时），甚至会拉起 `qycizhfz.zsgtf(start="deleteApp")` 跳转本应用的系统应用详情页 `ACTION_APPLICATION_DETAILS_SETTINGS`。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器伪装名称】**
> * `"Flash Player"`

#### 阶段 2：静默直跳系统无障碍列表与无说明开关诱导

* **行为序列与强迫交互**：
  1. 跳板 Activity `qycizhfz.vchruwbih#onCreate`（在 Manifest 中声明空标签 `android:label=""`、`excludeFromRecents=true`、`launchMode=2`）在加载无文字布局 `2130968590` 后，无条件执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 静默切入系统无障碍页面。
  2. 在系统 `Accessibility` 列表的 `DOWNLOADED APPS` 栏下，出现带有红色 `"f"` 图标的 `Flash Player Service`（状态为 `Off`）。
  3. 点开服务详情页后，界面仅显示 `Use Flash Player Service` 开关与音量键快捷方式，下方明确标注 `"No description provided."`，不向受害者披露任何权限用途。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装名称】**
> * `"Flash Player Service"`（`android:description` 缺失，详情页显示 `"No description provided."`）

![阶段 2 实景（本机实拍）：系统 Accessibility 设置页的 DOWNLOADED APPS 栏出现红色 Flash 图标的 Flash Player Service 条目（状态为 Off）](../../../../assets/samples/android/53b6cba10003_raw_frame.png)

#### 阶段 3：跨窗居中 Toast 叠加提示、统计权限故障恐吓与后台常驻追压

* **行为序列与强迫交互**：
  1. 为弥补系统无障碍列表缺失的诱导文案，导出服务 `kovvkynlzyyy.dfpn.iablbixbxg.ecw#onStartCommand` 在屏幕正中（`setGravity(16, 0, 0)`）持续弹出悬浮 Toast `"Enable access for 'Flash Player Service'"`（前缀读取自可被 C2 改写的 `SharedPreferences` 键 `StringAccessibility`），直接叠加在系统设置或后续界面之上诱导点击开启。
  2. 真机 UTG 实测记录了拒权后的追压过程：在系统全控制风险框（`Allow Flash Player Service to have full control of your device?`）点击 `Deny` 后，`+2.0s` 时立即被跳转至以 `Flash Player` 名义发起的后台常驻白名单请求弹窗（`Let app always run in background?`），再次拒绝后 `+10.5s` 时该弹窗上方叠加弹出居中 Toast `"Enable access for 'Flash Player Service'"`。
  3. 当收到 `start="statistic"` 时，应用调用 `a.c(Context, "statistic")` 按设备 Locale 弹出不可取消的 `AlertDialog`（`setCancelable(false)`），仅提供单一 `NegativeButton` `"Enable now"`，点击后经 `a$1#onClick` 强跳 `android.settings.USAGE_ACCESS_SETTINGS` 索要使用情况访问权限。
* **真实诱骗原话 / 界面文案**：

> **【跨窗居中 Toast 与使用情况访问恐吓弹窗文案】**
> * 居中 Toast 提示（`ecw#onStartCommand`）：`"Enable access for 'Flash Player Service'"`（“为 ‘Flash Player Service’ 启用访问权限”）
> * 统计权限弹窗（`a#c` 英文分支）：`Get permission` / `"The system does not work correctly, you need to enable access to the statistics '<应用名>'"` / 唯一按钮 `"Enable now"`（“获取权限 / 系统运行不正常，您需要开启对统计信息的访问权限 / 立即启用”；多语言分支按钮分别对应 `'Включить сейчас'` / `'Şimdi etkinleştir'` / `'Aktivieren Sie jetzt'` / `'Attiva ora'` / `'Activer maintenant'`）

![阶段 3 实景（本机实拍）：7 帧真机 UTG 实测序列——完整展示 Flash Player Service 无描述页、全控制风险弹窗拒权，以及跳转 Flash Player 后台常驻申请后在 +10.5s 叠加的居中 Toast Enable access for 'Flash Player Service'](../../../../assets/samples/android/53b6cba10003_utg_storyboard.png)

#### 阶段 4：全量键盘记录回传与「系统错误 495」假故障框防卸载

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `Flash Player Service`，`gameaitvkv#onServiceConnected` 立即设置 `flags=1`、`eventTypes=-1` 开启全量事件监听，`onAccessibilityEvent` 将用户在各应用界面输入的 `getText()` 内容累积写入 `keys.log`，每超 `10000` 字符即加密 POST 回传至 `/private/datakeylogger.php`（代码内包含标记串 `'SEND KEL'` / `'LOGER'`）。
  2. 若受害者试图在设置页撤销无障碍授权、关闭设备管理器或卸载应用（匹配 C2 下发的 `uninstall1/2` 或 `vkladmin` 文本），`gameaitvkv#a()` 立刻发送 `ACTION_MAIN + CATEGORY_HOME` 将用户强行踢回桌面，并拉起 `qycizhfz.zsgtf(start="blockDelete")` 弹出不可取消的 `"Sorry! / System Error 495"` 假系统故障弹窗打断卸载流程。
* **真实诱骗原话 / 界面文案**：

> **【防撤权 / 防卸载假系统故障弹窗（`zsgtf` `blockDelete` 分支）】**
> * `Sorry!` / `"System Error 495"` / 唯一按钮 `"ОК"`（“抱歉！/ 系统错误 495 / 确定”）

---

### 真实样本静态逆向与代码对抗特征

* **隐匿入口与定时循环架构**：
  * 全包类名与包名全量随机化（`kovvkynlzyyy.dfpn.iablbixbxg`、`gameaitvkv`、`qycizhfz.vchruwbih`、`dokmzmwozhpobpu`）。
  * `lubvupaubifhedty#onCreate` 自禁用桌面图标（`setComponentEnabledSetting(..., 2, 1)`）并注册 `startAlarm`（默认 `10000ms`）；`vchruwbih#onCreate` 以 `excludeFromRecents=true`、`launchMode=2`、`android:label=""` 静默跳转 `ACCESSIBILITY_SETTINGS`。
* **云控本地化词表与导出 Toast 服务**：
  * `a#b(Context)` 初始化可被 C2 覆盖的 `SharedPreferences` 文案键：`StringAccessibility`（默认 `"Enable access for"`）、`StringActivate`（默认 `"activate"`，内含 `c.h` 100+ 语言本地化数组）、`StringYes`、`uninstall1/2`、`vkladmin`、`straccessibility`、`urls`。
  * 导出服务 `ecw#onStartCommand`（`exported=true`）在包内无静态显式调用点，供远端或跨组件拉起并在系统设置页上方弹出 `Gravity=16` 居中 Toast。
  * 无障碍服务 `gameaitvkv` 声明 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听，无 `android:description`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于本地归档实样静态逆向与真机 UTG 实测分析；关联事件档案见同目录 `[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md`，样本池原始来源标识：[Zimperium z9 发现未知移动恶意软件分析](https://blog.zimperium.com/how-zimperiums-z9-detected-unknown-mobile-malware-overlooked-by-the-av-industry/)）
* **真实下载样本**：
  * 来源池：`MalRadar_2014_2021`
  * SHA-256：`53b6cba10003af1392b9f30c98699b891711ffb94be2812d184a40abfd890641`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_53b6cba10003af13.apk`
  * 本地原归档实测目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__53b6cba100.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__53b6cba100`
