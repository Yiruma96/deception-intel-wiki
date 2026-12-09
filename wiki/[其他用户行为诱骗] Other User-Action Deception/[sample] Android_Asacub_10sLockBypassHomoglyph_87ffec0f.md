# [sample] Android_Asacub_10sLockBypassHomoglyph_87ffec0f（俄罗斯银行木马 Asacub 样本 CМС - Пoслание：西里尔与拉丁同形字混排及每 10.47 秒越锁屏强弹伪故障窗）

* **攻击类型**：Android 银行木马无障碍强迫授权与短信/网银劫持 · 桌面图标自禁用隐身、越锁屏透明弹窗死循环、西里尔/拉丁同形字对抗及获权后防撤权压制
* **活跃时间与地区**：2018 年在野样本（`MalRadar_2014_2021`） · 主要面向俄语区移动银行用户（Kaspersky Securelist 披露 `Asacub` 家族演进活动）；单样本未披露独立感染量与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`CМС - Пoслание`（包名 `ru.tent.paralyzed`，`targetSdk=25`，`minSdk=16`，体积 `139,860` 字节，单 `classes.dex` 明文无加壳、无本地 HTML）
  * **签名证书**：`META-INF/CERT.RSA`，随机化字段自签名证书（Subject：`Common Name: Wtmosy, Organizational Unit: Qeufe, Organization: Xuxw, Locality: Qjzev, State/Province: Sjm, Country: Bqxbi`；SHA-256：`C4135445D62FA63A37C48FD553F8236B55CF86903FBB1F2D34F6D06B87696981`）
  * **无障碍服务组件**：`ru.tent.paralyzed.CabinetViable`（系统无障碍列表显示名称 `"Cистeмноe приложeниe"`，配置文件 `res/xml/iwrrcpapl.xml` 完全省略 `android:description`；`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听未限定包名）
  * **恶意家族**：`Asacub`
  * **远程 C2 接口（已去活）**：`hxxp://wedonairin[.]com/dfz9ix6x1oo2a56imb/index[.]php`（下发目标应用包名与控件 ID 黑名单，存入 `SharedPreferences` 键 `Packet` / `58aaffd78d9`）
  * **高危权限与能力**：Manifest 共声明 `12` 项权限——`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`READ_PHONE_STATE`、`INTERNET`、`RECEIVE_BOOT_COMPLETED`、`WAKE_LOCK`、`com.android.alarm.permission.SET_ALARM`
  * **SHA-256**：`87ffec0fe0e7a83e6433694d7f24cfde2f70fc45800aa2acb8e816ceba428951`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Asacub_87ffec0fe0e7a83e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿短信通知应用冷启动与桌面图标即时自禁用

* **行为序列与强迫交互**：
  1. 样本以俄语消息工具名义伪装为 `"CМС - Пoслание"`（“短信 - 消息”），借助恶意短信或社交链接诱导受害者安装。
  2. 用户首次点击桌面图标启动 `LAUNCHER` Activity `ru.tent.paralyzed.DineConventional`（属性 `android:noHistory="true"`）后，`onCreate()` 立即调用 `DineConventional.a()`，执行 `setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, 1)` 将自身桌面图标禁用并 `finish()`。用户仅看到闪退且图标瞬间消失，难以在桌面找到入口进行卸载或取证。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名称（含西里尔/拉丁同形字符）】**
> * `"CМС - Пoслание"`（俄语直译：“短信 - 消息”；其中 `C`/`o` 混排拉丁与西里尔同形字母）

#### 阶段 2：后台每 10.47 秒越锁屏拉起透明 Activity 强弹“系统故障”窗

* **行为序列与强迫交互**：
  1. 桌面入口关闭后，Application 类 `ru.tent.paralyzed.Correction` 在 `onCreate()` 中启动 `HandlerThread`，定时任务 `Correction$3.run()` 检测无障碍服务尚未连接（`b.a == false`）时，以每 `10470ms`（10.47 秒）的固定周期通过标志位 `0x70000000` 拉起透明引导页 `ru.tent.paralyzed.Invasion`。
  2. `Invasion` 在清单中声明 `android:showWhenLocked="true"` 与 `android:turnScreenOn="true"`，并在 `onCreate()` 中调用 `requestDismissKeyguard` 与播放闹钟铃声唤醒屏幕，直接穿透锁屏弹出一个 `setCancelable(false)` 的原生 `AlertDialog`：无取消、无跳过、无关闭按钮，仅提供唯一正向按钮。
* **真实诱骗原话 / 界面文案**：

> **【越锁屏不可取消“系统故障”弹窗全文（硬编码于 `Invasion.a()`，混排西里尔/拉丁同形字符）】**
> * 弹窗标题：`"Сиcтeмнaя нeполадкa"`（“系统故障”）
> * 弹窗正文：
>   `"Для устраннeния прoблемы Вам нeoбхoдимo включить 'Cистeмноe приложeниe'\n1.Для этогo пeрейдите нa страницу нaстроeк\n2.Выбeритe из cпиcкa 'Cистeмноe приложeниe'\n3.Включитe егo."`
>   （“为了消除该问题，您必须启用‘系统应用程序’：1. 为此请转到设置页面；2. 从列表中选择‘系统应用程序’；3. 将其启用。”）
> * 唯一按钮：`"Пeрeйти к нaстрoйкам"`（“前往设置”）

#### 阶段 3：直跳系统无障碍设置与 10.47 秒拒权反馈死循环

* **行为序列与强迫交互**：
  1. 用户点击唯一按钮 `"Пeрeйти к нaстрoйкам"` 后，`Invasion$1.onClick` 调用 `Invasion.b()`，直接构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")` 配合 `FLAG_ACTIVITY_NEW_TASK` 跳转系统无障碍服务列表并销毁自身。
  2. 系统列表中，该服务以高仿系统组件名 `"Cистeмноe приложeниe"`（“系统应用程序”）呈现，且 `res/xml/iwrrcpapl.xml` 刻意省略 `android:description`，详情页不显示任何真实用途说明。
  3. 与此同时，`Correction$1.run` 每 `1000ms` 轮询读取 `Settings.Secure.enabled_accessibility_services` 判断是否包含 `ru.tent.paralyzed`；一旦用户按返回键或拒绝开启，标志 `b.b` 即被置位并在约 `10.47` 秒后再度强弹同一锁屏故障弹窗（开机广播 `FolkNeglect` 亦每分钟通过 `AlarmManager` 唤醒循环），形成无限施压闭环。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装服务名称（混排西里尔/拉丁同形字符，`android:description` 留空）】**
