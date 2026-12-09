# [sample] Coper 家族伪装 TikTok18+ 的移动网银覆盖层木马（com.vwlantest93doodleoverlay / b61b36bf）

* **攻击类型**：密码框诱导 · 移动网银 WebView 覆盖层窃密与短信拦截（Mobile Banking Overlay Phishing）
* **活跃时间与地区**：首次捕获于 2025-07-18 14:25:39（MalwareBazaar 标注样本关联地区标签 `TUR` 土耳其）· 原始样本文件体积 9,238,861 字节（未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与文件名：`TikTok18+`（`TikTok18+.apk`）
  * 应用包名：`com.vwlantest93doodleoverlay`（`minSdk=28` / `targetSdk=33`，已签名 `signed`）
  * 恶意家族与关联标签：`Coper` / `Octo` / `Octo2` / `download-playservice-world`
  * 高危权限（共声明 25 项权限，关键高危权限含）：`android.permission.CALL_PHONE`、`android.permission.FOREGROUND_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.READ_SMS`、`android.permission.RECEIVE_SMS`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.SEND_SMS`
  * 样本 SHA-256：`b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0`
  * 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_b61b36bfd72e_b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_b61b36bfd72e3411.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱饵分发与侧载伪装

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷打包为名为 `TikTok18+.apk` 的安装包（标签含 `download-playservice-world`，包名却为测试样式字符串 `com.vwlantest93doodleoverlay`），借热门短视频成人/修改版应用噱头诱导受害者从非官方渠道下载侧载。
  2. 安装后应用申报 `QUERY_ALL_PACKAGES` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 权限，为后续枚举设备内已安装的网银/金融类应用并维持后台长期驻留做准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：后台驻留与目标应用切换监测铺垫

* **行为序列与强迫交互**：
  1. Coper / Octo 家族通常借助 `FOREGROUND_SERVICE` 长期驻留后台，并配合包列表查询能力持续识别设备上的网银或支付类目标应用；在典型家族攻击序列中，攻击端会先引导用户开启 Android 无障碍服务，以便实时捕捉目标网银应用切入前台的窗口切换事件。
  2. 值得注意的是，在当前样本 `b61b36bfd72e` 的静态 `AndroidManifest.xml` 取证中，未直接声明静态无障碍服务及 XML 配置文件（`是否注册无障碍服务/权限: False`），表明该外层载荷或通过动态加载、伴生组件或精简后的服务/活动组件触发后续流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（同行为序列系统无障碍诱导参照）：Android 无障碍列表引导与完整设备控制授权弹窗流转示意图](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：目标应用切前台触发全屏 WebView 登录覆盖层

* **行为序列与强迫交互**：
  1. 该样本内置 WebView 及 HTML/JS 资产（实测内嵌 10 份 HTML/JS 资产），字符串集中命中 `accessibility`、`update`、`password`、`pin`、`otp`、`wallet`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`credit` 等典型钓鱼关键词。
  2. 按 Coper / Octo 家族常规攻击流，当受害者打开目标网银或金融应用时，恶意程序即时在目标应用上方压栈全屏 WebView 登录覆盖层，仿冒登录或会话超时重登表单，诱导受害者输入账号、登录口令或 PIN 码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档摘要记载该序列的诱导话术主题为移动网银账户登录与会话超时重登核验提示，诱导受害者在伪造 WebView 登录表单中输入账号密码或 PIN 码（样本本身未捕获运行时动态下发的具体银行 HTML 逐字文本）。

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层参照）：展示仿冒登录框“Hey, Login Now”标题、输入栏与“Next”按钮（以及“Forgot password?”链接）的全屏覆盖态流转](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：二阶段卡密信息套取与短信 OTP 拦截收割

* **行为序列与强迫交互**：
  1. 在受害者提交第一阶段账号口令后，同序列网银覆盖层木马常串联二阶段银行卡核验页面，进一步索取卡号、有效期、CVV 等支付凭据；本样本语义关键词亦同时覆盖 `pin`、`otp`、`bank`、`credit`、`wallet`、`seed` 等凭据类型。
  2. 与此同时，样本申请的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 与 `CALL_PHONE` 权限可在受害者毫不知情的情况下拦截或外发银行短信验证码（OTP）及通话信令，配合窃取的账密与卡密完成账户接管与资金盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：白底网页展示“Enter card details”标题、多卡组织图标、“Card number”输入框与蓝色“Continue”按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包结构与组件拓扑**：
  * 基础元数据：`TikTok18+.apk`，包名 `com.vwlantest93doodleoverlay`，`minSdk=28`，`targetSdk=33`，非 Flutter（`libapp.so=False`）、非 UniApp（`UniApp=False`），内置 WebView 与 10 份 HTML/JS 资产，静态检测为未加壳标准 APK。
  * 混淆后的核心 Activities（前 9 个提取项）：
    * `com.vwlantest93doodleoverlay.xma2axmOd9Y`
    * `com.vwlantest93doodleoverlay.tsjwBo`
    * `com.vwlantest93doodleoverlay.tviUsHMnG`
    * `com.vwlantest93doodleoverlay.lrC8QWRGRUI`
    * `com.vwlantest93doodleoverlay.tyqAaa4N`
    * `com.vwlantest93doodleoverlay.kwpv2e`
    * `com.vwlantest93doodleoverlay.wa4RG9`
    * `com.vwlantest93doodleoverlay.hZmxoIX`
    * `com.vwlantest93doodleoverlay.wqqA6tVaK4`
  * 混淆后的核心 Services（前 7 个提取项）：
    * `com.vwlantest93doodleoverlay.ztRe6e6`
    * `com.vwlantest93doodleoverlay.vjohUKj7J9DP`
    * `com.vwlantest93doodleoverlay.bcfnc70CJN`
    * `com.vwlantest93doodleoverlay.wxPZqrTA`
    * `com.vwlantest93doodleoverlay.zmdo5WAO2xe`
    * `com.vwlantest93doodleoverlay.kydo0GP`
    * `com.vwlantest93doodleoverlay.pjcR666yYCr`
* **外联 URL 模板与敏感语义关键词**：
  * 样本内提取的 SDK/外联 URL 格式化模板（前 15 条，含归因/配置拉取类接口特征）：
    * `https://%sadrevenue.%s/api/v2/generic/v6.14.1/android?app_id=`
    * `https://%sadrevenue.%s/api/v2/log/AdImpression/v6.14.1/android?app_id=`
    * `https://%sapp.%s`
    * `https://%sars.%s/api/v2/android/validate_subscription?app_id=`
    * `https://%sars.%s/api/v2/android/validate_subscription_v2?app_id=`
    * `https://%sattr.%s/api/v`
    * `https://%scdn-%ssettings.%s/android/v1/%s/settings`
    * `https://%scdn-%stestsettings.%s/android/v1/%s/settings`
    * `https://%sconversions.%s/api/v`
    * `https://%sdlsdk.%s/v1.0/android`
    * `https://%sgcdsdk.%s/install_data/v5.0`
    * `https://%simpression.%s`
    * `https://%sinapps.%s/api/v`
    * `https://%slaunches.%s/api/v`
    * `https://%smonitorsdk.%s/api/remote-debug/v2.0?app_id=`
  * 诱骗语义关键词命中：`accessibility`、`update`、`password`、`pin`、`otp`、`wallet`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`credit`。未检出 TRC-20 地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0）](https://bazaar.abuse.ch/sample/b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0/)
* **真实下载样本**：
  * MalwareBazaar 链接：[https://bazaar.abuse.ch/sample/b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0/](https://bazaar.abuse.ch/sample/b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0/)
  * 完整 SHA-256：`b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_b61b36bfd72e_b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_b61b36bfd72e3411.apk`（原归档目录：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b61b36bfd72e3411\b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.apk` 与 `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b61b36bfd72e3411c7950703908bbe5943c3ec6b0829da365b63fafe287189d0.zip`）
