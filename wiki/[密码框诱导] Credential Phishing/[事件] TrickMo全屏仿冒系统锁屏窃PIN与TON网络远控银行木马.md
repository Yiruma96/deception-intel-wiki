# [事件] TrickMo 全屏仿冒系统锁屏窃 PIN 与 TON 网络远控银行木马

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2023–2026 · 加拿大、阿联酋、土耳其、德国、法国、意大利、奥地利（C2 暴露 13,000+ 受害者 IP）
* **涉事软件与样本**：Dropper `TikTokApp18+`（`com.app16330.core20461` `01889a9ec2abecb73e5e8792be68a4e3bc7dcbe1c3f19ac06763682d63aa8c21`）、主体 `Google Play Services`（`uncle.collop416.wifekin78` `e2e218ddf698b4c0099fd2a9619d6912a71f75beb51669a4e3ae4fc71f745d03`）、动态载荷 `dex.module`（`4cd8635062ff6b0885216a0b1658ebcb2938b670f7ac08ecb0b5fb85d8973ea0`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 Facebook 广告与钓鱼页投放伪装成 `TikTokApp18+`、`Live Streaming`、`OnStream` 或 `Google Chrome` 的侧载 Dropper，使用畸形 ZIP 目录头与 JSONPacker 抗静态分析。 | **【成人流媒体与系统组件伪装】**<br>（一手报告以截图呈现，未披露逐字诱骗原话） |
| **2. 诱导进入/下载** | 释放伪装为 `Google Play Services` 的主体 APK 后，持续弹窗胁迫开启 `AccessibilityService`，获权后自动点击授予其余高危权限并篡改默认短信应用静默拦截 OTP。 | — |
| **3. 端内强迫交互** | 通过全屏 WebView 加载外部 HTML **高仿 Android 原生系统锁屏页面**，诱骗受害者输入锁屏 PIN 或手势图案并经 JS 绑定 `getAndroidID` 回传；同时对银行、钱包与认证器 App 弹出覆盖层、录屏与 VNC 远控，隐藏桌面图标并在用户尝试卸载时弹出干扰窗阻断卸载。 | — |
| **4. 盗刷/收割** | 2026 新变种将 C2 迁至 TON 网络（`.adnl`）并内置 SSH 隧道与 SOCKS5 代理，在夜间远程解锁受害者手机完成设备端欺诈转账（DTO）。 | — |

### 汇聚信源与样本
* [ThreatFabric: New TrickMo Variant — Device Take Over Targeting Banking, Fintech, Wallet & Auth Apps](https://www.threatfabric.com/blogs/new-trickmo-variant-device-take-over-malware-targeting-banking-fintech-wallet-auth-app)
* [Cleafy Labs: A New TrickMo Saga — From Banking Trojan to Victim's Data Leak](https://www.cleafy.com/cleafy-labs/a-new-trickmo-saga-from-banking-trojan-to-victims-data-leak)
* [Zimperium: Expanding the Investigation — Deep Dive into Latest TrickMo Samples](https://zimperium.com/blog/expanding-the-investigation-deep-dive-into-latest-trickmo-samples)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Unattr2026_ShadowPlanet_SDK36_OEMWebView_BlankA11y_e5fa297d|[sample] Android_Unattr2026_ShadowPlanet_SDK36_OEMWebView_BlankA11y_e5fa297d（2026 Android 16 SDK 36 银行木马uplift.shadow.planet：同CN=editor证书+加密应用名+空白无障碍+伪造isAccessibilityTool+分品牌WebView教学+黑屏录屏窃PIN）]]（`sha256:e5fa297d6ad6` · 本地实样已落盘）
- [[samples/[sample] Android_TrickMo_2025AVFalsePositiveExcuse_ceea4208|[sample] Android_TrickMo_2025AVFalsePositiveExcuse_ceea4208（2025 TrickMo先发制人抹黑杀软误报+伪造isAccessibilityTool=true+反射替换ContextImpl）]]（`sha256:ceea4208d55b` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_TrickMo_2025_3PermRecordLowOEM_ac21ddc9|[sample] Android_TrickMo_2025_3PermRecordLowOEM_ac21ddc9（2025 TrickMo刷新全库最低3权限记录TikTok18：OEM机型动态模板%IS_XIAOMI%/%IS_SAMSUNG%+DexClassLoader）]]（`sha256:ac21ddc972b5` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_TrickMo_2025FakeA11yTool15Perm_04cb1225|[sample] Android_TrickMo_2025FakeA11yTool15Perm_04cb1225（2025 TrickMo 15权限精简版Google Play Services：伪造isAccessibilityTool=true+温和省电措辞掩盖截屏手势）]]（`sha256:04cb1225b4a5` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_TrickMo_2026FakeA11yTool_6eb52510|[sample] Android_TrickMo_2026FakeA11yTool_6eb52510（2026 TrickMo银行木马Google services：伪造isAccessibilityTool=true抑制高危警告+全空字段证书+JSBridge）]]（`sha256:6eb525100f54` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_DoubleLocker_TripleIdPinRansom_79e602a0|[sample] Android_DoubleLocker_TripleIdPinRansom_79e602a0（DoubleLocker三重伪装无障碍勒索木马：Flash外壳+Google Play services无障碍+默认桌面强改PIN锁机）]]（`sha256:79e602a062d0` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_SpyAgent_FBPROSelfHideJump_59aa5297|[sample] Android_SpyAgent_FBPROSelfHideJump_59aa5297（SpyAgent/FBPRO零话术L0直跳木马：跳无障碍设置前先自毁桌面图标并全量回传应用文本至ddns.net）]]（`sha256:59aa5297b983` · 本地APK与审计目录已落盘）
- [[[sample] TrickMo_GoogleServicesSmartClick_17fc5d1c]] — 2025 年反沙箱未自动触发池实测 TrickMo 样本（`Google services`），内嵌多语言本地 HTML 分步教学（`Activate services for the Google Play services`）配一键 `openAccessibilitySettings` JS 桥与伪造 `isAccessibilityTool="true"`，获权后直连 `smartclickhub[.]eu` 收割短信、锁屏 PIN 与银行凭据。
- [[[sample] TrickMo_BotTemplateZIPTamper_2cdfb07d]] — 2025 年 Pool-02 实测 **TrickMo** 样本（`breatham.li373.pai`，`Google services`），采用 ZIP 条目伪加密对抗传统解包分析，而本地 HTML 竟未清理地残留开发注释 `'bot template title (Android Update)'` 与 `%APP_TITLE%` 占位符，获权后同样连向 `smartclickhub[.]eu`。
- [[[sample] TrickMo_ClickerJsonAutoGrant_11af0da9]] — 2024 年 Pool-02 实测 **TrickMo** 样本（`consnews.matt960.can`，四处标签统一冒充 `Google services` 并逐字抄袭官方描述），冷启动播放假加载动画引流三步教学，内置规则文件 **`clicker.json`** 自动代点系统确认窗与设备管理器激活，随后跳转 `xxxtik[.]com`。
