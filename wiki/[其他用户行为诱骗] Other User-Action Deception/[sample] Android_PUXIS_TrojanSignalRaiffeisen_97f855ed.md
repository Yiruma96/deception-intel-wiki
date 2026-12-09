# [sample] PUXIS 二次打包 Signal 伪装奥地利 Raiffeisen 银行安全组件的无障碍 USSD 劫持样本分析

* **攻击类型**：Android 开源应用二次打包仿冒银行安全组件（假系统悬浮框强迫交互 + 空壳无障碍 USSD 劫持木马）
* **活跃时间与地区**：2016 年样本（来源池 `MalRadar_2014_2021` / `Pool02_UTG_NoA11y`）；面向奥地利银行业用户（仿冒奥地利莱夫艾森银行安全组件 `Raiffeisen SmsSecurity`）
* **涉事软件与样本**：
  * **伪装应用名**：`Raiffeisen SmsSecurity`
  * **盗用包名与编译目标**：`org.thoughtcrime.securesms`（盗用 TextSecure / Signal 开源包名，`targetSdk=19`，`debuggable=true`，共 22 项权限）
  * **无障碍服务类**：`org.thoughtcrime.securesms.xservices.IdleService`（配置 `res/xml/idle_service_config.xml`，监听包限定为 `com.android.phone`，`canRetrieveWindowContent=true`，未声明 `android:label` 与 `android:description`）
  * **恶意交互与隐藏路由组件**：`RoutingActivity`（`@style/NoAnimation.Theme.BlackScreen`，`launchMode=singleTask`）、`FirstActivity`（action `org.thoughtcrime.securesms.firstact`）、`xservices.ServiceDialog`（窗口类型 `2003` 系统级悬浮框）、私有包 `xservices`/`xpack`/`xbroadcast`（含 `XSmsIncom`、`XRepeatSms`、`XUpdate`、`ActUpdate`、`ActDefault`）
  * **恶意家族**：`PUXIS`
  * **签名证书**：随机字符自签证书，Subject 为 `Common Name: DljvAnVTbehXAaBdhftv, Organization: gDpnLsyhyTXTtOV, Locality: vnRneAsMinVuSDD, State/Province: cjueuOuASci, Country: CD`
  * **高危权限（共 22 项）**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`WRITE_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`，另含自定义权限 `org.thoughtcrime.securesms.ACCESS_SECRETS`
  * **硬编码私网 C2**：`hxxp://10[.]0[.]3[.]50`、`hxxp://10[.]10[.]28[.]164/mms/wapenc`、`hxxp://10[.]102[.]61[.]238:8002`
  * **样本哈希（SHA-256）**：`97f855edffd0394f772fe2558eed4e28b757760d16ac125a352d5459497249ac`（体积 `1,840,678` 字节）
  * **本地归档路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/PUXIS_97f855edffd0394f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开源包名套壳仿冒银行组件与黑屏无痕路由

* **行为序列与强迫交互**：
  1. 攻击者直接盗用加密通讯软件 TextSecure / Signal 的官方包名 `org.thoughtcrime.securesms` 进行二次打包，将桌面应用名替换为奥地利 `Raiffeisen SmsSecurity`，并在原包内植入 `xservices`、`xpack`、`xbroadcast` 等私有恶意组件，以及 `xpack.ActUpdate`、`xpack.ActDefault`、`FirstActivity` 隐藏入口。
  2. 用户点击图标启动后，入口 `RoutingActivity` 采用 `@style/NoAnimation.Theme.BlackScreen` 黑屏无动画主题直接分发路由，紧接着 `FirstActivity.doNext(View)` 读取 `next_intent` 并透传跳转后立即 `finish()`，全程不向用户展示任何正常应用内容。
* **真实诱骗原话 / 界面文案**：

> **【自定义权限声明标签（`AndroidManifest.xml`）】**
> * `"Access to SmsSecure Secrets"`（访问 SmsSecure 机密数据）

#### 阶段 2：空壳无障碍服务静默预置（零应用内开启引导）

* **行为序列与强迫交互**：
  1. 经对全包 DEX 与资源检索，样本内部不存在任何 `ACTION_ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转调用（唯一跳转为 `ApplicationPreferencesActivity#b` 中的无线设置 `WIRELESS_SETTINGS`），完全不提供应用内无障碍开启引导或拒权循环。
  2. 无障碍服务 `IdleService` 在清单与 `res/xml/idle_service_config.xml` 中刻意留空 `android:label` 与 `android:description`：在系统无障碍服务列表中仅回落显示为应用名 `Raiffeisen SmsSecurity`，没有任何功能说明文字，以此隐藏自身对电话与 USSD 窗口的监听意图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（服务描述故意留空，无应用内无障碍引导）。