> * `"Cистeмноe приложeниe"`（“系统应用程序”）

#### 阶段 4：获权后自动防撤权压制、抢占默认短信应用与网银劫持

* **行为序列与强迫交互**：
  1. 用户在系统设置开启 `"Cистeмноe приложeниe"` 后，`CabinetViable.onServiceConnected()` 置位 `b.a = true` 停止弹窗循环，并立即启动核心服务 `ru.tent.paralyzed.MountainPreoccupation`。
  2. 随后 `b.a()` 立即发起 `ACTION_CHANGE_DEFAULT` 抢占设备默认短信应用，配合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_CONTACTS` 与 `CALL_PHONE` 权限拦截和转发银行短信 OTP 与通话信息。
  3. 同时，`CabinetViable.onAccessibilityEvent()` 持续监听全部窗口内容与状态变化，当窗口包名/节点命中云控接口 `hxxp://wedonairin[.]com/dfz9ix6x1oo2a56imb/index[.]php` 下发的黑名单时，自动调用 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）及 `findAccessibilityNodeInfosByViewId()` + `performAction(16)` 自动点击，既可阻断用户进入设置页撤销授权，也可配合网银窃密动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层或短信钓鱼文本（本样本 APK 内无本地 HTML 资产，依赖 C2 下发目标配置）。

---

### 真实样本静态逆向与代码对抗特征

* **跨字符集同形字混排对抗（Homoglyph Obfuscation）**：
  * 桌面名称 `CМС - Пoслание`、服务名称 `Cистeмноe приложeниe` 与弹窗文案 `Сиcтeмнaя нeполадкa`、`Пeрeйти к нaстрoйкам` 中交替混用外观一致的西里尔字母与拉丁字母（如 `C`/`c`、`e`、`o`、`a`、`M`），规避基于纯西里尔字符串匹配的关键词检测规则。
* **全明文 DEX 诱导链路与关键代码锚点**：
  * `ru.tent.paralyzed.DineConventional#onCreate` / `#a`：冷启动调用 `setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, 1)` 隐藏桌面图标。
  * `ru.tent.paralyzed.Correction#onCreate` / `Correction$3#run` / `Correction$1#run`：1000ms 轮询 `enabled_accessibility_services`，未授权则每 `10470ms` 投递 `Invasion`。
  * `ru.tent.paralyzed.Invasion#onCreate` / `#a` / `#b`：`Theme.Translucent.NoTitleBar` + `showWhenLocked="true"` + `turnScreenOn="true"` + `requestDismissKeyguard` + 闹钟铃声提醒；`AlertDialog.Builder.setCancelable(false)` 构建单按钮弹窗，跳转 `android.settings.ACCESSIBILITY_SETTINGS`。
  * `res/xml/iwrrcpapl.xml`：`canRetrieveWindowContent="true"`，无 `android:description`，未限制监听包名。
  * `ru.tent.paralyzed.CabinetViable#onAccessibilityEvent`：执行 `performGlobalAction(1)` 与 `findAccessibilityNodeInfosByViewId` / `performAction(16)`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The rise of mobile banker Asacub (Kaspersky Securelist)](https://securelist.com/the-rise-of-mobile-banker-asacub/87591/)
* **真实下载样本**：
  * **来源池**：`MalRadar_2014_2021` / `Pool03_StaticOnly`
  * **SHA-256**：`87ffec0fe0e7a83e6433694d7f24cfde2f70fc45800aa2acb8e816ceba428951`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Asacub_87ffec0fe0e7a83e.apk`
  * **本地历史归档样本与静态审计路径**：[Asacub__87ffec0fe0.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__87ffec0fe0.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Asacub__87ffec0fe0/静态审计报告.md)
