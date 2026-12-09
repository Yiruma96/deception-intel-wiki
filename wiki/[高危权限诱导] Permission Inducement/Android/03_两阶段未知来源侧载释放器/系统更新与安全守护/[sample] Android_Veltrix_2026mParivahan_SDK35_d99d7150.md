# [sample] Android 15 Veltrix 伪装印度交通罚款应用 NxtGen mParivahan 窃密木马样本（d99d7150：零无障碍与纯内存 DEX 加载）

* **攻击类型**：Android 仿冒政务应用 Dropper 与纯内存银行窃密木马（`Veltrix-mParivahan` 家族 · 面向 Android 15 (`targetSdk=35`) 彻底放弃静态无障碍服务声明 + 伪装印度官方交通应用 `NxtGen mParivahan` 与 `Google Play` 假更新加载页 + `InMemoryDexClassLoader` 纯内存释放窃密载荷 + `VpnService` 会话劫持窃取网银凭据与短信 OTP）
* **活跃时间与地区**：2026 年 12 月 3 日实时捕获 · 针对印度地区车主及移动网银用户（仿冒印度道路交通与公路部官方交通违章查询应用 `NxtGen mParivahan`；本档案为单体在野 APK 静态逆向与本地页面提取实样，未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`NxtGen mParivahan`（原始分发文件名 `mParivahan_googleapk16.apk`，页面内同时冒充 `Google Play` 更新校验卡片）
  * 包名与基础信息：`rhke9.t2u2y.alt6y.lehht`（`targetSdkVersion` 35 / Android 15，体积 `12,216,497` 字节；一阶段壳 `classes.dex` 仅 `14,872` 字节，仅含壳类 `Lbrd/fcrt/Usuok;`，其余高熵加密载荷藏于 `assets/` 下随机长文件名资产中）
  * 恶意家族：`Veltrix-mParivahan`
  * 签名证书主体：`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`（NP 管理器默认通用签名证书）
  * 权限与组件声明：`AndroidManifest.xml` 实测含 15 项 `android.permission.*` 声明（按 `<uses-permission>` 口径计 14 项），**零无障碍服务声明**；包含 `BIND_VPN_SERVICE`（VPN 服务组件 `com.mobile.core.service.Braeoabse`）、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`POST_NOTIFICATIONS`、`FOREGROUND_SERVICE`、`USE_BIOMETRIC`、`RECEIVE_BOOT_COMPLETED`、`SCHEDULE_EXACT_ALARM`、`INTERNET`、`ACCESS_NETWORK_STATE`、`ACCESS_WIFI_STATE`、`CHANGE_WIFI_STATE`、`VIBRATE`；DEX 明文命中 `dalvik.system.InMemoryDexClassLoader`、`dalvik.system.DexClassLoader` 与 `AssetManager`/`Cipher` 解密调用链
  * 样本哈希与本地归档：`SHA-256: d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Veltrix-mParivahan_d99d71501fda2ace.apk`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Veltrix-mParivahan_d99d71501fda_d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.zip`；本地解包归档：`诱骗类调研wiki/corpus/samples/unpacked/d99d71501fda2ace/d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印度官方交通应用 `NxtGen mParivahan` 侧载分发

* **行为序列与强迫交互**：
  1. 攻击者以印度车主高频使用的交通违章查询与电子驾照应用 `"NxtGen mParivahan"` 为诱饵，将 APK 命名为 `mParivahan_googleapk16.apk`（包名 `rhke9.t2u2y.alt6y.lehht`，使用 NP 管理器江苏南京默认证书签名）通过消息群组或仿冒政务下载页诱导侧载安装。
  2. 为规避 Android 15（`SDK 35`）对侧载应用开启“受限设置”与无障碍服务的强拦截策略，该样本彻底放弃声明 `BIND_ACCESSIBILITY_SERVICE`，转而仅申请 14 项常规及安装/使用情况权限以降低安装阶段拦截率。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用与分发文件名】**
> * `"NxtGen mParivahan"`（分发文件名 `mParivahan_googleapk16.apk`）

#### 阶段 2：伪造 `Google Play` 更新卡片与黑屏安装加载页诱导

