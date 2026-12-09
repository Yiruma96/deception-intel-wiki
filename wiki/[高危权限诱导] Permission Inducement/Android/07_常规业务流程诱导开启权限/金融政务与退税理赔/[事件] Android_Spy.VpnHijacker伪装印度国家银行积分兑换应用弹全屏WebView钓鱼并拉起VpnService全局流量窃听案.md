# [事件] Android_Spy.VpnHijacker伪装印度国家银行积分兑换应用弹全屏WebView钓鱼并拉起VpnService全局流量窃听案

* **攻击类型**：高危权限诱导 · 仿冒银行/政务应用侧载、全屏 WebView 钓鱼与 `VpnService` 全局流量劫持
* **活跃时间与地区**：2025 年 10 月披露（关联在野变种捕获至 2026 年 12 月）· 印度 · 针对印度国家银行（SBI）及交通政务应用用户，具体感染规模原文未披露
* **涉事软件与样本**：
  * 恶意家族：`Android/Spy.VpnHijacker.A`（关联在野变种家族：`Veltrix`）
  * 伪装应用与文件名：`YONO SBI` / `SBI Reward Points`；关联本地实样伪装为 `Mparivahan NextGen`（交付名 `mParivahan_apkstore67.apk`，包名 `gxq3.tzoaqf.yncic.oaybk`，`targetSdk=35`）
  * 签名证书：本地实样使用高频复用的 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国` 证书
  * 关键权限与接口：`BIND_VPN_SERVICE`（`VpnService`）、`REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`（关联实样零无障碍声明）
  * 本地关联样本 SHA-256：`6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665`（本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix_6c7ef8fcfa14_6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix_6c7ef8fcfa14fbfc.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者接管并劫持目标信任的 WhatsApp 群组，篡改群组身份信息后在群内发布恶意下载链接，诱导成员安装所谓的银行应用重要更新包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者接管 WhatsApp 群组并更改群组身份后发布链接，催促群成员下载看似属于银行应用的重要更新程序。

#### 阶段 2：诱导进入与下载/侧载

* **行为序列与强迫交互**：
  1. 受害者点击链接下载并侧载恶意 APK，启动后立即看到高度仿冒印度国家银行移动客户端 `"YONO SBI"` 品牌的伪装安装界面，以此降低防备并引导继续操作。
  2. 在同类型关联在野实样（`Veltrix` / `6c7ef8fcfa14`）中，应用内嵌高仿 Google Play 商店风格的 `"Update Available"` 更新诱导页（伪装印度交通政务应用 `"Mparivahan NextGen"`），以安全补丁名义诱导用户点击蓝色 `"UPDATE"` 按钮触发后续加载与授权。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用品牌标识】**
> * `"YONO SBI"`（印度国家银行官方手机银行品牌）
>
> **【关联实样（6c7ef8fcfa14）内嵌仿 Google Play 更新界面文案】**
> * `"Google Play"` / `"Update Available"` / `"To use this app, download the latest version."`（Google Play / 有可用更新 / 要使用此应用，请下载最新版本。）
> * `"Mparivahan NextGen"` / `"Everyone • 10.1 MB"` / `"4.7"` / `"3.12M reviews"`
> * `"What's new"` / `"We're always making changes and improvements to this app. To make sure you don't miss a thing, just keep your Updates turned on."` / `"• Bug fixes and performance improvements. • Critical security vulnerability patch."`（更新内容 / 我们一直在改进此应用。为确保不错过任何内容，请保持更新开启。/ 错误修复与性能优化、关键安全漏洞补丁。）
> * 按钮文本：`"MORE INFO"` / `"UPDATE"`（更多信息 / 更新）

![阶段 2 实景（本机实拍）：关联 Veltrix 实样内嵌仿 Google Play“Mparivahan NextGen”更新诱导页面](../../../../assets/samples/android/6c7ef8fcfa14_apk_webview_overlay.png)

#### 阶段 3：端内强迫交互与权限授权 / 凭据输入

* **行为序列与强迫交互**：
  1. 伪装安装流程结束后，木马立即全屏拉起内嵌 `WebView`，渲染像素级复刻 `"SBI Reward Points"` 登录门户的钓鱼页面，诱导用户输入网银用户名、密码与手机号码。
  2. 在前台展示钓鱼页面的同时，后台混淆线程同步调用 Android 原生 `VpnService` 构建虚拟专用网络并触发系统级 VPN 连接授权确认框，诱导用户在核验语境下点击放行。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼 WebView 页面身份与输入提示】**
> * `"SBI Reward Points"`（伪装 SBI 奖励积分登录门户，提示输入用户名、密码与手机号）

#### 阶段 4：窃密、盗刷与收割

* **行为序列与强迫交互**：
  1. 一旦用户确认 VPN 授权，木马即将设备全部应用的出站网络流量路由至恶意虚拟网卡隧道，实现覆盖浏览、聊天与各类应用数据的设备级中间人（MitM）全局窃听，并与钓鱼采集的网银凭据共同用于后续账户侵占。
  2. 样本内置沙箱环境检测逻辑，在自动化分析沙箱（如 Any.Run、Hybrid Analysis）中运行时保持休眠、不发起恶意出站连接，仅在真实受害者设备上激活完整窃听与回传链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高危行为概念与架构抽象**：
  * **全局流量劫持架构**：通过混淆后台线程调用 `VpnService` 建立默认全路由隧道（覆盖全网段流量），在不依赖高噪音无障碍权限的情况下完成全机应用流量拦截。
  * **多层静态混淆与反分析**：`Android/Spy.VpnHijacker.A` 故意破坏 APK ZIP 文件头致使常规逆向工具抛出 `ZipException`；代码层采用短符号重命名（如 `A.a`、`i.C0183g`）、基于数组编码的运行时字符串解密以及控制流平坦化。
  * **环境感知与休眠规避**：在动态沙箱中主动抑制恶意网络外联以隐藏真实 C2 地址。
  * **关联 `Veltrix` 实样（`6c7ef8fcfa14`）静态特征**：面向 `targetSdk=35`（Android 15），清单精简至 15 项权限且完全放弃 `AccessibilityService` 声明以规避受限设置拦截，转而声明 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES` 与 `PACKAGE_USAGE_STATS`；内嵌 `assets/main_ui.html` 与 `assets/installer_ui.html` 伪装页面，主 DEX 极小（14,900 字节）并通过 `InMemoryDexClassLoader` 在内存中动态解密加载二阶段载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Deconstructing a Stealthy Android Trojan Android/Spy.VpnHijacker: Phishing WebView and VpnService Wiretap - Medium](https://medium.com/@sohankanna/deconstructing-a-stealthy-android-trojan-a-case-study-in-phishing-and-evasion-3b8a00ed18d3)
* **真实下载样本**：
  * 关联 `Veltrix` 实样（`live_malwarebazaar`，`2026-12-03`）｜完整 SHA-256：`6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665` ｜ 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix_6c7ef8fcfa14_6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix_6c7ef8fcfa14fbfc.apk`
