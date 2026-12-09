# [sample] Android 2026-12 WWVPN 二阶段隐身间谍载荷（30+ 权限无障碍与默认短信劫持及开源 AmneziaVPN 伪装实样）

* **攻击类型**：高危权限诱导 · 二阶段隐身远控与银行窃密木马（借开源翻墙工具 `AmneziaVPN` 与 Google Play 服务启用提示，诱导授予无障碍服务、通知监听、本地 VPN、默认短信应用与来电筛选等高危权限）
* **活跃时间与地区**：`2026-12-06`（首次捕获日期） · 面向俄语区及国际用户（利用俄语区高信任度开源反审查工具 `amnezia[.]org` 作为诱饵伪装；无具体发案人数或涉案金额披露）
* **涉事软件与样本**：
  * **伪装应用 / 桌面名**：`WWVPN`（包名 `com.irondev.lite`，`targetSdk=34`，`minSdk=26`，主桌面启动器 `Launchers=0` 实现零图标隐藏）
  * **恶意家族**：`WWVPN-SpyRAT-Stage2`（原样本文件名 `wwvpn_stage4_svm1_core_99800101105d.apk`，体积 `1,087,587` 字节；情报标签 `apk, BadPack, banker, ShadowSVM1`；与一阶段投放器 `4bd98941` 配对，并与 `BestVPN` / `GolosRu` 共享同一俄系 `r_<12字符>` 混淆母体）
  * **伪装与外联 URL（已去活）**：`hxxps://amnezia[.]org`（作为 WebView 加载诱饵页面）、`hxxps://plus[.]google[.]com/`
  * **高危权限与关键组件**：原归档记录声明 `30` 项权限，本地 `AndroidManifest.xml` 字节解析共检出 `35` 项权限；关键组件命中 `Accessibility=1`（`BIND_ACCESSIBILITY_SERVICE`）、`NotificationListener=1`、`VpnService=1`、`DeviceAdmin=0`、`HCE_NFC=0`；敏感权限命中 `QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 等
  * **样本 SHA-256**：`99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f`
  * **本地样本归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WWVPN-SpyRAT-Stage2_99800101105d_99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WWVPN-SpyRAT-Stage2_99800101105de2f9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：一阶段投放器经 Session 静默释放与零图标隐身驻留

* **行为序列与强迫交互**：
  1. 受害者首先被诱导运行配对的一阶段投放器（`4bd98941`），后者调用 `PackageInstaller` 会话（`package_installer_session`）完成二阶段核心载荷 `WWVPN`（`com.irondev.lite`）的落地安装。
  2. `WWVPN` 在 `AndroidManifest.xml` 中未配置常规桌面启动入口（`Launchers=0`），安装后不在桌面显露独立应用图标，降低受害者事后排查与手动卸载的概率。
* **真实诱骗原话 / 界面文案**：原文及本阶段静态资产未披露一阶段外部引流话术。

#### 阶段 2：寄生开源 VPN 官网与系统通知催促完成配置

* **行为序列与强迫交互**：
  1. `WWVPN` 启动后在底层 WebView 尝试加载知名开源反审查工具官网 `https://amnezia.org/` 作为合法 VPN 服务外观掩护（在离线模拟器实测环境下背景呈现 `Webpage not available` / `net::ERR_INTERNET_DISCONNECTED`）。
  2. 同时，应用在设备顶部弹出持久化提示通知，以「完成设置才能正常运行」催促受害者进入后续授权步骤。
* **真实诱骗原话 / 界面文案**：

> **【应用顶部状态通知文案（本样本真机/模拟器实采）】**
> * `"Finish setup"` / `"WWVPN needs to complete setup to work properly."`（完成设置：WWVPN 需要完成设置才能正常运行。）
>
> **【应用内强迫启用与功能掩护文案（DEX / 资源实提）】**
> * `"%1$s won't work unless you enable Google Play services"`（除非您启用 Google Play 服务，否则 %1$s 将无法运行）
> * `"Screening an incoming call"`（正在筛选来电）

#### 阶段 3：跨页叠加催权卡片并强索默认短信、无障碍、通知与 VPN 权限

