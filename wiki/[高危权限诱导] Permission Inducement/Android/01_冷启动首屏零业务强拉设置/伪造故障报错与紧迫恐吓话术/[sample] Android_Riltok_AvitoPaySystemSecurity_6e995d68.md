# [sample] Android_Riltok_AvitoPaySystemSecurity_6e995d68（Riltok 仿俄语分类广告支付 `Avito Pay` 循环故障恐吓木马实样剖析）

* **攻击类型**：密码框诱导 · 仿冒俄罗斯二手分类广告担保支付应用的 Android 银行覆盖与默认短信劫持木马（冷启动秒藏图标 + 定时器循环“系统严重故障”无取消弹窗 + 无障碍自点击授权与防卸载锁死）
* **活跃时间与地区**：`2019` 年（MalRadar / Kaspersky `Riltok` 家族归档） · 面向俄罗斯及俄语区二手交易与移动网银用户群体 · 关联定量指标为单包实样 `1,313,608` 字节（约 1.31 MB），未加壳（`classes.dex` 体积 `997,064` 字节），Manifest 声明 `25` 项权限（含 `19` 项核心业务与高危权限）
* **涉事软件与样本**：
  * **伪装标识与家族**：桌面显示名伪装为俄罗斯最大分类广告支付应用 `Avito Pay`（`0x7F0C004C`），无障碍服务标签则伪装为系统安全组件 `Безопасность системы`（系统安全，`0x7F0C003A`） · 所属家族 `Riltok`
  * **包名与签名证书**：`com.realtalk`（`targetSdk=19`） · 签名主题 `Common Name: leonso nikson, Organizational Unit: nnoo company`
  * **核心组件与高危权限**：无障碍服务 `com.realtalk.srs.RtlkAccSrs`（`canRetrieveWindowContent=True`，全局通配）、设备管理器 `com.realtalk.rcs.AdReceiver`、诱导弹窗 `com.realtalk.ds.StartDialog`、定时服务 `com.realtalk.srs.StDlgSrs` / `CmndSrs`、仿冒支付覆盖页 `com.realtalk.injs.g.GActivity`（Google Pay）与 `com.realtalk.injs.s.SSplashActivity`（Sberbank）及 `com.realtalk.checkui.AdRequestDialog`；高危权限含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * **样本哈希**：SHA-256 `6e995d68c724f121d43ec2ff59bc4e536192360afa3beaec5646f01094f0b745`
  * **关联归档与本地路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Riltok_6e995d68c724f121.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（二手交易担保支付 `Avito Pay` 伪装投放）

* **行为序列与强迫交互**：
  1. 攻击者针对俄罗斯分类广告平台（Avito）买卖双方，将恶意 APK 包装成官方担保支付客户端 `Avito Pay`（包名 `com.realtalk`）进行诱导下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露外部引流聊天或钓鱼链接具体文本。

#### 阶段 2：冷启动秒藏桌面图标与定时器阻塞建环

* **行为序列与强迫交互**：
  1. 用户首次点击桌面 `Avito Pay` 图标进入 `com.realtalk.MainActivity.onCreate()` 后，应用立即执行 `jj.a(this)` 与 `jj.b(this)` 在后台拉起 `StDlgSrs` 与 `CmndSrs` 常驻服务。
  2. 紧接着 `MainActivity` 调用 `setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, 1)` 禁用自身的 `LAUNCHER` 入口并 `finish()`，桌面图标瞬间消失，使用户无法再通过桌面定位或直接触达该应用。
  3. 后台 `StDlgSrs` 启动线程创建 `java.util.Timer`（`StDlgSrs$1` → `StDlgSrs$b`）按固定周期（既有分析记录为每 3 秒一次）执行检测，一旦 `jg.a()` 查得 `RtlkAccSrs` 尚未开启，即强行 `startActivity(StartDialog)`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（冷启动主界面在无提示下秒退并隐藏图标）。

#### 阶段 3：端内强迫交互（单按钮“系统严重故障”恐吓循环与高危权限索取）

