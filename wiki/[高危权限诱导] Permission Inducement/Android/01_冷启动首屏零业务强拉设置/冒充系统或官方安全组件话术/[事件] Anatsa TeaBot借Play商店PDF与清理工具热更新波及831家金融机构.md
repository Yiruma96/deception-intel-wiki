# [事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构

* **攻击类型**：高危权限诱导 · 官方应用商店“干净上架 + 热更新滴管”侧载与无障碍同机欺诈（Google Play 诱饵工具养量 + 恶意更新拉起二阶段木马 + 无障碍自授权与黑屏/维护遮罩 + 覆盖窃密与自动转账）
* **活跃时间与地区**：2020 年首次发现并持续以周期性波次活跃，2025 年 6 月 24–30 日集中投毒北美，2025 年 7–8 月由 ThreatFabric 与 Zscaler 深度披露 · 美国、加拿大、欧洲（含德国、英国等）及韩国等全球多国 · 目标清单由早期逾 650 家扩增至逾 831 家金融机构（新增逾 150 款银行及加密货币平台应用）；美国区 Play 商店伪装诱饵一度跻身「Top Free Tools」前三并累计逾 50,000 次下载（多项诱饵应用单包下载量均超 50,000 次）
* **涉事软件与样本**：
  * **恶意家族**：Anatsa（又名 TeaBot）
  * **Google Play 商店伪装载体与开发者**：`Document Viewer - File Reader`（开发者：`Hybrid Cars Simulator, Drift & Racing`，下载量 `50K+`）、各类 PDF 阅读器、文件管理器与手机清理工具
  * **Zscaler 披露包名、MD5 与 C2**：
    * `com.synexa.fileops.fileedge_organizerviewer`（MD5：`5f85261cf55ed10e73c9b68128092e70`；C2：`hxxps[://]saurkanot[.]com/policy[.]html`、`hxxps[://]saurkanot[.]com/privacy[.]html`）
    * `com.trend.bid`（MD5：`9b6e5703bb0dc0ce8aa98281d0821642`；C2：`hxxp[://]185[.]215[.]113[.]108:85/api/`、`hxxp[://]193[.]24[.]123[.]18:85/api/`、`hxxp[://]162[.]252[.]173[.]37:85/api/`）
    * `com.applicationsresearchgroup.docxploremanagerviewer`（MD5：`a4973b21e77726a88aca1b57af70cc0a`；C2：`hxxps[://]docsresearchgroup[.]com/`）
    * `com.mvivhzsmq.gqrzqsubj`（MD5：`ed8ea4dc43da437f81bef8d5dc688bdb`；C2：`hxxp[://]37[.]235[.]54[.]59/`、`hxxp[://]91[.]215[.]85[.]55:85`、`hxxp[://]185[.]215[.]113[.]108:85`）
  * **高危权限与能力**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`USE_FULL_SCREEN_INTENT`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`MediaProjection`
  * **本地关联样本 SHA-256 与总库路径**：
    * `e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f`（`com.wetlkemty.bjauxqirv` / `Android Core OS`，`targetSdk=28`，捕获日期 `2024-01-16`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_TeaBot_e6e4ae665101_e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_TeaBot_e6e4ae665101ec3c.apk`）
    * `7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028`（`moh.filemanagerrespdf` / `PDF Reader & Editor`，`minSdk=28` / `targetSdk=31`，伪造 `O=Google Inc.` 签名；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_7231546ee377_7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_7231546ee377738c.apk`）
    * `ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32`（`com.rmowa.wpamz` / `QR Code Scanner: Add-on Recognizer`，`minSdk=24` / `targetSdk=28`，签名 `CN=np, L=南京, ST=江苏, C=中国`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_ddabe5999dbc_ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_ddabe5999dbc9ffb.apk`）
    * `d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91`（`donor.mutual.draft` / `VLC MediaPlayer`，`minSdk=24` / `targetSdk=30`，签名 `android@android.com / CN=Android`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_d65ae353ce5d_d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_d65ae353ce5d975c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google Play 商店无害工具上架养量与诱饵展示

* **行为序列与强迫交互**：
  1. 攻击者首先在 Google Play 官方应用商店注册开发者账号，上传一款功能完全正常、且仅申请极少权限的 PDF 阅读器、文件管理器或手机清理工具（如北美波次中的 `Document Viewer - File Reader`，由 `Hybrid Cars Simulator, Drift & Racing` 发布；同类一阶段释放器 `PDF Reader & Editor` 即 `7231546e` 在清单中仅声明 9 项常规权限，不含无障碍服务）。
  2. 该应用在商店内正常运行约六周并积累数万次安装（`Document Viewer - File Reader` 下架前下载量突破 50,000 次并进入美国区「Top Free Tools」榜单前三）。在首次启动时，应用展示正常的文件管理与 PDF 转换功能介绍窗诱导用户点击继续并授予文件访问权限。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店伪装介绍文案（`Document Viewer - File Reader`）】**
> * `"Are you looking for an application that can QUICKLY OPEN FILE FORMATS on your mobile phone?"`（「您是否正在寻找一款能够在手机上快速打开各类文件格式的应用？」）
>
> **【实测一阶段释放器启动引导弹窗与功能介绍原话（`moh.filemanagerrespdf` `7231546e` 真机实采与包内提取）】**
> * `"What's New"` / `"Access files from PC: You can now add and edit files directry from your PC."`（「新功能：从电脑访问文件——您现在可以直接从电脑添加和编辑文件。」）
> * `"File Encryption : 128-bit encryption — Your files are safe now"`（「文件加密：128 位加密——您的文件现在很安全」）
> * `"Allow permissions to view files"`（「允许权限以查看文件」）
> * `"An easy to use Android application to convert your files to PDF."`（「一款易于使用的 Android 应用，可将您的文件转换为 PDF。」）

![阶段 1 实景（报告原图）：Google Play 商店中伪装为「Document Viewer - File Reader」（下载量 50K+）的 Anatsa 诱饵应用上架页](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-40ca994683_ebc0a3be.png)

![阶段 1 实景（本机实拍）：`PDF Reader & Editor`（`7231546ee377`）一阶段释放器首次启动展示「What's New」功能卡片诱导点击 Continue](../../../../assets/samples/android/7231546ee377_emu_step1.png)

#### 阶段 2：热更新植入恶意代码、环境探测与二阶段木马侧载

* **行为序列与强迫交互**：
  1. 当诱饵应用积累足够用户基数后，攻击者推送看似常规的应用更新（2025 年 6 月 24–30 日的北美波次约在初版上架六周后植入恶意代码）。
  2. 更新后的安装器启动时使用动态生成的 DES 密钥解密字符串，并执行模拟器检测与设备机型校验；随后向 C2 服务器校验状态与目标地区条件——**若设备处于沙箱环境或不符合条件，应用继续展示正常的文件管理器界面以逃避动态分析**。
  3. 当校验通过后，安装器在应用内以 `"PDF Update"`（「PDF 更新」）为名，请求安装未知来源应用权限（`REQUEST_INSTALL_PACKAGES`），从 C2 下载并直接安装独立的 Anatsa 主木马 APK（新版已由早期的远程 DEX 动态加载升级为直接独立安装主载荷 APK），同时定期轮换包名与文件哈希规避查杀。
* **真实诱骗原话 / 界面文案**：

> **【更新伪装诱骗标签（ThreatFabric 报告披露）】**
> * `"PDF Update"`（「PDF 更新」——用于在文件阅读器内诱导用户确认下载并安装独立 APK 载荷）

![阶段 2 实景（同序列系统机制参照）：应用触发系统未知来源安装限制并引导打开「Allow from this source」开关及安装二阶段 APK 流转参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：高仿系统无障碍菜单诱导授权与全权限自动放行

* **行为序列与强迫交互**：
  1. 二阶段 Anatsa 主木马（以及独立分发的伪装变体，如 `Android Core OS` / `e6e4ae66`、`QR Code Scanner: Add-on Recognizer` / `ddabe599`、`VLC MediaPlayer` / `d65ae353`）安装运行后，立即向用户索取无障碍服务权限。
  2. 在 `Android Core OS`（`e6e4ae66`）与 `QR Code Scanner: Add-on Recognizer`（`ddabe599`）实测画面中，应用内部渲染与系统高度相似的假「Accessibility」设置列表（包含 TalkBack、Spoken assistance、Visibility enhancements、Installed services 等条目），并在底部叠加显眼的红色提示框 `"Tooltip: You need enable Accessibility"` 配合大号右箭头悬浮按钮，将受害者直接推入系统真实无障碍开关页完成授权。
  3. **获权后自扩权**：一旦无障碍服务被激活，Anatsa 自动为其清单中声明的全部高危权限放行确认，包括悬浮窗覆盖（`SYSTEM_ALERT_WINDOW`）、短信读取与拦截（`READ_SMS`、`RECEIVE_SMS`）、全屏意图（`USE_FULL_SCREEN_INTENT`）等，并向 C2 回传设备已安装应用数量（如样本配置中的 `installed_apps_count: 37`）。
* **真实诱骗原话 / 界面文案**：

> **【实测样本仿系统无障碍引导页红框提示原话（`e6e4ae66` / `ddabe599` 真机实采）】**
> * `"Tooltip: You need enable Accessibility"`（「提示：您需要启用无障碍功能」）

![阶段 3 实景（本机实拍）：`Android Core OS`（`e6e4ae665101`）应用内高仿系统无障碍列表与底部红色强提示「Tooltip: You need enable Accessibility」](../../../../assets/samples/android/e6e4ae665101_emu_step1.png)

![阶段 3 实景（本机实拍）：Android 系统无障碍「DOWNLOADED APPS」页列出关闭状态的「Android Core OS」等待用户点击开启](../../../../assets/samples/android/e6e4ae665101_emu_step2.png)

![阶段 3 实景（本机实拍）：`QR Code Scanner: Add-on Recognizer`（`ddabe5999dbc`）仿系统无障碍菜单与底部红色「Tooltip: You need enable Accessibility」诱导条](../../../../assets/samples/android/ddabe5999dbc_utg_storyboard.png)

![阶段 3 实景（同序列系统机制参照）：影音播放器类伪装应用以解锁播放为由循环弹窗诱导开启无障碍服务流转参照](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 4：「计划维护」覆盖遮罩拖延察觉、键盘记录与设备接管盗刷

* **行为序列与强迫交互**：
  1. Anatsa 使用单字节 XOR（十进制密钥 `66`）加密与 C2 通信，根据设备已安装金融应用列表拉取对应的注入配置（目标范围已扩展至全球逾 831 家银行与加密平台，如德国、韩国及北美金融机构）。
  2. 当受害者尝试打开银行或投资应用（如 `com.robinhood.android`）时，若对应银行配置为覆盖登录页，木马弹出假登录框窃取凭据；若尚未完成精细注入页或正在后台实施远控盗刷，则全屏展示伪造的**「计划维护（Scheduled Maintenance）」**提示页。
  3. 该维护遮罩同时发挥双重作用：一方面掩盖后台通过无障碍手势、零亮度黑屏（如 `ddabe599` 实样的 `screen_brightness_zero`）或录屏远控进行的设备端自动转账（DTO）；另一方面稳住受害者使其认为只是银行例行维护，从而延迟向银行客服报案或冻结账户，为资金转移争取时间。
* **真实诱骗原话 / 界面文案**：

> **【银行应用覆盖层「计划维护」遮罩原话（ThreatFabric & Zscaler 报告披露）】**
> * ThreatFabric 观测北美波次通用维护页：`"Scheduled Maintenance — We are currently enhancing our services and will have everything back up and running shortly. Thank you for your patience."`（「计划维护——我们目前正在升级服务，很快将恢复正常运行。感谢您的耐心等待。」）
> * Zscaler 提取 `com.robinhood.android` 注入载荷：`"Scheduled maintenance We're working on enhancements and will have  things back up and running soon. Thanks for your patience."`（「计划维护 我们正在进行功能优化，很快将恢复正常运行。感谢您的耐心等待。」）

---

### 真实样本静态逆向与代码对抗特征

* **Zscaler 披露的通信协议、加密配置与注入数据结构**：
  * **DES 动态解密与畸形压缩包对抗**：一阶段安装器使用运行时生成的 DES 密钥解密敏感字符串；主载荷则利用知名 Android APK ZIP 混淆手法构造畸形压缩包（设置无效的压缩与加密标志位，使依赖标准 Java ZIP 头校验的静态工具解析失败，但 Android 设备可正常运行），并将核心 DEX 隐藏于 JSON 文件中在运行时动态释放加载后立即删除。
  * **C2 配置 JSON（单字节 XOR `66` 加密传输）**：
```json
{
 "hide_sms": null,
 "gauth_confirm": null,
 "lock_device": null,
 "extensive_logging": null,
 "injects_version": 254,
 "keyloggers_version": 403,
 "commands": null,
 "installed_apps_count": 37,
 "domains": [
   "http://185.215.113.108:85/api/",
   "http://193.24.123.18:85/api/",
   "http://162.252.173.37:85/api/"
 ],
 "active_injects": null
}
```
  * **针对 `com.robinhood.android` 的维护遮罩注入示例**：
```json
{
 "application": "com.robinhood.android",
 "html": "Scheduled maintenance We're working on enhancements and will have  things back up and running soon. Thanks for your patience.",
 "inj_type": "bank"
}
```
* **本地归档在野样本静态逆向特征汇总**：
  * **`PDF Reader & Editor`（`moh.filemanagerrespdf` / `7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028`）**：一阶段 Dropper 实样（4 个 DEX 共 `31,212,872` 字节），Manifest 仅声明 9 项常规权限（含 `REQUEST_INSTALL_PACKAGES` 与 `BIND_JOB_SERVICE`，零无障碍声明），使用伪造 `O=Google Inc., CN=Android, L=Mountain View, CA` 调试签名；DEX 内已埋入 `dynamic_dex_loader`、`flag_secure_check`（探测银行防截屏标记）、`keyguard_pin_check` 与 `type_accessibility_overlay`。
  * **`Android Core OS`（`com.wetlkemty.bjauxqirv` / `e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f`）**：APK 含 173 个条目与 1 个 DEX，使用特殊压缩方法导致标准 ZIP 解析库报错；包含 `assets/behavior.js` 与 `META-INF/ANDROID.RSA`，历史动态/静态记录显示其入口类为 `KAopneaoniAoiasM`、无障碍配置为 `res/xml/asclllservizio.xml`（零描述、全手势），并塞入淘宝/支付宝/芒果 TV 等 31 份中文配置资产稀释特征。
  * **`QR Code Scanner: Add-on Recognizer`（`com.rmowa.wpamz` / `ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32`）**：`minSdk=24` / `targetSdk=28`，1 个未商业加壳 DEX（`7,234,364` 字节），使用 `CN=np, L=南京, ST=江苏, C=中国` 证书签名；Manifest 声明 21 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`MediaProjection`），DEX 集成 `screen_brightness_zero` 黑屏遮罩、`keyguard_pin_check`、`dynamic_dex_loader` 与 `webview_js_interface`。
  * **`VLC MediaPlayer`（`donor.mutual.draft` / `d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91`）**：冒充开源播放器 VLC，`minSdk=24` / `targetSdk=30`，1 个未加壳 DEX（`831,488` 字节），签名 `android@android.com / CN=Android`；Manifest 声明 27 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`），内嵌 15 份 HTML/JS 资产并通过 `dynamic_dex_loader` 加载远控逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Anatsa Targets North America via Play Droppers](https://www.threatfabric.com/blogs/anatsa-targets-north-america-uses-proven-mobile-campaign-process)
  * [Zscaler: Tracking Latest Updates of Anatsa](https://www.zscaler.com/jp/blogs/security-research/android-document-readers-and-deception-tracking-latest-updates-anatsa)
* **真实下载样本**：
  * [MalwareBazaar: e6e4ae665101ec3c](https://bazaar.abuse.ch/sample/e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f/) | SHA-256: `e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_TeaBot_e6e4ae665101_e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.zip`; `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_TeaBot_e6e4ae665101ec3c.apk`
  * [MalwareBazaar: 7231546ee377738c](https://bazaar.abuse.ch/sample/7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028/) | SHA-256: `7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_7231546ee377_7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.zip`; `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_7231546ee377738c.apk`
  * [MalwareBazaar: ddabe5999dbc9ffb](https://bazaar.abuse.ch/sample/ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32/) | SHA-256: `ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_ddabe5999dbc_ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.zip`; `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_ddabe5999dbc9ffb.apk`
  * [MalwareBazaar: d65ae353ce5d975c](https://bazaar.abuse.ch/sample/d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91/) | SHA-256: `d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_d65ae353ce5d_d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.zip`; `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_d65ae353ce5d975c.apk`