* **行为序列与强迫交互**：
  1. 应用启动后不提供任何真实的交通违章查询功能，而是先由内嵌 `WebView` 加载 `assets/main_ui.html`，界面顶部伪造绿色圆点与 `"Google Play"` 徽标，主标题提示 `"Update Available"`，声称检测到 `NxtGen mParivahan` 新版本并标注 `"Latest version • Verified • Safe to install"`（最新版本 • 已验证 • 可安全安装）诱导用户点击蓝色 `"Update"` 按钮（通过 JS 接口调用 `window.Android.onUpdateClicked()`）。
  2. 用户点击更新按钮后，界面切换至暗黑主题加载页 `assets/installer_ui.html`，居中显示蓝色旋转加载圆环、`"Installing app…"`、`"Preparing update..."` 及进度条 `0%`（由宿主调用 `window.setInstallProgress()` 驱动进度并切换为 `"Finishing installation..."`），在视觉上伪装成后台正在完成官方应用更新，实则借此窗口掩护二阶段加载与安装。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Google Play 更新提示卡片文案（`assets/main_ui.html`）】**
> * `"Google Play"`
> * `"Update Available"`（有可用更新）
> * `"A new version of NxtGen mParivahan is available.\nInstall update to continue."`（NxtGen mParivahan 有新版本可用。\n安装更新以继续。）
> * `"Latest version • Verified • Safe to install"`（最新版本 • 已验证 • 可安全安装）
> * `"Update"`（更新）
>
> **【黑屏假安装进度页文案（`assets/installer_ui.html`）】**
> * `"Installing app…"`（正在安装应用…）
> * `"Preparing update..."`（正在准备更新…）
> * `"0%"` / `"Finishing installation..."`（正在完成安装…）

![阶段 2 实景（本样本包内 HTML 提取画面）：全黑背景居中展示旋转加载圆环、“Installing app…”与“Preparing update...”提示文字，下方进度条显示 0%](../../../../assets/samples/android/d99d71501fda_apk_webview_overlay.png)

#### 阶段 3：`InMemoryDexClassLoader` 纯内存解密装载与 `VpnService` 劫持

* **行为序列与强迫交互**：
  1. 进程冷启动或用户触发更新流程时，一阶段壳类 `brd.fcrt.Usuok`（`Application`）读取 `assets/` 目录下的加密载荷文件（如 `assets/UTuLLihc8jeIv1lA9NSnupoDfkGJKoOY8owzxEOhyQsegLQRrQ` 等高熵随机命名资产），在内存中经密码学接口（`Key`、`AlgorithmParameterSpec`）解密后，直接调用 `dalvik.system.InMemoryDexClassLoader`（及 `DexClassLoader` 兜底）在内存中动态加载二阶段恶意 DEX，避免敏感载荷明文落盘。
  2. 随后样本可借助 `REQUEST_INSTALL_PACKAGES` 投递二阶段木马，或启动内置 `VpnService` 服务组件 `com.mobile.core.service.Braeoabse` 接管设备本地网络流量，并结合 `PACKAGE_USAGE_STATS` 与 `QUERY_ALL_PACKAGES` 感知前台运行的银行与支付应用。
* **真实诱骗原话 / 界面文案**：本阶段纯内存解密装载及 `VpnService` 服务注册在后台静默或通过系统 VPN 授权弹窗触发，静态未明文披露额外界面引导文案。

#### 阶段 4：诱导输入银行凭据、银行卡详情与短信 OTP 窃取

* **行为序列与强迫交互**：
  1. 二阶段内存载荷或关联投放应用配合交通违章罚款支付或假更新验证借口，弹出仿冒网银登录页或银行卡支付表单，诱骗受害者输入银行账户凭据、银行卡号、有效期、CVV 以及手机验证码。
  2. 结合 `VpnService` 会话拦截及二阶段组件对短信 OTP 的窃取，攻击者得以完整拼接被害人的网银认证与卡密信息并实施异地盗刷。
* **真实诱骗原话 / 界面文案**：二阶段网银与交通罚款窃密表单封装于加密资产及内存中动态加载，一阶段明文资产中未直接暴露对应银行或卡密表单 HTML 原文。