* **行为序列与强迫交互**：
  1. 在受害者界面底层，恶意应用展示以「SMS Access」为主题的引导卡片，声称访问资源必须授予短信权限，并提供醒目的 `Continue` 按钮驱动授权流转。
  2. 系统随即弹出 `Set WWVPN as your default SMS app?` 默认短信应用切换对话框（列出当前默认 `Messages` 与 `WWVPN` 单选项及 `Cancel` / `Set as default` 按钮），叠加顶部的 `WWVPN` 配置通知形成多模态交互压迫。
  3. 依据 DEX 行为原语与高敏组件声明，样本同步结合分步图文教学与「受限设置」跨页引导，陆续索取无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、通知监听（`NotificationListener`）与本地 VPN（`vpn_service_prepare` / `VpnService`）等高危权限。
* **真实诱骗原话 / 界面文案**：

> **【端内短信权限引导卡片文案（本样本真机/模拟器实采）】**
> * `"SMS Access"` / `"Required to access this resource"` / `"Continue"`（短信访问权限：访问此资源所需 / 继续）
>
> **【系统默认短信角色请求弹窗（由应用主动拉起，本样本实采）】**
> * `"Set WWVPN as your default SMS app?"`（是否将 WWVPN 设为您的默认短信应用？）

![阶段 3 实景（本机实拍）：WWVPN 运行期在离线加载 amnezia.org 错误页之上叠加触发 Set WWVPN as your default SMS app? 默认短信应用切换对话框与底部 SMS Access 引导卡片](../../../../assets/samples/android/99800101105d_emu_step1.png)

![阶段 3 实景（本机实拍）：WWVPN 顶部弹出 Finish setup 通知催促完成配置，同时叠加默认短信切换弹窗及 SMS Access 引导按钮](../../../../assets/samples/android/99800101105d_emu_step2.png)

#### 阶段 4：全局屏幕读取、锁屏 PIN 窃取与短信 OTP/银行凭据收割

* **行为序列与强迫交互**：
  1. 获取无障碍服务（`a11y_global_action`、`a11y_window_content`、`AccessibilityNodeInfo`）及默认短信/短信读取发送权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）后，木马可实时读取屏幕窗口内容并执行全局点击与界面操作。
  2. 结合锁屏凭据校验接口（`keyguard_pin_check`）、WebView JS 桥接注入（`webview_js_interface`）、已安装应用列表枚举（`QUERY_ALL_PACKAGES`）、通讯录读取（`READ_CONTACTS`）、来电筛选、通知监听及本地 VPN 流量接管，窃取受害者锁屏 PIN 码、短信一次性验证码（OTP）与银行账户凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对受害者的额外欺骗文案。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 静态结构实证**：
  * 样本为未加壳标准 APK，内置 1 个未加密 `classes.dex`（体积 `1,594,428` 字节，未命中商用加壳器特征）。
  * `AndroidManifest.xml` 明文声明高危权限与组件：`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`，以及 `NotificationListener` 与 `VpnService`。
* **DEX 敏感行为原语与家族对抗指纹**：
  * DEX 层静态命中 6 项核心劫持与控制原语：`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`package_installer_session`、`vpn_service_prepare`、`webview_js_interface`，并直接调用 `AccessibilityNodeInfo`。
  * **代码混淆与伪装特征**：采用俄系 `r_<12字符>` 混淆命名模板；DEX 字符串中混入 `hxxps://amnezia[.]org` 与 `hxxps://plus[.]google[.]com/` 提升合法性伪装，同时保留 `%1$s won't work unless you enable Google Play services` 强迫启用模板。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报道（本案为 MalwareBazaar 在野捕获单包实样解析）。
* **真实下载样本**：
  * MalwareBazaar 样本档案：[99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f](https://bazaar.abuse.ch/sample/99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f/)
  * 完整 SHA-256：`99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f`
  * 本地加密归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WWVPN-SpyRAT-Stage2_99800101105d_99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.zip`
  * 本地解包实样：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WWVPN-SpyRAT-Stage2_99800101105de2f9.apk`
