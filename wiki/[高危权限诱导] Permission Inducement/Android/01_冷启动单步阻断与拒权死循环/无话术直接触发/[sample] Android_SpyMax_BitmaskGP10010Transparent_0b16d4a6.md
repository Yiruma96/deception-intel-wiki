# [sample] Android_SpyMax_BitmaskGP10010Transparent_0b16d4a6（SpyMax 透明入口位掩码远控：@string/gp="10010" 驱动无界面死循环直跳无障碍与设备管理器并静默安装内嵌 APK）

* **攻击类型**：高危权限诱导 · Android 无障碍服务与设备管理器双重滥用（透明空壳入口 + 位掩码驱动拒权返回死循环重跳 + 静默投递二阶段内嵌 APK）
* **活跃时间与地区**：2020 年在野样本（源自 Lookout 2020 年商业监控软件报告与 MalRadar 数据集，本机深度取证日期 2026-12-07）· 具体受害地区与感染量未在单包档案中披露
* **涉事软件与样本**：伪装桌面名与无障碍列表显示名 `media player`（后台服务名 `service player`，包名 `cmf0.c3b5bm90zq.patch`，其中 `cmf0.c3b5bm90zq` 为 `rat.synote` 的 Base64 编码，`targetSdk=22`）；恶意家族 `SpyMax`（`SpyNote / SpyMax` 家族）；签名证书使用泄露的 AOSP 测试证书（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`）；无障碍服务类 `cmf0.c3b5bm90zq.patch.C1`、透明启动入口 `C7`、设备管理器组件 `C2`、悬浮偷拍服务 `C5`、远程聊天窗口 `C6`；内嵌二阶段载荷 `res/raw/google.apk`（`assets/` 目录亦含 `google.apk`）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SYSTEM_ALERT_WINDOW`（清单实测声明 35 项 / 报告统计 51 项）；SHA-256 `0b16d4a647349dc1b67186b73b1f0f5937ccfc4c120f47ad37ec2ec80ca787d7`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_0b16d4a647349dc1.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：媒体播放器伪装与透明无界面冷启动

* **行为序列与强迫交互**：
  1. 恶意应用将桌面图标名与无障碍服务名伪装为常见工具名称 `media player`，并使用泄露的 AOSP 官方测试密钥签名，试图降低用户与安全检测对未知应用的警惕。
  2. 因 `targetSdkVersion=22`，真机冷启动时首先触发系统权限复核页（`ReviewPermissionsAct`），将相机、文件与媒体、通话记录、联系人、麦克风、短信、电话与位置共 8 组高危权限默认置为开启态，诱导用户点击 `Continue` 放行。
  3. 用户点击桌面图标启动入口 Activity `cmf0.c3b5bm90zq.patch.C7` 后，由于其清单声明了 `Theme.Translucent.NoTitleBar` 与 `excludeFromRecents=true` 且代码不调用 `setContentView`，屏幕不会渲染任何可见应用界面（用户仅感知“点了图标什么都没发生”），进程随即在 `onCreate()` 与 `onResume()` 中调用 `c() → b()` 启动后台线程 `C7$1.run` 解析位掩码配置 `@string/gp="10010"`。
* **真实诱骗原话 / 界面文案**：

> **【工具伪装与内部配置命名（`res/values/strings.xml`）】**
> * `"media player"`（媒体播放器——`app_name` 桌面图标及系统授权页显示名）
> * `"service player"`（播放器服务——`@string/s`，后台服务 `C11`/`C5`/`C15` 共用显示名）

#### 阶段 2：位掩码驱动「空说明」设备管理器强迫激活

* **行为序列与强迫交互**：
  1. 后台线程 `C7$1.run` 读取位掩码 `@string/gp="10010"`，检测到第 3 位 `gp.charAt(3)=='1'` 且设备管理员尚未激活时，立即通过 `startActivityForResult(intent, 100)` 拉起系统设备管理器激活页（`android.app.action.ADD_DEVICE_ADMIN`）。
  2. 系统页面叠加旧版 Android 兼容性警告对话框后，呈现 `media player` 请求的 8 项高危控制权限（包括擦除全部数据 `Erase all data`、更改锁屏 `Change the screen lock`、设置密码规则 `Set password rules`、监控解锁尝试 `Monitor screen unlock attempts`、锁屏 `Lock the screen`、设置密码过期 `Set screen lock password expiration`、要求存储加密 `Set storage encryption` 与禁用相机 `Disable cameras`）。
  3. 攻击者刻意将 `android.app.extra.ADD_EXPLANATION` 硬编码为空字符串 `""`，导致激活页中不显示任何申请理由，且应用内不提供取消或替代路径。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器空说明构造（`C7$1.run`）】**
> * `android.app.extra.ADD_EXPLANATION = ""`（显式置空说明字段，使设备管理器激活页面不展示任何风险或用途解释）

#### 阶段 3：零说明直跳系统无障碍设置与拒权返回死循环

* **行为序列与强迫交互**：
  1. 当位掩码第 1 位 `gp.charAt(1)=='1'` 且无障碍服务启用标志 `C11.j` 为 `false` 时，`C7$1.run` 在无任何应用内弹窗、无本地 HTML 教学、无悬浮遮罩的情况下，直接调用 `startActivity(Intent("android.settings.ACCESSIBILITY_SETTINGS").setFlags(0x10000000))` 裸跳系统「无障碍」服务列表。
  2. 无障碍服务 `cmf0.c3b5bm90zq.patch.C1` 刻意省略 `android:label` 与 `android:description`，在系统列表中仅回退显示应用名 `media player` 且无副标题用途说明，诱导用户在缺乏知情同意的条件下手动打开开关。
  3. 若用户未授权即从系统设置页按返回键离开，透明入口 `C7` 自身无界面且不调用 `finish()`，回到 `C7.onResume()` 时会再次无条件执行 `c() → b() → C7$1.run`，形成“返回即重跳无障碍设置页”的死循环阻断，直至用户开启服务或强制结束进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内引导文案（全包不存在 `AlertDialog`、`WebView` 或 HTML 教学页，属零解释静默强跳）。