![阶段 4 实景（同序列真机参照）：WebView 全屏账号登录覆盖层示例（来自 Chameleon 样本实采：画面显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接，第 6 帧跳转至“Document”标题与蓝色三人图标页，用于对照说明前台切入银行应用时渲染伪造登录表单的窃密形态）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列实样提取参照）：银行卡信息窃取 WebView 覆盖层示例（画面显示白底网页“Enter card details”标题、American Express / Visa / MasterCard / Diners Club / Discover / JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应交通违章假付费或二阶段银行卡密核验窃取页面）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **Android 15 零无障碍精简权限与纯内存 DEX 加载**：
  * 明文 `classes.dex` 体积仅 `14,872` 字节，除 Android 基础库引用外仅含壳类 `Lbrd/fcrt/Usuok;`，静态 DEX 中完全不包含 `Braeoabse` 或银行窃密业务代码；真实载荷加密存放于 `assets/` 下的随机长文件名二进制块（如 `assets/UTuLLihc8jeIv1lA9NSnupoDfkGJKoOY8owzxEOhyQsegLQRrQ`、`assets/gPwzSBrQCQBjaWl6dtE1nndNchQCLublwTxn3Kss3ccPYgl`、`assets/DhCiUGsApaAMJBHMSJpfmXGxZAMgIeBzHRsATUirjjtaVa` 等），运行时经 `AssetManager` 读取解密并由 `dalvik.system.InMemoryDexClassLoader` 直接装载。
* **明文伪造 `Google Play` 更新与假安装进度 HTML/JS**：
```html
<!-- assets/main_ui.html 关键欺骗结构与 JSBridge 调用 -->
<div class="badge"><span class="dot"></span> Google Play</div>
<h1>Update Available</h1>
<p>A new version of NxtGen mParivahan is available.\nInstall update to continue.</p>
<div class="meta">Latest version &nbsp;•&nbsp; Verified &nbsp;•&nbsp; Safe to install</div>
<button id="update-btn" type="button" onclick="startUpdate()">Update</button>
<script>
  function startUpdate() {
    try {
      if (window.Android && typeof window.Android.onUpdateClicked === "function") {
        window.Android.onUpdateClicked();
      }
    } catch (e) {}
  }
</script>
```
```html
<!-- assets/installer_ui.html 动态进度欺骗片段 -->
<h1>Installing app…</h1>
<p id="install-status">Preparing update...</p>
<div class="pct" id="pct">0%</div>
<script>
  window.setInstallProgress = function (value) {
    var pct = Math.max(0, Math.min(100, Number(value) || 0));
    /* 更新 #fill 宽度与 #pct 百分比文本，>=100% 时切换为 "Finishing installation..." */
  };
</script>
```
* **核心代码与组件锚点**：
  * `brd.fcrt.Usuok`（`classes.dex`）：壳 `Application` 入口，调用 `AssetManager`、`Cipher` 与 `InMemoryDexClassLoader` 纯内存释放二阶段 DEX。
  * `com.mobile.core.service.Braeoabse`：`AndroidManifest.xml` 中声明绑定 `BIND_VPN_SERVICE` 的本地 VPN 服务。
  * `assets/main_ui.html` & `assets/installer_ui.html`：伪造 `Google Play` 更新卡片与暗色假安装加载页。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为单体在野 Android APK 样本的静态逆向与载荷提取记录（无新增独立外网网页报道）；关联主事件档案：[[事件] 印度假RTO_eChallan与mParivahan交通违章罚款APK借NP混淆与VPN会话劫持窃取网银凭据与OTP](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] 印度假RTO_eChallan与mParivahan交通违章罚款APK借NP混淆与VPN会话劫持窃取网银凭据与OTP.md)
* **真实下载样本**：
  * `SHA-256: d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Veltrix-mParivahan_d99d71501fda2ace.apk` ｜ `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Veltrix-mParivahan_d99d71501fda_d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.zip`
  * 本地解包与原始归档路径：[d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d99d71501fda2ace/d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.apk) ｜ [d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.zip)
* 原归档未附外部网页报道 URL（本档案依据既有事件档案及本地在野样本实测逆向材料整理）。
* **实样 `Veltrix-mParivahan`（`mParivahan_googleapk16.apk`）**（来源池：`MalwareBazaar_Live`，首次捕获 `2026-12-03`）
* 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Veltrix-mParivahan_d99d71501fda_d99d71501fda2ace6b9deaa372dd1f2278c54bd5466e3b96e16bc025048e3fa9.zip`
* 样本总库解包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Veltrix-mParivahan_d99d71501fda2ace.apk`
