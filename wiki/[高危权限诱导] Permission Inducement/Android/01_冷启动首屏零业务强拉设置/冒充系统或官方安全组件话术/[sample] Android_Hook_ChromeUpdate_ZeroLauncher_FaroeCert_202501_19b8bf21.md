# [sample] Android Hook 仿冒 Chrome Update 零桌面图标银行木马实样（2025-01 · 19b8bf21）

* **攻击类型**：高危权限诱导 · 伪装 Chrome 浏览器更新侧载投放、未知来源安装拆盾与远控银行木马（Hook 家族）
* **活跃时间与地区**：2025-01-09 首次在野捕获（来源：`live_malwarebazaar`）；具体受害地区与感染量指标未在单包实样档案中披露
* **涉事软件与样本**：伪装应用名 `Chrome Update`；包名 `com.sobleuiac.ptskggnze`（`targetSdk=28`）；自签证书 `META-INF/FOOLISHS.RSA`（证书主题 `CN=foolishsleeping, O=foolishsleeping, C=FO`，法罗群岛）；恶意家族 `Hook`；声明能力涉及 33 项权限（原档案记载含无障碍服务、设备管理器、通知监听与实时 VNC 远控能力，但实样 `AndroidManifest.xml` 经加密保护无法静态明文解析）；SHA-256 `19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735`；体积 `5,582,002` 字节（原交付文件名 `04.apk`）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_19b8bf21956a_19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_19b8bf21956aed58.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造 Chrome 更新诱骗与引导入口

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 伪装为 `Chrome Update` 浏览器更新包，诱导受害者侧载下载安装。
  2. 经前置投放器或首次启动 WebView 引导页时，页面以“Chrome 浏览器已更新成功、需启用辅助服务才能继续使用”为名，分步引导用户点击底部蓝色 `CONTINUE` 按钮跳转系统设置。
* **真实诱骗原话 / 界面文案**：原文未披露本包加密载荷内解壳后的逐字动态话术；在同行为序列 WebView 假 Chrome 更新页机制参照中，界面呈现以下诱骗文案：

> **【同机制 WebView 假 Chrome 更新引导页界面文案（机制参照）】**
> * 标题与状态提示：`"Welcome to Chrome"` / `"Browser updated successfully"`（欢迎使用 Chrome / 浏览器已成功更新）
> * 正文引导：`"To use this application, click the \"Continue\" button and then enable Chrome services."`（要使用此应用，请点击“Continue”按钮并启用 Chrome 服务。）
> * 分步操作清单：`"1 Open settings"` → `"2 Select Accessibility"` → `"3 Slide the switch to enable"`（1 打开设置 → 2 选择无障碍 → 3 滑动开关以启用）
> * 主按钮：`"CONTINUE"`（继续）

![阶段 1 实景（同序列机制参照）：WebView 假 Chrome 更新页“Welcome to Chrome”，提示浏览器已更新成功并列出 Open settings、Select Accessibility、Slide the switch 三步指引及 CONTINUE 按钮](../../../../assets/samples/android/724a56172f40_apk_webview_overlay.png)

#### 阶段 2：安装未知来源拆盾与隐藏桌面入口

* **行为序列与强迫交互**：
  1. 在两阶段释放器投递路径中，一阶段应用伪造 Google Play 更新页面诱导点击 `Update`，随后在系统弹窗链中引导用户前往系统 `Install unknown apps`（允许安装未知应用）设置页开启 `Allow from this source` 开关，以完成二阶段核心载荷释放。
  2. 原档案记载该样本移除桌面启动入口（`launchers=0`，隐藏 `CATEGORY_LAUNCHER`），令应用安装后不在系统桌面显示图标，降低受害者察觉与手动卸载的概率。
* **真实诱骗原话 / 界面文案**：原文未披露本样本自绘安装引导的具体逐字话术；在同序列两阶段释放器参照流程中，伪造商店更新页宣称存在关键安全漏洞补丁，诱导用户点击更新并放行系统来源安装权限。

> **【同机制两阶段释放器伪造更新页界面文案（机制参照）】**
> * `"Update Available — To use this app, download the latest version."`（有可用更新 — 要使用此应用，请下载最新版本。）
> * `"Critical security vulnerability patch."`（关键安全漏洞补丁。）
> * 系统未知来源开关页：`"Install unknown apps"` / `"Allow from this source"`（安装未知应用 / 允许来自此来源）

![阶段 2 实景（同序列机制参照）：顶行伪装 Google Play“Update Available”更新页及 VPN“Connection request”弹窗，底行跳转系统“Install unknown apps”特殊访问页诱导开启“Allow from this source”开关](../../../../assets/samples/android/44f9d5c684fb_utg_storyboard.png)

#### 阶段 3：高危权限激活与持久化驻留

* **行为序列与强迫交互**：
  1. 原档案记载样本在运行阶段通过前置投放器或首次启动诱导开启无障碍服务、设备管理器与通知监听（原档案标注 33 项权限及三高危组件能力）。
  2. 在离线静态二进制核验中，由于 `AndroidManifest.xml` 经加密加壳保护无法解析，上述 `BIND_ACCESSIBILITY_SERVICE` 等权限及组件声明未能于静态明文中直接检出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：实时 VNC 远控与网银覆盖层窃密

* **行为序列与强迫交互**：
  1. 原档案记载样本在运行期解壳后激活 `Hook` 家族实时 VNC 远程控屏、手势注入、锁屏 PIN 窃取及银行覆盖层劫持能力。
  2. 包内嵌入 5 个长随机命名的 HTML 页面资产，用于运行期覆盖层或前端交互界面加载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加壳与 `AndroidManifest.xml` 加密对抗**：实测样本全包 `5,582,002` 字节，包含 `475` 个包内条目与 `5` 个 DEX 文件；主 `AndroidManifest.xml` 经过加密保护导致静态工具解析报错，静态明文域中未检出 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 字符串命中。
* **法罗群岛自签证书与随机包名**：包名 `com.sobleuiac.ptskggnze` 为随机双段字符拼接，与官方 `Google Chrome` 身份完全背离；签名证书为 `META-INF/FOOLISHS.RSA`，证书主题字段为 `CN=foolishsleeping, O=foolishsleeping, C=FO`。
* **长随机命名 HTML 资产隐藏**：包内实测嵌入 5 个长随机路径命名的 HTML 资产文件，例如 `assets/chigluntoujbobiwpeowurskopaeqpathmiphqin/sheizvonovblikivplufhushiwphiprogrumepke.html`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页分析报告（本篇为 `live_malwarebazaar` 在野捕获单包实样分析档案）
* **真实下载样本**：
  * `Hook` 实样（SHA-256：`19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735`，原交付名 `04.apk`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook_19b8bf21956a_19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_19b8bf21956aed58.apk`（另存：`corpus/samples/unpacked/19b8bf21956aed58/19b8bf21956aed58b1ba425824afd0e2bbb77dc9688f930360da87035c94b735.apk`）