![阶段 3 实景（本机实拍）：SHA-256 前缀 0b16d4a64734 真机 UTG 8 帧全链路实采，展示 media player 在权限复核页索要全部 8 组敏感权限、弹出兼容性弹窗并跳转空说明的 Activate device admin app 设备管理器激活页，返回桌面后继续静态探测组件并驻留后台通知栏](../../../../assets/samples/android/0b16d4a64734_utg_storyboard.png)

#### 阶段 4：自禁用图标隐藏与静默投放内嵌二阶段载荷

* **行为序列与强迫交互**：
  1. 一旦用户在系统设置中开启无障碍服务，系统回调 `C1#onServiceConnected()`，木马立即配置 `eventTypes=-1`、`flags=89` 全量监听屏幕事件并将静态标志 `C11.j` 置为 `true`。
  2. 随后 `C7$1.run` 检测位掩码第 0 位 `gp.charAt(0)=='1'`，调用 `C7.a()` 通过 `PackageManager.setComponentEnabledSetting(C7, 2, 1)` 禁用自身桌面启动组件以隐藏应用图标，配合已激活的设备管理器（`C2`）阻止用户排查与卸载。
  3. 紧接着，`C7$2.run` 将内嵌在 `res/raw/google.apk` 的二阶段恶意载荷复制至 `/sdcard/<MER>/base.apk`，并通过系统安装器 `ACTION_VIEW` 或 `su pm install -r` 静默/半静默投放安装；同时 `C5` 通过 `WindowManager.addView` 创建 `1×1` 像素 `TYPE_SYSTEM_OVERLAY(2006)` `SurfaceView` 进行隐蔽相机偷拍预览，并内置 `res/layout/chat.xml`（`C6`）远程聊天会话窗。
* **真实诱骗原话 / 界面文案**：

> **【远控聊天窗界面文案（`res/layout/chat.xml`）】**
> * `"Write a message"`（输入消息——远程控制会话窗口输入框提示文案，非无障碍引导提示）

---

### 真实样本静态逆向与代码对抗特征

* **容器与明文可读性**：未加壳标准 APK，体积 `790,838` 字节，仅含 1 个未加密 DEX 文件（`601,196` 字节），无商用加壳特征；`AndroidManifest.xml` 实测声明 35 项权限（原归档统计含衍生权限共 51 项），明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SYSTEM_ALERT_WINDOW`。
* **家族血缘与类/资源名混淆**：
  * 包名 `cmf0.c3b5bm90zq.patch` 中的 `cmf0.c3b5bm90zq` 为字符串 `rat.synote` 的 Base64 编码，直接印证 `SpyNote / SpyMax` 家族构建器血缘。
  * 全部类名与字符串资源名压缩混淆为 `C1~C15`、`a/b/c`、`gp`/`MER`/`s`。
* **核心位掩码驱动逻辑（`res/values/strings.xml`）**：
  * `@string/gp = "10010"`（资源 ID `0x7f0c0021`）由 `C7.c`、`C7$1.run` 与 `C1.b` 逐位解析：`charAt(0)=='1'` 控制禁用启动组件隐藏桌面图标，`charAt(1)=='1'` 控制裸跳 `ACTION_ACCESSIBILITY_SETTINGS`，`charAt(2)` 控制文本监听，`charAt(3)=='1'` 控制拉起 `ACTION_ADD_DEVICE_ADMIN`，`charAt(4)` 控制 root 截屏。
  * `@string/MER = ".."`（资源 ID `0x7f0c0000`）作为未配置目标包名时的占位符，此时直接触发复制并安装 `res/raw/google.apk` 至 `/sdcard/<MER>/base.apk`。
* **关键代码锚点**：
  * 透明入口与循环控制：`cmf0.c3b5bm90zq.patch.C7#onCreate`、`#onResume`、`#c`、`#b`、`#a`
  * 位掩码分发与强跳：`cmf0.c3b5bm90zq.patch.C7$1#run`
  * 无障碍全事件监听：`cmf0.c3b5bm90zq.patch.C1#onServiceConnected`
  * 二阶段载荷投放：`cmf0.c3b5bm90zq.patch.C7$2#run`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Commercial Surveillanceware Operators Latest to Take Advantage of COVID-19 (Lookout)](https://blog.lookout.com/commercial-surveillanceware-operators-latest-to-take-advantage-of-covid-19)
* **真实下载样本**：
  * `SpyMax` APK（SHA-256：`0b16d4a647349dc1b67186b73b1f0f5937ccfc4c120f47ad37ec2ec80ca787d7`）：
    * 样本总库归档：[SpyMax_0b16d4a647349dc1.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_0b16d4a647349dc1.apk)
    * 原始样本文件：[SpyMax__0b16d4a647.apk](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__0b16d4a647.apk)
    * 本地静态审计与 UTG 目录：[静态审计报告.md](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__0b16d4a647/静态审计报告.md)
    * 关联主事件档案：[SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/[事件]%20SpyMax衍生木马Craxs%20Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md)
