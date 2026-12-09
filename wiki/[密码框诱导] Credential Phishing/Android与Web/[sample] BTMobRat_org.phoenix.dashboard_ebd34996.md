# [sample] BTMobRat 伪装「Cine TV」无障碍监听与 WebView 银行覆盖窃密样本（org.phoenix.dashboard / ebd34996）

* **攻击类型**：密码框诱导 · 移动网银覆盖层木马（BTMobRat 家族，诱导授予 Android 无障碍服务与悬浮窗权限，侦测目标应用切前台并压栈渲染高仿 WebView 登录与卡密覆盖层）
* **活跃时间与地区**：2026-12-02 06:34:36 首次捕获（样本分析日期 2026-12-03） · 关联地区标签含 `BR`（巴西） · 单包实样未披露具体发案数、感染量与涉案金额
* **涉事软件与样本**：伪装应用名称 `Cine TV`（二阶段样本文件名 `CineTv18_BTMOB_stage2_ebd34996a2cc.apk`）；包名 `org.phoenix.dashboard`；恶意家族 `BTMobRat`（标签：`apk, Banker, BR, BTMOB, BTMobRat, RAT, signed`）；签名状态为已签名（`signed`，具体证书未披露）；明文外联 C2 未在 DEX 中直接提取（可能加密或存于原生 SO）；高危权限 Manifest 共声明 21 项（核心含 `android.permission.SYSTEM_ALERT_WINDOW`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.FOREGROUND_SERVICE`、`android.permission.CAMERA` 及 DEX/Manifest 命中的 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`）；SHA-256：`ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2`（本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_ebd34996a2cc_ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_ebd34996a2cc2c8d.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装流媒体应用投放与二阶段安装

* **行为序列与强迫交互**：
  1. 攻击者将 BTMobRat 二阶段木马载荷包装为名为 `Cine TV` 的影视流媒体应用（原始文件名为 `CineTv18_BTMOB_stage2_ebd34996a2cc.apk`，体积 `9,180,578` 字节），诱导受害者安装侧载。
  2. 样本兼容 `minSdk=14` 至 `targetSdk=34`，以 `org.phoenix.dashboard.MainActivity` 作为主入口启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：高危权限请求与后台驻留铺垫

* **行为序列与强迫交互**：
  1. 应用启动后向系统申请 `SYSTEM_ALERT_WINDOW`（悬浮窗叠加）、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（忽略电池优化）、`FOREGROUND_SERVICE`（前台服务保活）以及 `CAMERA` 等高敏权限，共计声明 21 项权限。
  2. 通过多种随机混淆命名的服务组件（如 `org.phoenix.dashboard.glimmerdkdogdbpfle`、`Msss` 等）与 `androidx.work` 调度服务维持后台长期驻留，为切入前台覆盖做好准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无障碍服务授权引导与前台目标窗口监测

* **行为序列与强迫交互**：
  1. 样本在 Manifest 与 DEX 明文中命中 `AccessibilityService` 与 `BIND_ACCESSIBILITY_SERVICE`，通过引导流程诱导受害者在系统无障碍设置中开启完整设备控制权限。
  2. 获得无障碍服务能力后，木马实时监听宿主机前台窗口切换事件，捕捉目标网银或支付应用切入前台的时机。（本样本未产生真机实测画面，以下内嵌同序列系统无障碍授权 7 步流转作为真实机制参照。）
* **真实诱骗原话 / 界面文案**：

> **【样本静态字符串提取命中的诱骗语义关键词】**
> * 样本明文关键词命中：`accessibility`、`update`、`password`、`密码`、`pin`、`overlay`、`security`（注：原旧档案未留存本包逐字 UI 弹窗整句，仅提取上述语义关键词）。

