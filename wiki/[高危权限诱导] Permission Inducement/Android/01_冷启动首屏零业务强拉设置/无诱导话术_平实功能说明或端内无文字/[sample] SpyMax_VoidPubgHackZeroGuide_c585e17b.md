# [sample] SpyMax 假 PUBG 外挂「Void PubgHack」零引导页远控样本（c585e17b）

* **攻击类型**：高危权限诱导 · 假冒游戏外挂社工引流（应用内零引导页、场外导流开启无障碍与远程摄像头监控）
* **活跃时间与地区**：2022 · 英文界面在野捕获（MalwareBazaar 样本池，具体感染量与波及区域未披露）
* **涉事软件与样本**：伪装应用名称 `Void PubgHack`（冒充 `PUBG` / `com.tencent.ig` 游戏作弊外挂工具）· 包名 `package.name.suffix` · 恶意家族 **SpyMax** · 无障碍服务名 `Void PubgHack`（类名 `package.name.xfcsmhyqynpchfebulknuveqofbxhosbp10872`，无 `android:description`）· 声明权限 `28` 项（含 `BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`CAMERA`、`READ_CONTACTS`、`READ_SMS`、`RECORD_AUDIO`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`）· C2 地址 `sabanjm2.ddns.net:7771` · SHA-256 `c585e17bddd707a7fbc777cf539b6fa748f3c0eaf6a765879a22744d876b9fc4`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_c585e17bddd7_c585e17bddd707a7fbc777cf539b6fa748f3c0eaf6a765879a22744d876b9fc4.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_c585e17bddd707a7.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：运行前批量权限索取与旧版兼容提示

* **行为序列与强迫交互**：
  1. 样本以 `PUBG` 外挂工具 `Void PubgHack` 名义传播，在系统安装与首次权限审查阶段（`ReviewPermissionsAct`）一次性向用户批量索取短信、通话记录、联系人、文件与媒体、相机、麦克风、定位及电话权限，底栏仅提供 `Cancel` 与 `Continue`。
  2. 随后冷启动期间触发系统针对旧目标版本构建的兼容性警告框，提示该应用专为旧版 Android 构建可能运行异常。
* **真实诱骗原话 / 界面文案**：

> **【应用名称与系统权限批量索取页面文案】**
> * `"Void PubgHack"`（Void 版 PUBG 外挂）
> * `"Choose what to allow Void PubgHack to access"`（选择允许 Void PubgHack 访问的内容：SMS、Call logs、Contacts、Files and media、Camera、Microphone、Location、Phone）

![阶段 1 实景（本机实拍）：SpyMax 假外挂样本（c585e17bddd7）真机测试 UTG 连环截图，第 1 帧记录批量索取 8 类高敏权限，第 2 帧为旧版兼容提示弹窗，第 3–8 帧展示桌面隐藏及图标跳转无可见业务界面](../../../../assets/samples/android/c585e17bddd7_utg_storyboard.png)

#### 阶段 2：冷启动错误页掩护、隐藏图标与透明前台通知

* **行为序列与强迫交互**：
  1. 唯一 `LAUNCHER` Activity（`package.name.oxkoxccx...1094`，采用 `Theme.Translucent.NoTitleBar`）在 `onCreate` 中调用 `setComponentEnabledSetting(..., 2)` 禁用自身桌面入口组件以隐藏图标，并加载 `res/layout/webllpyzpuepg1117.xml` 全屏 `WebView`。
  2. 该 `WebView` 直接加载非 URL 字符串 `com.tencent.ig` 使其必然触发 `onReceivedError`，再调用 `gh()` 方法拼接硬编码的黑底白字空白错误页模板顶替真实界面，全程不展示任何外挂功能或无障碍引导弹窗。
  3. 后台常驻服务挂载的 `res/layout/gnvidyyaqckkc1118.xml` 为 `0×0` 像素、背景色 `#01ffffff` 的透明 `LinearLayout` `RemoteViews`，并将通知标题与正文置空（`setContentTitle(null)` / `setContentText(null)`），使状态栏仅呈空标题占位，视觉上隐蔽驻留。
* **真实诱骗原话 / 界面文案**：原文未披露面向用户的引导话术（WebView 仅以硬编码黑底白字 HTML 模板 `<html><head><style type="text/css">body{color: #fff; background-color: #000;}</style></head><body>` 填充系统错误描述）。

#### 阶段 3：场外社群导流与无描述无障碍服务开启

