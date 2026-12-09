# [sample] Coper / com.garden.iptvv 伪装 Tiktok18+ 诱导外部安装更新与 WebView 覆盖层窃密样本（13e53794）

* **攻击类型**：密码框诱导 / 高危权限诱导（Android `Coper / Octo` 家族银行木马 Dropper/覆盖层载荷，伪装成人应用市场诱导开启未知来源应用安装权限并具备 WebView 覆盖层窃密结构）
* **活跃时间与地区**：首次捕获 `2025-03-08 14:32:16`（实测分析日期 `2026-12-03`）· 在野 Android 样本（原文未披露具体国家/省市分布与发案总量）
* **涉事软件与样本**：原始投递文件名 `Install-Pro.apk`；应用显示名 `Tiktok18+`；包名 `com.garden.iptvv`；归属家族 `Coper / Octo`；APK 体积 `22,803,149` B（6 个未加壳 DEX，`minSdk=23` / `targetSdk=35`，内嵌 3 份 HTML/JS WebView 资产）；权限共 10 项（含 `FOREGROUND_SERVICE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`）；核心组件含 `WebViewActivity`、`SettingsActivity`、`UpdateActivity` 及服务 `Worker`；SHA-256 `13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_13e537945c4c_13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_13e537945c4c4cd7.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 `Tiktok18+` 与强迫开启未知来源应用安装权限

* **行为序列与强迫交互**：
  1. 样本以 `Install-Pro.apk` 为载体投递，安装后桌面图标及应用名伪装为 `Tiktok18+`（包名 `com.garden.iptvv`），利用 `QUERY_ALL_PACKAGES` 探测本机已安装应用，并申请 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `FOREGROUND_SERVICE` 以维持后台存活。
  2. 仿真器实测运行后，`UpdateActivity` 立即全屏弹出重要更新警示页，同时顶部挂出 `"Update Service"` 系统通知，宣称需安装 `Tiktok18+ market` 最新版并保护手机安全，要求用户点击蓝色 `"Update"` 按钮进入设置允许安装外部来源更新（对应 `REQUEST_INSTALL_PACKAGES` 权限），借此实现后续恶意载荷下发与安装。
* **真实诱骗原话 / 界面文案**：

> **【应用内更新引导界面与通知栏文案（本样本仿真器实采）】**
> * 顶部通知栏标题：`"Update Service"`（“更新服务”）
> * 顶部通知栏正文：`"The latest version of Tiktok18+ market is required for c.."`（“需要安装最新版 Tiktok18+ market 以继续……”）
> * 页面主标题：`"Update status: Important"`（“更新状态：重要”）
> * 诱导正文：`"Install the latest software update to keep your phone protected. To continue, you nedd to allow installation of updates from external sources."`（“安装最新软件更新以保护您的手机。若要继续，您需要允许从外部来源安装更新。”，原文拼写即为 `"nedd"`）
> * 操作按钮：`"Update"`（“更新”）

![阶段 1 实景（本样本仿真器实采）：UpdateActivity 全屏显示 Update status Important 并提示允许外部来源更新，顶部伴随 Update Service 通知](../../assets/samples/android/13e537945c4c_emu_step1.png)

#### 阶段 2：前台目标监测与 WebView 账号口令覆盖层注入（同序列机制参照）

* **行为序列与强迫交互**：
  1. 样本内置 `com.garden.iptvv.WebViewActivity` 与 3 份本地 HTML/JS 资产，配合后台 `com.garden.iptvv.Worker` 服务运行。
  2. 按照 `Coper / Octo` 同序列覆盖层木马行为模式，当受害者将目标金融/登录应用切换至前台，且远端 C2 下发对应目标 HTML 注入包时，木马即借助 `WebViewActivity` 在原应用上方瞬时压栈渲染全屏登录表单，窃取账号与登录密码（注：静态字节未提取到明文 C2 URL，以下为同序列 WebView 登录覆盖层机制参照）。
* **真实诱骗原话 / 界面文案**：

> **【WebView 覆盖层登录表单文案（同序列机制参照）】**
> * 表单标题：`"Hey, Login Now"`（“嘿，立即登录”）
> * 输入框占位符：`"Employee ID"`（“员工 ID” / 账号框）
> * 提交与辅助按钮：`"Next"`（“下一步”）、`"Forgot password?"`（“忘记密码？”）

![阶段 2 实景（同序列机制参照）：Chameleon/WebView 覆盖层以全屏登录表单诱导受害者输入账户凭据与口令](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 3：二阶段银行卡号与 CVV 绑卡重验（同序列机制参照）

* **行为序列与强迫交互**：
  1. 在套取登录账号与口令后，移动网银覆盖层木马常继续串联二阶段卡密核验网页覆盖层，在白底页面中展示多家卡组织徽标，要求受害者输入银行卡号及安全校验信息并点击 `"Continue"`，完成资金盗刷所需的完整支付凭据拼图。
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
  * 体积 `22,803,149` B（约 21.7 MB），含 6 个未加壳 DEX 文件，无商用加壳特征；`minSdk=23`、`targetSdk=35`，未使用 Flutter 或 UniApp，内置 WebView HTML/JS 资产 3 份。
* **核心组件拓扑（`com.garden.iptvv`）**：
  * **Activities**：`com.garden.iptvv.WebViewActivity`、`com.garden.iptvv.SettingsActivity`、`com.garden.iptvv.UpdateActivity`。
  * **Services**：`com.garden.iptvv.Worker`。
* **权限与外联静态边界**：
  * 清单共声明 10 项权限，关键高敏权限包括：`android.permission.FOREGROUND_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.REQUEST_INSTALL_PACKAGES`。
  * 未在 `AndroidManifest.xml` 中静态注册无障碍服务或对应 XML 配置文件；静态层未提取到明文外联 URL（可能经加密或存于原生层/运行时解密）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（13e537945c4c）](https://bazaar.abuse.ch/sample/13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56)
* **真实下载样本**：
  * SHA-256：`13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56`
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_13e537945c4c_13e537945c4c4cd720ee5d2f2de723ecb6c9a6f09760b47a4ffd3212e0430d56.zip`
  * 本地样本总库载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_13e537945c4c4cd7.apk`