![阶段 3 实景（同序列真实机制参照）：Android 无障碍服务授权 7 步流转，展示跳转至系统 Accessibility 列表、进入服务详情页并弹出「Allow ... to have full control of your device?」全控授权确认框的过程（图源为同机制 Oscorp 实测序列）](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：WebView 账号密码与银行卡信息覆盖窃取

* **行为序列与强迫交互**：
  1. 样本内置 WebView 渲染能力及 9 份内嵌 HTML/JS 资产，结合 `TemplateActivitygyis`、`Inputeverestsrumccoc`、`InfoActivityyrat` 等 Activity 组件承担伪造表单承载职责。
  2. 一旦监测到目标网银或金融 App 切入前台，木马利用悬浮窗与活动栈压入机制在原应用上方渲染全屏高仿 WebView 登录覆盖层，窃取受害者输入的账号、口令；在典型网银覆盖链路中，还常串联二阶段银行卡号与卡密核验表单以完成盗刷凭据拼图（以下内嵌同序列 WebView 登录及卡密覆盖层参照图）。
  3. 窃取到的凭据回传至远端控制端（本样本明文未直接暴露外联 C2 URL，推断经过加密或置入原生 SO）。
* **真实诱骗原话 / 界面文案**：原文未披露本样本内置 WebView 针对具体银行品牌的逐字覆盖层文案；以下同序列参照界面可见通用表单提示 `"Hey, Login Now"`、`"Employee ID"`、`"Next"`、`"Forgot password?"` 以及二阶段绑卡页 `"Enter card details"`、`"Card number"`、`"Continue"`。

![阶段 4 实景（同序列真实机制参照）：通用 WebView 账号登录覆盖层流转，展示「Hey, Login Now」标题、账号输入框、蓝色「Next」按钮及「Forgot password?」链接的表单交互过程（图源为同机制 Chameleon 实测序列）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列真实机制参照）：二阶段银行卡详情核验 WebView 覆盖层，白底网页显示「Enter card details」标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织标识、「Card number」输入框及蓝色「Continue」按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包结构与加壳情况**：未加壳标准 APK（体积 `9,180,578` 字节），包含 1 个明文可读 DEX（`5,160` 字节），无商用加壳特征；`minSdk=14` / `targetSdk=34`，非 Flutter（`libapp.so=False`）与 UniApp（`False`）框架，内置 WebView 资产为 `True`（共检出 9 份内嵌 HTML/JS 资产）。
* **权限与无障碍声明**：AndroidManifest 实测声明 21 项权限（前序元数据记录核心高危 19 项列表），关键包含 `android.permission.SYSTEM_ALERT_WINDOW`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.FOREGROUND_SERVICE`、`android.permission.CAMERA`；Manifest 与 DEX 明文命中 `AccessibilityService` 与 `BIND_ACCESSIBILITY_SERVICE`（独立无障碍 XML 配置文件记录为 `无`）。
* **核心组件混淆命名拓扑**：
  * **Activities（前 12 个）**：`org.phoenix.dashboard.kernelklrrzzqdnw`、`org.phoenix.dashboard.xenialoyinutwi`、`org.phoenix.dashboard.InfoActivityyrat`、`org.phoenix.dashboard.boulderkfifntq`、`org.phoenix.dashboard.seasidexjsrwhj`、`org.phoenix.dashboard.TemplateActivitygyis`、`org.phoenix.dashboard.Inputeverestsrumccoc`、`org.phoenix.dashboard.MainActivity`、`org.phoenix.dashboard.fossilqviytzl`、`org.phoenix.dashboard.aquariumpvqlzm`、`org.phoenix.dashboard.tangentjtztwxkm`、`org.phoenix.dashboard.solaceswmnxlqchz`
  * **Services（前 10 个）**：`org.phoenix.dashboard.glimmerdkdogdbpfle`、`org.phoenix.dashboard.festivalfsgfvqx`、`org.phoenix.dashboard.ArchiveActivityywmo`、`org.phoenix.dashboard.fountainnaiyhrzwnu`、`org.phoenix.dashboard.Msss`、`org.phoenix.dashboard.biscuitdyfhdasboxrx`、`androidx.work.impl.background.systemalarm.SystemAlarmService`、`androidx.work.impl.background.systemjob.SystemJobService`、`androidx.work.impl.foreground.SystemForegroundService`、`androidx.room.MultiInstanceInvalidationService`
* **外联与对抗隐藏**：未从 DEX 明文中提取到直接外联 URL（可能加密或存于原生 SO），未见疑似 TRC-20 地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（ebd34996a2cc2c8d）](https://bazaar.abuse.ch/sample/ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2/)
* **真实下载样本**：
  * 完整 SHA-256：`ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2`
  * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_ebd34996a2cc_ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip`（解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_ebd34996a2cc2c8d.apk`）
  * 本地归档副本：[ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ebd34996a2cc2c8d/ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.apk) · [ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ebd34996a2cc2c8df93e9f1dfc7ef5e1cbbd4b20972183c4eb35376821aacdf2.zip)（密码 `infected`）