* **行为序列与强迫交互**：
  1. 全包静态分析确认不存在 `ACTION_ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转逻辑，也不存在任何弹窗、悬浮遮罩、GIF 或本地/远端 HTML 教学页面（`assets/` 为空，`res/raw/gmplhmgdibkialoaglp1114` 为 `0` 字节占位）。
  2. 攻击者依赖外部社群或教程驱动“想使用外挂”的用户自行进入系统「设置 → 无障碍」列表，手动开启仅显示服务名 `"Void PubgHack"` 且完全缺失 `android:description` 用途说明的无障碍服务（`static_hidden` 获权模式）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务条目名称】**
> * `"Void PubgHack"`（完全缺失 `android:description` 描述文本）

#### 阶段 4：C2 指令激活、全屏读屏窃密与 1×1 透明窗远程偷拍

* **行为序列与强迫交互**：
  1. 用户开启无障碍服务后，`xfcsmhyqynpchfebulknuveqofbxhosbp10872.onServiceConnected` 立即将监听范围设为 `eventTypes=-1`（全事件）、`flags=89`、`feedbackType=16`，且全局通配未限定目标包名。
  2. 后台常驻服务循环（`xfcsmhyqynpchfebulknuveqofbxhosbp10871$ta.doInBackground`）经 Socket 通道连接硬编码 C2 服务器 `sabanjm2.ddns.net:7771` 接收制表符分隔指令；当命中 `cmn[11]` 分支时，调用 `acc()` 读取系统 `enabled_accessibility_services` 确认已获权并将开关变量 `k` 置为 `true`。
  3. 当 `k` 为真时，`onAccessibilityEvent` 捕获 `TYPE_VIEW_CLICKED`、`TYPE_TEXT_CHANGED`、`TYPE_WINDOW_STATE_CHANGED` 等事件，经 `s()` 与 `se()` 将「当前应用名 + 界面文本 + 事件类型」持续外发至 C2，覆盖短信、聊天及输入框内容。
  4. C2 还可下发指令拉起摄像头远控服务 `wtarloxwlakgbgtnhhgxdfqyhpnhtertunmifdezflkglbcjxvjlmrrrdckvbpcgjrlotkhedhsrujnf1092`，通过 `WindowManager.addView` 挂载 `1×1` 全透明 `SurfaceView`（窗口类型 `2006`）并调用 `Camera.open()` 后台静默拍照取帧。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 结构**：APK 大小为 `37,679` 字节，内部包含 `1` 个未加壳 `classes.dex`（`44,012` 字节），无商用加壳痕迹；`AndroidManifest.xml` 声明 `28` 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA`、`RECORD_AUDIO` 与 `CALL_PHONE`。
* **随机字符串命名与空壳界面对抗**：无障碍服务类名（`package.name.xfcsmhyqynpchfebulknuveqofbxhosbp10872`）、Launcher 类名（`package.name.oxkoxccx...1094`）及 `res/values/strings.xml`（仅 `13` 条配置项，含 `czdxykqsnnousufr1104`、`dutqenukqobvkpzbyde1101`）全部采用超长随机小写字母后缀数字命名；利用非 URL 字符串 `com.tencent.ig` 触发 `WebView.onReceivedError` 掩盖空壳本质。
* **隐蔽保活与进程自启机制**：虽然未内置 `GLOBAL_ACTION_BACK`/`HOME` 强退设置页撤权对抗代码，但具备 `Boot` 广播接收器（`priority=999`）开机自启、`0×0` 透明前台通知保活、`exi()` 中调用 `Process.killProcess` 触发进程拉起，以及 `onCreate` 禁用 Launcher 组件隐藏桌面图标。
* **核心代码锚点**：
  * `package.name.oxkoxccxyloozajerukgvqgjumuxqfhwnjiiuxghguaupxvjsfzrikdyqaukhfhsesapsbjtnczbqmtwqlelgpndgkstcwza1094.onCreate`
  * `package.name.xfcsmhyqynpchfebulknuveqofbxhosbp10872.onServiceConnected` / `.onAccessibilityEvent` / `.s`
  * `package.name.xfcsmhyqynpchfebulknuveqofbxhosbp10871$ta.doInBackground`
  * `package.name.tzscqcwccfxkseexigrkkibpevvhjedrcasfodkgotlhzjsffimzcoolycyvgosxbgislziewlwrxupvcqbbseonmhhmfoazb1089.acc` / `.gh`
  * `package.name.wtarloxwlakgbgtnhhgxdfqyhpnhtertunmifdezflkglbcjxvjlmrrrdckvbpcgjrlotkhedhsrujnf1092.onStartCommand`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地实采恶意样本静态逆向与真机 UTG 实测的独立样本档案，未关联外部公开网页报告。
* **真实下载样本**：
  * 来源样本池：MalwareBazaar 在野捕获样本（`2022`）
  * 完整 SHA-256：`c585e17bddd707a7fbc777cf539b6fa748f3c0eaf6a765879a22744d876b9fc4`
  * 本地归档路径：
    * [SpyMax_c585e17bddd707a7.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_c585e17bddd707a7.apk)（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_c585e17bddd707a7.apk`）
    * [SpyMax_c585e17bddd7_c585e17bddd707a7fbc777cf539b6fa748f3c0eaf6a765879a22744d876b9fc4.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_c585e17bddd7_c585e17bddd707a7fbc777cf539b6fa748f3c0eaf6a765879a22744d876b9fc4.zip)（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_c585e17bddd7_c585e17bddd707a7fbc777cf539b6fa748f3c0eaf6a765879a22744d876b9fc4.zip`）
    * [SpyMax__c585e17bdd 静态审计与 UTG 实测目录](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__c585e17bdd)