* **行为序列与强迫交互**：
  1. 恶意程序在运行期向用户展示权限索取界面，一次性集中申请 `Phone`（拨打与管理通话）、`SMS`（收发短信）与 `Contacts`（访问通讯录）三项敏感权限。
  2. 随后 `com.realtalk.ds.StartDialog.onCreate()` 构造原生 `AlertDialog`，拼接字符串 `0x7F0C0081` 与服务名 `0x7F0C003A`，用俄语恐吓称「设备发生严重系统故障，必须自行在菜单中开启『系统安全（Безопасность системы）』服务才能恢复正常」。
  3. 该弹窗**仅提供唯一的 `OK` 按钮，完全不设取消、跳过或关闭按钮**；用户点击 `OK` 后，`StartDialog$1.onClick()` 直接拉起系统 `android.settings.ACCESSIBILITY_SETTINGS` 页面并销毁弹窗；在真实系统列表项中，`RtlkAccSrs` 的 `android:description` 与 `service_conf.xml` 均留空，只显示“系统安全”字样欺骗用户开启。
  4. 若用户从系统设置页未开启即返回，`StDlgSrs` 的定时器在下一个周期立刻再次压栈弹出同一个 `StartDialog`，形成无法退出的拒权死循环；即便服务被杀，`StDlgSrs.onDestroy` 也会发送 `RestartService` 广播（由监听开机、解锁、卸载等事件的 `com.realtalk.rcs.RestartService` 重新拉起）。
* **真实诱骗原话 / 界面文案**：

> **【权限集中索取页文案（实测截屏原文）】**
> * `"Choose what to allow Avito Pay to access"`（选择允许 Avito Pay 访问的内容）
> * 开关条目：`"Phone / make and manage phone calls"`（电话 / 拨打和管理通话）、`"SMS / send and view SMS messages"`（短信 / 发送和查看短信）、`"Contacts / access your contacts"`（通讯录 / 访问您的通讯录）
> * 按钮：`"Cancel"` / `"Continue"`
>
> **【冷启动不可取消恐吓弹窗原文（`StartDialog`，`resources.arsc` `0x7F0C0081` + `0x7F0C003A`）】**
> * `"Произошел критический системный сбой! Для продолжения корректной работы устройства необходимо: Самостоятельно выбрать строку в меню и включить: Безопасность системы"`（发生严重系统故障！为使设备继续正常工作，需自行在菜单中选择并开启：系统安全）
> * 唯一按钮：`"OK"`

![阶段 3 实景（本样本实采）：伪装为 Avito Pay 的敏感权限集中授权页（画面实景：白底页顶部显示图标与标题“Choose what to allow Avito Pay to access”，列出“Phone”“SMS”“Contacts”三项已拨向开启状态的蓝色开关，右下角为“Cancel”与“Continue”按钮）](../../../../assets/samples/android/6e995d68c724_emu_step1.png)

#### 阶段 4：自点击接管与防卸载锁死

* **行为序列与强迫交互**：
  1. 当用户或无障碍辅助流程进入系统设置时，一旦 `RtlkAccSrs` 绑定成功，`onServiceConnected()` 立即配置 `flags=19`、`eventTypes=-1`、`notificationTimeout=250` 进行全量高频事件监听，并在设置页面中自动调用 `jl.a(source, "com.android.settings:id/action_button")`、`android:id/button1` 以及按文本 `Безопасность системы` 匹配（`jl.b`）完成自动点击确认。
  2. 为防止受害者撤权或卸载，木马同时弹出 `AdRequestDialog`（其 `android:process` 伪装为 `com.realtalk.activities.AdminRequestDialog`）诱导激活设备管理器（`AdReceiver`），并在 `onAccessibilityEvent` 检测到用户进入「设置 / 应用详情 / 设备管理」相关界面时立即调用 `jj.d()`（发送 `ACTION_MAIN + HOME`）强行弹回桌面；同时请求 `ACTION_CHANGE_DEFAULT` 抢占默认短信应用。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器激活诱导文案（`resources.arsc` 字符串池）】**
> * `"Click on Activate button to secure your application."`（点击激活按钮以保护您的应用。）

#### 阶段 5：假 Google Pay / Sberbank / Avito 覆盖层窃密与短信拦截收割

