# [sample] Android BankBot 2026 年 3 月免无障碍 8 权限投放器 Fotoğraf 借 PackageInstaller 会话装包投放木马实样

* **攻击类型**：移动银行木马投放器（Mobile Banking Trojan Dropper）· 交付名与桌面名双重伪装、Android 14（`SDK 34`）免无障碍极简 8 权限规避、诱导开启未知来源应用安装并通过 `PackageInstaller$Session` 会话装包投递二阶段银行木马
* **活跃时间与地区**：2026-03-24 首次捕获归档（MalwareBazaar 2026 在野样本池；端内诱导界面使用土耳其语，面向土耳其地区用户投放）；原文未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：原始交付文件名 `Chrome.apk`（体积 `2,441,463` 字节），安装后桌面显示名变为土耳其语 `Fotoğraf`（意为“照片”，版本 `1.0`）；包名 `com.android.s2rhhxh`（伪系统命名空间 `com.android.*` 配随机后缀）；恶意家族 `BankBot`（`BankBot-Dropper-2026`）；签名证书 `Common Name: key_s2rhhxh, Organizational Unit: Development, Organization: AndroidDev, Locality: City, State/Province: State, Country: US`（自动化构建器按包名后缀动态签发 `CN=key_<pkg_suffix>`）；`targetSdk=34`（Android 14）；AndroidManifest 仅声明 8 项权限（`a11y=0`、`admin=0`、`vpn=0`，核心含 `REQUEST_INSTALL_PACKAGES`、`POST_NOTIFICATIONS`、`SYSTEM_ALERT_WINDOW`；DEX 命中 `AccessibilityNodeInfo`、`AccessibilityService`、`a11y_find_by_text`、`package_installer_session`）；SHA-256 `8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4`（原始归档 ZIP SHA-256 `67e5bc65610b0f754b70c1d991a876b10634ac0d6663f7610bbfb423a39da333`）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BankBot-Dropper-2026_8166dfba7fd0_8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot-Dropper-2026_8166dfba7fd0b4ad.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：浏览器名义投递与安装后“照片”身份切换

* **行为序列与强迫交互**：
  1. 攻击者将投放器打包为 `Chrome.apk` 进行分发下载，以常见浏览器安装包名义降低用户戒备。
  2. 用户安装该 APK 后，应用在桌面上的显示名称与图标随即切换为土耳其语 `Fotoğraf`（“照片”）及相册图标，包名则采用伪系统前缀 `com.android.s2rhhxh`；同时 Manifest 仅声明 8 项权限，完全不申请无障碍服务与设备管理器，以此规避安装期静态查杀与高权限拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外部投放渠道具体话术。

#### 阶段 2：端内“查看照片”诱导弹窗与未知来源安装授权

* **行为序列与强迫交互**：
  1. 用户点击 `Fotoğraf` 启动应用后，黑色背景上直接弹出深灰色居中对话框，提示“点击继续以查看照片”，仅设单一粉色 `DEVAM ET`（“继续”）按钮。
  2. 用户点击按钮后，应用立即引导跳转至系统 `Install unknown apps`（安装未知应用）设置页，页面展示 `Fotoğraf 1.0` 图标与 `Allow from this source`（允许来自此来源的应用）开关，诱导受害者手动授予装包权限。
* **真实诱骗原话 / 界面文案**：

> **【本样本实拍端内弹窗与系统授权页文案】**
> * 对话框提示：`"FOTOĞRAFI GÖRMEK İÇİN DEVAM ET'E TIKLAYIN."`（中文直译：点击“继续”以查看照片。）
> * 唯一按钮：`"DEVAM ET"`（中文直译：继续）
> * 系统设置页标识：`Install unknown apps` -> `Fotoğraf 1.0` -> `"Allow from this source"`（中文直译：安装未知应用 -> Fotoğraf 1.0 -> 允许来自此来源的应用）

