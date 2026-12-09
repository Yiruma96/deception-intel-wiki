# [sample] Coper / com.garden.iptvv 伪装 Tiktok18+ 诱导外部更新安装与 WebView 覆盖层样本（31b9511b）

* **攻击类型**：密码框诱导 / 高危权限诱导（Android `Coper / Octo` 家族银行木马变体，伪装成人应用市场诱导开启未知来源应用安装权限并内置 WebView 资产）
* **活跃时间与地区**：首次捕获 `2025-03-07 14:18:53`（实测分析日期 `2026-12-03`，比同包名 `13e53794` 样本早一日捕获）· 在野 Android 样本（原文未披露具体国家/省市分布与发案总量）
* **涉事软件与样本**：原始投递文件名 `Install-Pro.apk`；应用显示名 `Tiktok18+`；包名 `com.garden.iptvv`；归属家族 `Coper / Octo`；APK 体积 `22,680,040` B（6 个未加壳 DEX，`minSdk=23` / `targetSdk=35`，内嵌 5 份 HTML/JS WebView 资产）；权限共 10 项（含 `FOREGROUND_SERVICE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`）；核心组件含 `WebViewActivity`、`SettingsActivity`、`UpdateActivity` 及服务 `Worker`；SHA-256 `31b9511b3d9e5b891071ba6490eb8ed1d8bc197e74e641b96d8d32cdd064ede7`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_31b9511b3d9e_31b9511b3d9e5b891071ba6490eb8ed1d8bc197e74e641b96d8d32cdd064ede7.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_31b9511b3d9e5b89.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双态更新提示与外部来源安装权限诱导

* **行为序列与强迫交互**：
  1. 该变体与同包名 `13e53794` 共享 `Install-Pro.apk` 投递名及 `Tiktok18+`（`com.garden.iptvv`）伪装身份，安装后通过 `QUERY_ALL_PACKAGES` 枚举设备已装应用，并以 `FOREGROUND_SERVICE` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 保障后台持续运行。
  2. 仿真器两步实测捕捉到两个连续诱骗界面状态：初始状态（Step 1）顶部弹出深色 `"Update Service"` 通知横幅，同时全屏展示 `"Update status: Important"` 更新页并高亮蓝色 `"Update"` 按钮；即使顶部通知消失或被划除（Step 2），全屏更新页依然常驻提示用户必须允许从外部来源安装更新（触发 `REQUEST_INSTALL_PACKAGES` 授权流程）。
* **真实诱骗原话 / 界面文案**：

> **【通知横幅与全屏更新引导页面文案（本样本仿真器实采）】**
> * 顶部通知栏标题：`"Update Service"`（“更新服务”）
> * 顶部通知栏正文：`"The latest version of Tiktok18+ market is required for c.."`（“需要安装最新版 Tiktok18+ market 以继续……”）
> * 页面主标题：`"Update status: Important"`（“更新状态：重要”）
> * 诱导正文：`"Install the latest software update to keep your phone protected. To continue, you nedd to allow installation of updates from external sources."`（“安装最新软件更新以保护您的手机。若要继续，您需要允许从外部来源安装更新。”，原文拼写即为 `"nedd"`）
> * 操作按钮：`"Update"`（“更新”）

![阶段 1 实景 1（本样本仿真器实采）：顶部弹出深色 Update Service 通知横幅并伴随 Update status Important 全屏诱导页](../../assets/samples/android/31b9511b3d9e_emu_step1.png)

![阶段 1 实景 2（本样本仿真器实采）：通知横幅消退后仍持续常驻 Update status Important 更新引导页强迫用户点击 Update](../../assets/samples/android/31b9511b3d9e_emu_step2.png)

#### 阶段 2：前台目标监测与 WebView 账号口令覆盖层注入（同序列机制参照）

* **行为序列与强迫交互**：
  1. 样本内置 `com.garden.iptvv.WebViewActivity`、`SettingsActivity` 与 5 份本地 HTML/JS 资产，由后台 `com.garden.iptvv.Worker` 协同调度。
  2. 在 `Coper / Octo` 同序列覆盖层攻击流中，木马在感知目标应用切换至前台并接收远端 C2 下发的 HTML 注入载荷后，通过 `WebViewActivity` 弹出全屏伪造登录框截获账户凭证与登录密码（静态包内未直接暴露明文 C2 URL，以下为同序列机制参照）。
* **真实诱骗原话 / 界面文案**：

> **【WebView 覆盖层登录表单文案（同序列机制参照）】**
> * 表单标题：`"Hey, Login Now"`（“嘿，立即登录”）
> * 输入框占位符：`"Employee ID"`（“员工 ID” / 账号框）
> * 提交与辅助按钮：`"Next"`（“下一步”）、`"Forgot password?"`（“忘记密码？”）

![阶段 2 实景（同序列机制参照）：WebView 覆盖层在应用前台渲染全屏账号密码表单诱导提交登录凭据](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 3：二阶段银行卡号与 CVV 绑卡重验（同序列机制参照）

* **行为序列与强迫交互**：
  1. 套取登录口令后，同类覆盖层木马可进一步衔接卡密核验页，引导受害者填写银行卡号及安全码并点击 `"Continue"` 提交，从而完成账户接管与资金盗刷链条。
* **真实诱骗原话 / 界面文案**：

> **【二阶段银行卡信息核验覆盖层文案（同序列机制参照）】**
> * 页面标题：`"Enter card details"`（“输入银行卡详细信息”）
> * 卡组织徽标：American Express、VISA、MasterCard、Diners Club、Discover、JCB
> * 输入框占位符：`"Card number"`（“银行卡号”）
> * 提交按钮：`"Continue"`（“继续”）

![阶段 3 实景（同序列机制参照）：仿制银行卡信息填写覆盖层页面诱导输入卡号与支付校验信息](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包体结构与加壳状态**：
  * 体积 `22,680,040` B（约 21.6 MB），含 6 个未加壳 DEX 文件，无商用加壳特征；`minSdk=23`、`targetSdk=35`，未使用 Flutter 或 UniApp，内置 WebView HTML/JS 资产 5 份（较次日变体 `13e53794` 多出 2 份内嵌资产）。
* **核心组件拓扑（`com.garden.iptvv`）**：
  * **Activities**：`com.garden.iptvv.WebViewActivity`、`com.garden.iptvv.SettingsActivity`、`com.garden.iptvv.UpdateActivity`。
  * **Services**：`com.garden.iptvv.Worker`。
* **权限与外联静态边界**：
  * 清单共声明 10 项权限，关键高敏权限包括：`android.permission.FOREGROUND_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.REQUEST_INSTALL_PACKAGES`。
  * 未在 `AndroidManifest.xml` 中静态注册无障碍服务或 XML 配置文件；静态层未提取到明文外联 URL（可能经加密或存于原生层）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（31b9511b3d9e）](https://bazaar.abuse.ch/sample/31b9511b3d9e5b891071ba6490eb8ed1d8bc197e74e641b96d8d32cdd064ede7)
* **真实下载样本**：
  * SHA-256：`31b9511b3d9e5b891071ba6490eb8ed1d8bc197e74e641b96d8d32cdd064ede7`
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_31b9511b3d9e_31b9511b3d9e5b891071ba6490eb8ed1d8bc197e74e641b96d8d32cdd064ede7.zip`
  * 本地样本总库载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_31b9511b3d9e5b89.apk`
