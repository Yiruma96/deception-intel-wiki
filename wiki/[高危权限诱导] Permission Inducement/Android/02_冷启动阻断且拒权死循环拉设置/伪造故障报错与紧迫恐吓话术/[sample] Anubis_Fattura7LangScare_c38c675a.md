# [sample] Anubis 伪装 Fattura 电子发票自藏图标并 1 秒循环弹出 7 语故障恐吓与伪 Play Protect 弹窗实样（`wocwvy.czyxoxmbauu.slsa` / `c38c675a`）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装电子发票、7 国语言系统故障恐吓、伪造 Google Play Protect 拆盾与无障碍服务强迫授权
* **活跃时间与地区**：2020 年（`MalRadar_2014_2021` 样本池）· 针对意大利等欧洲多语种用户（内置 RU/US/TR/DE/IT/FR/UA 七国语言恐吓分支，桌面图标及无障碍服务挂用意大利电力公司 Enel 标识与 `Fattura` 发票主题）· 样本大小 `575,236` 字节（1 个未加壳 DEX `278,312` 字节）
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面显示名 `Fattura`（意大利语“发票”），图标使用意大利能源企业 `enel` 标识，包名 `wocwvy.czyxoxmbauu.slsa`，入口类 `wocwvy.czyxoxmbauu.slsa.ncec.myvbo`（`targetSdkVersion=27`）
  * **无障碍服务伪装**：服务类名 `wocwvy.czyxoxmbauu.slsa.egxltnv`，系统无障碍列表显示名 `Android Security`（`res/xml/mihaf.xml` 缺失 `android:description`，`settingsActivity` 残留 `com.example.root.myapplication.MainActivity`）
  * **恶意家族**：`Anubis`
  * **高危权限（Manifest 声明 23 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`CALL_PHONE`、设备管理器激活（`oyqwzkyy.a.b`）及 `MediaProjection` 录屏能力
  * **SHA-256**：`c38c675a4342052a18e969e839cce797fef842b9d53032882966a3731ced0a70`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_c38c675a4342052a.apk`（关联真机 UTG 实测目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__c38c675a43`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：电子发票主题伪装落地、冷启动图标自毁与双线程后台循环

* **行为序列与强迫交互**：
  1. 样本以意大利语发票主题 `Fattura` 与 `enel` 图标伪装为电费电子发票应用诱骗安装。
  2. 用户点击桌面图标启动唯一入口 `wocwvy.czyxoxmbauu.slsa.ncec.myvbo#onCreate` 后，应用不渲染任何发票业务界面（仅当远端开关 `b.o` 为真且 `SDK>=19` 时用 WebView 加载远端 URL `this.b.p`），立即启动双路并行后台服务 `jtfxlnc` 与 `kldqwysgkfcrmq`。
  3. `myvbo#onCreate` 随即执行 `setComponentEnabledSetting(new ComponentName(this, myvbo.class), 2, 1)` 自禁用启动器图标并调用 `finish()`，使桌面图标用完即失、用户无法再次定位或常规清理。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装名称与锁屏伪造 Google 更新通知】**
> * 桌面应用名：`"Fattura"`（“发票”）
> * 锁屏通知标题与正文（由 `jtfxlnc`、`brtltydqhiuqbb`、`jkeggfql` 发出）：`"Google"` / `"Update Google Play Service"`（“Google / 更新 Google Play 服务”）

#### 阶段 2：1 秒→500ms 高频强拉系统无障碍列表与匿名安全身份冒充