![阶段 2 实景（本样本实拍截图）：黑底界面弹出深灰色引导框“FOTOĞRAFI GÖRMEK İÇİN DEVAM ET'E TIKLAYIN.”及粉色“DEVAM ET”按钮](../../../../assets/samples/android/8166dfba7fd0_emu_step1.png)

![阶段 2 实景（本样本实拍截图）：跳转系统“Install unknown apps”设置页诱导为“Fotoğraf 1.0”开启“Allow from this source”开关](../../../../assets/samples/android/8166dfba7fd0_emu_step2.png)

#### 阶段 3：PackageInstaller 会话装包释放二阶段载荷

* **行为序列与强迫交互**：
  1. 一旦获得 `REQUEST_INSTALL_PACKAGES` 权限，投放器通过 `android.content.pm.PackageInstaller$Session` 会话式装包机制释放并安装二阶段银行木马 APK。
  2. 该两段式设计旨在绕过 Android 13/14（`SDK 34`）对浏览器/即时通讯直接侧载 APK 施加的“受限设置（Restricted Settings）”拦截，使由会话安装器落地的二阶段木马更顺畅地获取无障碍服务权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外自定义界面文案。

#### 阶段 4：二阶段银行木马切入无障碍与 WebView 覆盖层窃密

* **行为序列与强迫交互**：
  1. 成功安装的二阶段银行木马随即诱导用户开启无障碍服务并接管窗口监测。
  2. 当检测到目标网银或金融应用切入前台时，二阶段载荷立即压栈高仿 WebView 登录表单与银行卡核验页，窃取账户凭据、银行卡号及动态验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层话术。

![阶段 4 实景（同行为序列真机实拍参照）：二阶段银行木马侦测目标应用切前台后压栈的通用 WebView 登录覆盖层（示例如 Chameleon 同序列样本中渲染“Hey, Login Now”“Employee ID”“Next”与“Forgot password?”表单）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列包内提取参照）：移动网银覆盖层二阶段银行卡号核验表单（白底网页显示“Enter card details”、卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 结构**：经本地二进制取证校验，该 APK 未检测到商用加壳器，内部含 1 个明文 `classes.dex`（`1,207,204` 字节），Manifest 仅声明 8 项权限。
* **零无障碍 Manifest 声明与会话装包原语**：与传统将无障碍服务直接声明在首包内的木马不同，本样本针对 `SDK 34` 在 Manifest 中完全移除 `BIND_ACCESSIBILITY_SERVICE` 与 `BIND_DEVICE_ADMIN`，仅申请 `REQUEST_INSTALL_PACKAGES`、`POST_NOTIFICATIONS`、`SYSTEM_ALERT_WINDOW` 等 8 项轻量权限；但在 DEX 字节层面仍明文命中 `package_installer_session`、`a11y_find_by_text`、`AccessibilityNodeInfo` 与 `AccessibilityService`。
* **自动化构建器证书与包名绑定指纹**：包名 `com.android.s2rhhxh` 伪造 `com.android.*` 命名空间，签名证书 `Subject` 为 `CN=key_s2rhhxh, OU=Development, O=AndroidDev, L=City, ST=State, C=US`，证书 `CN` 字段严格嵌入包名随机后缀 `s2rhhxh`，体现了自动化恶意 APK 构建器按包名批量签发证书的工程化特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案无新增独立外部网页报告（本档案为基于 2026 年在野捕获实样的独立静态逆向与真机截图取证剖析，关联父级背景参考事件：`[事件] 2026巴西Itaú企业银行与S.A.C优化页借未知来源Session与单按钮向导诱开无障碍窃密案`）。
* **真实下载样本**：
  * MalwareBazaar 归档：[8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4](https://bazaar.abuse.ch/sample/8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4/)
  * 完整 SHA-256：`8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4`（原始归档 ZIP SHA-256：`67e5bc65610b0f754b70c1d991a876b10634ac0d6663f7610bbfb423a39da333`）
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BankBot-Dropper-2026_8166dfba7fd0_8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot-Dropper-2026_8166dfba7fd0b4ad.apk`（解包副本：`诱骗类调研wiki/corpus/samples/unpacked/8166dfba7fd0b4ad/8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.apk`）