#### 阶段 3：系统级全屏伪造「System / Error」弹窗强迫单向确认

* **行为序列与强迫交互**：
  1. 样本通过 `org.thoughtcrime.securesms.xservices.ServiceDialog` 在应用外部或电话短信界面上方触发交互欺骗。
  2. `ServiceDialog.onCreate()` 构造 `AlertDialog.Builder.setCancelable(false)`，将窗口类型强制设为 `type=2003`（`TYPE_SYSTEM_ALERT` 系统级悬浮窗）并叠加 `setFlags(1024, 1024)` 全屏展示，冒充系统故障弹窗且仅提供一个 `"OK"` 确认按钮。
  3. `ServiceDialog.onKeyDown()` 对 `KEYCODE_BACK(4)` 与 `KEYCODE_HOME(3)` 直接返回 `true` 吞掉物理/虚拟按键，使用户既无法返回也无法切回桌面，只能单向点击确认。
* **真实诱骗原话 / 界面文案**：

> **【伪造系统级全屏悬浮弹窗（`ServiceDialog#onCreate` 与 `strings.xml#service_dialog_error`）】**
> * 标题：`"System"`（系统）
> * 正文：`"Error"`（错误）
> * 唯一按钮：`"OK"`（确定）

#### 阶段 4：电话/USSD 弹窗嗅探劫持与短信通联回传

* **行为序列与强迫交互**：
  1. 当 `IdleService` 获权并在后台激活后，`onAccessibilityEvent()` 监听限定包 `com.android.phone` 的 `TYPE_WINDOW_STATE_CHANGED(32)` 事件（`notificationTimeout="10"`）。
  2. 服务显式比对 `getClassName()` 是否匹配 `android.app.AlertDialog`、`com.mediatek.phone.UssdAlertActivity` 或 `com.htc.widget.HtcAlertDialog`，借 `canRetrieveWindowContent` 能力实时读取电话与运营商 USSD 余额/认证提示框内容。
  3. 配合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`READ_CONTACTS`、`READ_CALL_LOG` 等权限拦截短信一次性验证码与通联记录，并与硬编码私网地址通信（注：本地静态检验无任何 Web 覆盖层文件，实际弹窗与网络回传交互受静态边界限制）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后纯后台拦截与窃密）。

---

### 真实样本静态逆向与代码对抗特征

* **静默无障碍配置与 USSD 劫持逻辑**：
  * 样本为未加壳单 DEX（总体积 `1,840,678` 字节），全部无障碍声明、弹窗逻辑与配置均明文可见，且 `targetSdkVersion=19`、`debuggable=true` 以规避高版本权限限制。
  * `res/xml/idle_service_config.xml` 配置 `canRetrieveWindowContent="true"`、`packageNames="com.android.phone"`、仅监听 `typeWindowStateChanged`，省略 `android:label` 与 `android:description`。
  * 核心代码锚点：`org.thoughtcrime.securesms.RoutingActivity`、`org.thoughtcrime.securesms.FirstActivity#doNext`、`org.thoughtcrime.securesms.xservices.ServiceDialog#onCreate`（`setType(2003)`、`setFlags(1024, 1024)`）、`ServiceDialog#onKeyDown`、`org.thoughtcrime.securesms.xservices.IdleService#onAccessibilityEvent`。
* **身份背离与硬编码资产**：
  * 包名 `org.thoughtcrime.securesms` 与官方 Signal 冲突，但签名证书为随机字符串自签（`CN=DljvAnVTbehXAaBdhftv, O=gDpnLsyhyTXTtOV, C=CD`）。
  * 静态字节扫描命中 `password`、`login`、`bank` 字符串及三组硬编码私网地址（`10.0.3.50`、`10.10.28.164/mms/wapenc`、`10.102.61.238:8002`），包内无 HTML 登录覆盖层资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro: Operation Emmental Revisited — Malicious Apps Lock Users Out](https://blog.trendmicro.com/trendlabs-security-intelligence/operation-emmental-revisited-malicious-apps-lock-users-out/)（本地静态审计报告记录之原始来源标识）
* **真实下载样本**：
  * 来源池：`MalRadar_2014_2021` / `Pool02_UTG_NoA11y`
  * SHA-256：`97f855edffd0394f772fe2558eed4e28b757760d16ac125a352d5459497249ac`
  * 本地样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/PUXIS_97f855edffd0394f.apk`（原样本库与静态审计目录：[PUXIS__97f855edff.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/PUXIS__97f855edff.apk)、[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/PUXIS__97f855edff/静态审计报告.md)）