* **行为序列与强迫交互**：
  1. `jtfxlnc#onHandleIntent` 与 `kldqwysgkfcrmq#onHandleIntent` 在 `while` 死循环中每 `1000ms` 调用 `b.g()` 检查 `getEnabledAccessibilityServiceList` 是否已包含 `egxltnv`；当配置 `t ∈ {1, 5, 6}` 或 `startRequest` 含 `Access=1` 时，立即拉起无布局、声明 `excludeFromRecents` 与空标签 `label=""` 的跳板 Activity `fymeshs`。
  2. `fymeshs#onCreate` 以 `NEW_TASK | CLEAR_TOP` 压栈直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 将用户强行甩入系统无障碍列表，不提供任何前置解释页或取消按钮。
  3. 在系统 `Accessibility` 设置列表中，原本的 `Fattura` 发票应用摇身一变以 `enel` 图标显示为 `"Android Security"`，详情页中 `No description provided.` 留白隐藏用途；若用户拒权或按返回键退出设置页，后台循环会将重跳间隔进一步缩短为 `700ms` / `500ms`（计数到 25 后归 `-1` 无限持续）反复弹回。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装名称】**
> * `"Android Security"`（“安卓安全”，`android:description` 缺失，详情页显示 `"No description provided."`）

![阶段 2 实景（本机实拍）：系统 Accessibility 设置列表 DOWNLOADED APPS 栏出现挂着 enel 图标却伪称为 Android Security 的服务项（状态为 Off）](../../../../assets/samples/android/c38c675a4342_raw_frame.png)

#### 阶段 3：7 语系统故障恐吓、伪造 Play Protect 拆盾与跨窗后台常驻追压

* **行为序列与强迫交互**：
  1. 在强拉无障碍的同时，后台循环调用 `wocwvy.czyxoxmbauu.slsa.b#d(Context, String)` 按设备系统语言（覆盖 RU/US/TR/DE/IT/FR/UA 七国语言）弹出 `setCancelable(false)` 的不可取消 `AlertDialog`，以系统故障为由胁迫用户点击唯一按钮 `"Enable now"` 跳转 `USAGE_ACCESS_SETTINGS`（使用情况访问）或 `LOCATION_SOURCE_SETTINGS`（定位服务），或通过 `dzudmx` 弹出无权使用恐吓弹窗。
  2. 此外，样本通过 `ovyvpsbxxrtayd#onCreate` 弹出标题伪造为 `Google Play Protect` 的不可取消 `AlertDialog`（正文与按钮取自 C2 下发的 `textPlayProtect` / `buttonPlayProtect`），诱骗或配合关闭谷歌官方防护机制并向 C2 回传 `"Request to disable <Google Play Protect>!"`；同时在 `API >= 23` 下连环跳出电池优化白名单申请（`Let app always run in background?` -> `Allowing Fattura to always run in the background may reduce battery life.`）及设备管理器激活页 `oyqwzkyy.a.b`。
  3. 真机动态 UTG 实测亦捕获到：在拒权退回的 `+10.5s` 时，电池优化弹窗上方再次叠现居中 Toast `"Enable access for 'Android Security'"` 进行跨窗提醒。
* **真实诱骗原话 / 界面文案**：

> **【7 语系统故障恐吓、伪 Play Protect 与跨窗 Toast 文案】**
> * 统计权限弹窗（`b#d` 英文分支）：`Get permission` / `"The system does not work correctly, you need to enable access to the statistics '<app name>'"` / 唯一按钮 `"Enable now"`（“获取权限 / 系统运行不正常，您需要开启对统计信息的访问权限 / 立即启用”；俄语/意语标题分别对应 `"Получить разрешение"` / `"Ottenere il permesso"`）
> * 定位权限弹窗（`b#d` `gps` 分支）：`Geolocation` / `"For correct operation of the system, you need to get the coordinates, you need to enable geolocation"` / `"Enable now"`（“地理定位 / 为使系统正常运行，需要获取坐标，您需要开启定位 / 立即启用”）
> * 恐吓拒权弹窗（`dzudmx`）：`Sorry!` / `"You have no permission to use this app!"` / `"ОК"`（“抱歉！您没有使用此应用的权限！/ 确定”）
> * 伪官方拆盾弹窗（`ovyvpsbxxrtayd`）：标题 `"Google Play Protect"`，C2 上报串 `"Request to disable <Google Play Protect>!"`
> * 跨窗居中 Toast（真机实拍提取）：`"Enable access for 'Android Security'"`（“为 ‘Android Security’ 启用访问权限”）

