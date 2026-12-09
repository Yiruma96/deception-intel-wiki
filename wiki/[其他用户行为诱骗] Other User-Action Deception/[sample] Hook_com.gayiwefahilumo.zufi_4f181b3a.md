# [sample] Hook_com.gayiwefahilumo.zufi_4f181b3a（假意大利银行安全应用「Sicurezza APP」Hook 木马：`@TH3HARRY` 地下定制包、多应用图标伪装与 `*21*` 呼叫转移/全能控屏劫持剖析）

* **攻击类型**：其他用户行为诱骗（Android 银行木马侧载投递与全能端侧接管木马 `Hook` MaaS 家族） · 伪装意大利银行安全组件侧载并内嵌十余款主流应用桌面别名，以“重新开关无障碍权限”引导受害者授予无障碍与设备管理器权限后，联动 WebView 覆盖层注入、`*21*` USSD 无条件呼叫转移、通知/默认短信截流、本地 `VpnService` 与 `MediaProjection` 实时控屏实施银行盗刷
* **活跃时间与地区**：APK Signature Scheme v2 自签名证书签发时间为 `2025-02-06 16:22:19 UTC`（原档案亦标注 MalwareBazaar 谱系年份 `2024`） · 面向意大利及欧洲移动银行用户（原档标注展示名称为意大利语 `Sicurezza APP`“安全应用”） · 样本 APK 体积 `2,284,454` 字节（共 `362` 个 ZIP 条目，其中 `classes.dex` 占 `1,781,604` 字节）；原归档档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **伪装应用与多别名伪装**：原档标注伪装应用显示名 `Sicurezza APP`（意大利语“安全应用”）；`AndroidManifest.xml` 中另配置 `12` 个桌面启动 `<activity-alias>` 伪装标识：`Chrome`、`GoogleChrome`、`Contacts`、`Facebook`、`Gmail`、`Google Play`（`.Play`）、`Instagram`、`Telegram`、`TikTok`、`Voicer`、`WhatsApp`（`.Whatsapp`）、`Youtube`
  * **包名与核心组件**：`com.gayiwefahilumo.zufi`（`versionName=1.0`，`versionCode=11`）；加壳引导入口 `np.protect.assets.ShellApplication`；内部载荷包与类 `com.gayiwefahilumo.zufi.wamubofipoda` 及 `com.guguyitojotupe.rocijome.*`
  * **地下定制署名与恶意家族**：`Hook` MaaS 家族；实测 `resources.arsc` 含改包定制署名字符串 `@TH3HARRY`（邻接随机字串 `disovumumuzo`、`fejenavabunepi`）
  * **签名证书**：APK Signature Scheme v2 自签名证书（`DYBZ97` / `43BI2I` / `EVCB5B` / `QAN8CC` / `L4T296` / `P9W5NM`，签发时间 `2025-02-06 16:22:19 UTC`，有效期至 `2050-01-31 16:22:19 UTC`）
  * **C2 服务器与外部端点（DEX 实测，已去活）**：`hxxp://176[.]65[.]134[.]52:3434`（含 `/goto.php`、`.php/` 通信路径）；DEX 另含 Google 账号查找页面 URL 模板及 WhatsApp 发送跳转前缀
  * **高危权限（`AndroidManifest.xml` 实测）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`DISABLE_KEYGUARD`、`CALL_PHONE`、`CAMERA`、`GET_ACCOUNTS`、`READ_CALL_LOG`、`READ_CONTACTS`、`WRITE_CONTACTS`、`READ_PHONE_NUMBERS`、`READ_PHONE_STATE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`BROADCAST_WAP_PUSH`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`QUERY_ALL_PACKAGES`、`READ_CLIPS`、`WRITE_CLIPS`、`GET_CLIPS`、`MODIFY_AUDIO_SETTINGS`、`ACCESS_COARSE_LOCATION`、`RECEIVE_BOOT_COMPLETED`、`QUICKBOOT_POWERON`、`FOREGROUND_SERVICE`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`
  * **SHA-256**：`4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Hook_4f181b3a4265_4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Hook_4f181b3a42657a4c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假安全组件「Sicurezza APP」侧载安装与多身份桌面图标掩护

* **行为序列与强迫交互**：
  1. 攻击者通过仿冒银行安全升级或第三方渠道向意大利及欧洲地区受害者投递伪装为官方安全验证组件的 `Hook` 木马安装包（`com.gayiwefahilumo.zufi`，原档标注应用名为 `Sicurezza APP`，意语“安全应用”）。
  2. 为逃避安全分析并混淆设备桌面图标认知，该包采用 NP Manager 商业资源加壳（`np.protect.assets.ShellApplication` 配合四架构 `libnp_protect_res.so`）隐藏主标签，并在 `AndroidManifest.xml` 中预置 `12` 个主流应用启动器别名（`Chrome`、`GoogleChrome`、`WhatsApp`、`Telegram`、`Gmail`、`Google Play`、`Facebook`、`Instagram`、`TikTok`、`Youtube`、`Contacts`、`Voicer`），可动态切换或伪装为常见系统与社交软件图标。
  3. 应用安装启动后主动查询并适配小米（`com.miui.permcenter`/`securitycenter`）、华为（`com.huawei.systemmanager`）、OPPO/ColorOS（`com.coloros.safecenter`/`com.oppo.safe`）、vivo/iQOO（`com.vivo.permissionmanager`/`com.iqoo.secure`）、三星（`com.samsung.android`）、一加、华硕等主流厂商后台电源与权限管理组件，配合 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 维持持久后台驻留。
* **真实诱骗原话 / 界面文案**：

> **【原档记录的应用伪装名与桌面别名】**
> * 原档标注显示名：`"Sicurezza APP"`（意大利语：“安全应用”）
> * 清单内置伪装启动别名：`"Chrome"`、`"GoogleChrome"`、`"Google Play"`、`"Gmail"`、`"WhatsApp"`、`"Telegram"`、`"Facebook"`、`"Instagram"`、`"TikTok"`、`"Youtube"`、`"Contacts"`、`"Voicer"`

#### 阶段 2：引导反复开关无障碍权限与设备管理器防撤权锁机

* **行为序列与强迫交互**：
  1. 应用运行后以安全认证未生效为由，反复提示受害者前往系统设置开启（或在已开启时先关闭再重新开启）无障碍服务（`BIND_ACCESSIBILITY_SERVICE`），借此重新激活或突破部分系统版本的权限限制弹窗。
  2. 一旦获得无障碍权限，样本利用 `getRootInActiveWindow`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`dispatchGesture` 与 `performGlobalAction` 全权接管屏幕点击与导航操作，自动放行叠加权限（`SYSTEM_ALERT_WINDOW`）、电池优化白名单与设备管理器（`BIND_DEVICE_ADMIN`）授权。
  3. 样本同步在无障碍事件回调中内置回退拦截逻辑（`ACC::onAccessibilityEvent: blockBack`、`ACC::onAccessibilityEvent: backFromAdmin`），当用户试图进入系统设置撤销设备管理器或卸载应用时立即强制拦截返回键；此外，`AdminReceiver` 在密码错误或触发风控时还可调用 `setKeyguardDisabledFeatures` 禁用指纹解锁并调用 `DevicePolicyManager.lockNow()` 远程锁屏阻断受害者操作。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `resources.arsc` 实测无障碍引导提示】**
> * `"If accessibility permission has been on, please turn off then turn on."`（英语：“如果无障碍权限此前已开启，请先关闭然后再重新开启。”）
>
> **【原文转述话术】**
> * 受害者安装伪装的「Sicurezza APP」后，在假安全认证引导下交出无障碍服务权限。

#### 阶段 3：WebView HTML 覆盖层窃密与全通道短信/通知 OTP 截流

* **行为序列与强迫交互**：
  1. 样本后台通过 `C2`（`hxxp://176[.]65[.]134[.]52:3434`）下发并更新目标银行与支付应用列表（DEX 中可见 `OnInjectionsList`、`OnUpdateInjections`、`LOADING INJECT++++++++`、`ERROR View Injection sendReq` 等注入控制日志），支持针对不同金融 App 动态加载伪造 HTML 覆盖层（`<html lang="en">` / `WebView.addJavascriptInterface`），弹出高仿银行与 Google Pay 登录框、卡片 PIN 及解锁凭据采集界面。
  2. 同步依托 `KeyguardManager` 监测并配合解锁流程提取锁屏凭据，利用 `READ_CLIPS` / `WRITE_CLIPS` / `GET_CLIPS` 权限读取及篡改系统剪贴板中的钱包地址或口令。
  3. 为确保银行动态验证码（OTP）不落入受害者视线，样本同时请求通知监听权限（`BIND_NOTIFICATION_LISTENER_SERVICE` / `ACTION_NOTIFICATION_LISTENER_SETTINGS`）与默认短信应用角色（`RoleManager.ROLE_SMS` / `android.provider.Telephony.ACTION_CHANGE_DEFAULT`），全面隐藏、拦截并向 C2 转发验证短信。