* **行为序列与强迫交互**：
  1. 获权后，`RtlkAccSrs.onAccessibilityEvent()` 持续监测目标包名切前台：当检测到 Google Play 相关包名切入前台时自动拉起 `com.realtalk.injs.g.GActivity`；检测到俄罗斯联邦储蓄银行（Sberbank）相关包名切入前台时拉起 `com.realtalk.injs.s.SSplashActivity`，同时周期性通过 `jj.c()` 弹窗索取银行卡信息。
  2. 在仿冒的 Google Pay 与 Avito 支付页面中，木马一方面沿用“系统严重故障后需确认支付信息”的恐吓话术迫使输入卡号，另一方面主动抛出“卡片信息通过 HTTPS/SSL 加密直传处理中心、Avito 无法访问您的数据”的虚假隐私安全承诺打消受害者疑虑，随后连同拦截到的银行短信 OTP 验证码一并回传窃取资金。
* **真实诱骗原话 / 界面文案**：

> **【仿 Google Pay 支付信息核验恐吓话术（`resources.arsc` `Alert_Google_Play`）】**
> * `"Уважаемый пользователь, после критического сбоя в системе, Необходимо подтвердить платежную информацию"`（尊敬的用户，系统发生严重故障后，需确认支付信息）
>
> **【仿 Avito 支付页虚假隐私加密承诺话术（`resources.arsc` 字符串池）】**
> * `"Информация о карте передается в процессинговый центр в зашифрованном виде по защищённому протоколу HTTPS/SSL. Avito не имеет доступа к вводимым данным."`（卡片信息以加密方式通过 HTTPS/SSL 安全协议传输至处理中心。Avito 无法访问您输入的数据。）

![阶段 5 实景（同序列机制参照）：俄语 Сбербанк Онлайн（俄罗斯联邦储蓄银行）网银覆盖层实景参照（画面实景：WebView 渲染 Сбербанк Онлайн 绿色标志、手机对勾插画及俄文“Для доступа к счетам и картам зарегистрируйте свой телефон.”，下方设绿色按钮“ВОЙТИ В СБЕРБАНК ОНЛАЙН”与“ЗАРЕГИСТРИРОВАТЬСЯ”，底部链接为“Убедитесь, что у Вас подключена услуга "Мобильный банк"”，对应 Riltok 监测 Sber 应用切前台后压栈的仿冒登录覆盖形态）](../../../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文逻辑与冷启动自隐藏链**：样本未采用商用加壳器（1 个明文 DEX 共 `997,064` 字节），完整引导链静态可读：`com.realtalk.MainActivity.onCreate` → `com.realtalk.jj#a` / `#b` 拉起 `StDlgSrs` 与 `CmndSrs` → `setComponentEnabledSetting(..., 2, 1)` 禁用自身桌面入口 → `StDlgSrs$1.run` / `StDlgSrs$b.run` 定时器调用 `com.realtalk.jg#a` 检查 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services` → 弹窗 `com.realtalk.ds.StartDialog.onCreate` / `StartDialog$1.onClick` → `android.settings.ACCESSIBILITY_SETTINGS`。
* **无障碍全事件监听与防卸载机制**：`res/xml/service_conf.xml`（`0x7F0F0001`）仅声明 `accessibilityEventTypes` / `FeedbackType` / `Flags` / `canRetrieveWindowContent=true`，完全删除 `android:description` 与 `summary`；`com.realtalk.srs.RtlkAccSrs` 获权后在 `onServiceConnected` 设置 `flags=19, eventTypes=-1, notificationTimeout=250`，在 `onAccessibilityEvent` 中按 ID（`com.android.settings:id/action_button`、`android:id/button1`）与服务名自动点击授权，并对应用管理/设备管理界面调用 `jj.d()` 强制返回 `HOME` 阻断卸载。
* **进程名伪装与持久化广播**：`AdRequestDialog` 将 `android:process` 伪装为 `com.realtalk.activities.AdminRequestDialog` 掩盖真实组件定位；`com.realtalk.rcs.RestartService` 监听 `BOOT_COMPLETED`、`USER_PRESENT`、`PACKAGE_REMOVED` 及 `RestartService` 内部广播维持弹窗循环跨重启存活。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mobile banker Riltok (Kaspersky Securelist)](https://securelist.com/mobile-banker-riltok/91374/)
  * （本篇关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md`）
* **真实下载样本**：
  * 来源池：`MalRadar_2014_2021`（样本年份 `2019`）
  * 完整 SHA-256：`6e995d68c724f121d43ec2ff59bc4e536192360afa3beaec5646f01094f0b745`
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Riltok_6e995d68c724f121.apk`