![阶段 3 实景（本机实拍）：7 帧真机 UTG 实测序列——展示挂 enel 图标的 Android Security 无描述页、全控制风险弹窗拒权，以及跳转以 Fattura 名义索要后台常驻时在 +10.5s 叠加的居中 Toast Enable access for 'Android Security'](../../../../assets/samples/android/c38c675a4342_utg_storyboard.png)

#### 阶段 4：获权后全窗口与视图 ID 窃听及设置/卸载页对抗

* **行为序列与强迫交互**：
  1. 用户开启 `Android Security` 后，`egxltnv#onServiceConnected` 与 `onAccessibilityEvent` 立即激活，借助 `canRetrieveWindowContent=true` 与 `flagReportViewIds` 持续读取所有应用窗口内容与控件 ID，由远端 C2 指令驱动自动点击、输入、短信窃取、录音及银行覆盖层劫持。
  2. 服务内建 `WATCH_SETTINGS` 与 `WATCH_PKG_INSTALLER` 监视逻辑，持续监控系统无障碍设置页与包安装器窗口，阻止用户撤权或卸载恶意包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **冷启动自隐匿与双循环重跳链**：
  * `wocwvy.czyxoxmbauu.slsa.ncec.myvbo#onCreate` -> 启动 `jtfxlnc` & `kldqwysgkfcrmq` -> `setComponentEnabledSetting(myvbo, 2, 1)` 自禁用桌面图标 -> `finish()`。
  * `jtfxlnc#onHandleIntent` / `kldqwysgkfcrmq#onHandleIntent` -> 每 `1000ms` 校验 `b#g()` -> 触发 `fymeshs#onCreate`（声明 `excludeFromRecents`、无布局、空 `label`、`@drawable/im`）以 `NEW_TASK | CLEAR_TOP` 压栈跳转 `android.settings.ACCESSIBILITY_SETTINGS`，未授权时缩短间隔至 `700ms` / `500ms`（计数 25 后置 `-1` 无限循环）。
* **多语恐吓与伪 Play Protect 弹窗**：
  * `wocwvy.czyxoxmbauu.slsa.b#d(Context, String)` 按系统 Locale 切换 RU/US/TR/DE/IT/FR/UA 七语分支，构造 `setCancelable(false)` 且仅有唯一 `setNegativeButton("Enable now", ...)` 的弹窗，经 `b$1#onClick` 跳转 `USAGE_ACCESS_SETTINGS` 或 `LOCATION_SOURCE_SETTINGS`。
  * `wocwvy.czyxoxmbauu.slsa.ncec.ovyvpsbxxrtayd#onCreate` 硬编码 `setTitle("Google Play Protect")`，正文与按钮由 C2 下发（`textPlayProtect`、`buttonPlayProtect`）。
* **无障碍配置（`res/xml/mihaf.xml`）**：
  * 绑定 `wocwvy.czyxoxmbauu.slsa.egxltnv`，声明 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`flagReportViewIds`，未限定 `packageNames`、无 `android:description`，`settingsActivity` 残留 `com.example.root.myapplication.MainActivity`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于本地归档实样静态逆向与真机 UTG 实测分析；关联事件档案见同目录 `[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md`，样本池原始来源标识：[安全客：Anubis 银行木马分析](https://www.anquanke.com/post/id/199543)）
* **真实下载样本**：
  * 来源池：`MalRadar_2014_2021`
  * SHA-256：`c38c675a4342052a18e969e839cce797fef842b9d53032882966a3731ced0a70`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_c38c675a4342052a.apk`
  * 本地原归档实测目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__c38c675a43.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__c38c675a43`