* **真实诱骗原话 / 界面文案**：原文未披露覆层页面具体银行品牌文案（注入页由远端 C2 `176[.]65[.]134[.]52:3434` 动态下发加载，本地静态 APK 中未固化静态 HTML 资产）。

#### 阶段 4：`*21*` USSD 呼叫转移致盲银行反诈回访与本地 VPN/实时控屏盗刷

* **行为序列与强迫交互**：
  1. 在实施转账盗刷期间，为屏蔽银行风控部门的人工外呼核实电话，样本利用 `CALL_PHONE` 权限及无障碍自动确认在后台发起 USSD 无条件呼叫转移指令 `**21*<目标号码>#`，将银行反诈回访来电直接转接或静默拦截。
  2. 同时依托 `android.net.VpnService` 建立本地 VPN 流量隧道控制或屏蔽特定安全校验通信，并通过 `MediaProjection`（`createScreenCaptureIntent`）与 `createVirtualDisplay` 实时回传手机屏幕画面至攻击者控制端，配合无障碍手势注入（`dispatchGesture`）完成远程实时同机欺诈（ODF）盗刷，必要时还可调用 `REQUEST_DELETE_PACKAGES` 卸载竞品安全软件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外文案（USSD `**21*` 呼叫转移与远程控屏均配合锁屏/黑屏覆盖或静默后台流程执行）。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 压缩方法篡改与 NP Manager 资源双层对抗**：
  * APK 实测体积 `2,284,454` 字节，共 `362` 个 ZIP 条目。其中 `AndroidManifest.xml`（`34,496` 字节）在 ZIP 中央目录与本地文件头中分别被篡改为非标准压缩算法编号 `16196` 与 `44200`（实则内容未压缩，原始字节以 `03 00 08 00` Android 二进制 XML 魔数起始），直接导致常规标准 ZIP 解压器报错 `'That compression method is not supported'` 而无法解析清单。
  * 此外，APK 内部采用 `np.protect.assets.ShellApplication` 搭配四架构原生保护库（`arm64-v8a`、`armeabi-v7a`、`x86`、`x86_64` 下的 `libnp_protect_res.so`），并将所有 `res/` 资源路径重命名为阿拉伯语古兰经标记字符（如 `ۦ/ۡ۟.xml`）及极深嵌套目录 `assets/ۦۖ۫/ۦۖ۫/...` 干扰静态资源索引。
* **地下定制署名与核心组件清单（直接读取未加密池实证）**：
  * `resources.arsc`（`220,224` 字节，`ctype=0` 未压缩）直接检出地下改包定制署名 **`@TH3HARRY`** 及无障碍重开诱导提示串；对 `AndroidManifest.xml` 原始字节流解码字符串池（共 `223` 项）及 `classes.dex`（`1,781,604` 字节，SHA-256 `5e41163fdd0f02c95a74bd31086dcad360df5e1c8764b0c628eafd784d888913`，含 `1,997` 个类）可直接确认下列真实组件、C2 与劫持 API：
```text
# resources.arsc 实测署名与无障碍提示：
"disovumumuzo" / "fejenavabunepi" / "@TH3HARRY"
"If accessibility permission has been on, please turn off then turn on."

# AndroidManifest.xml 实测启动别名与厂商后台权限查询列表（节选）：
com.gayiwefahilumo.zufi.{Chrome, Contacts, Facebook, Gmail, Instagram, Play, Telegram, TikTok, Whatsapp, Youtube}
com.miui.permcenter / com.miui.securitycenter / com.huawei.systemmanager / com.coloros.safecenter / com.vivo.permissionmanager

# classes.dex 实测 C2 通信、无障碍防退出、覆盖层与全能劫持 API 锚点：
hxxp://176[.]65[.]134[.]52:3434  |  goto[.]php  |  OnInjectionsList  |  LOADING INJECT++++++++
ACC::onAccessibilityEvent: blockBack  |  ACC::onAccessibilityEvent: backFromAdmin
AdminReceiver onPasswordFailed setKeyguardDisabledFeatures KEYGUARD_DISABLE_FINGERPRINT
**21*  |  RoleManager.ROLE_SMS  |  android.provider.Telephony.ACTION_CHANGE_DEFAULT
android/net/VpnService  |  createScreenCaptureIntent  |  createVirtualDisplay  |  lockNow
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar](https://bazaar.abuse.ch/sample/4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57)
* **真实下载样本**：
  * **来源池**：MalwareBazaar / `local_verified_archive`
  * **SHA-256**：`4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Hook_4f181b3a4265_4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Hook_4f181b3a42657a4c.apk`
  * **关联本地历史归档路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4f181b3a42657a4c\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4f181b3a42657a4c\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip`（归档解压密码 `infected`）
