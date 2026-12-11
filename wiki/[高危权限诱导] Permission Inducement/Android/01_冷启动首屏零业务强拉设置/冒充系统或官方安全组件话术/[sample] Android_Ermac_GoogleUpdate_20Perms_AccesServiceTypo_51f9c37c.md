# [sample] Android_Ermac_GoogleUpdate_20Perms_AccesServiceTypo_51f9c37c（Ermac 银行木马仿冒 Google Update 借无障碍类名变异与设备管理权限窃密案）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装系统更新诱骗无障碍权限（`AccessibilityService` 劫持 + `BIND_DEVICE_ADMIN` 设备管理锁定 + `DexClassLoader` 动态加载 + WebView 银行卡覆盖层窃密）
* **活跃时间与地区**：首次捕获日期 `2023-02-08` · 国际在野分发（内嵌全英文银行卡信息窃取页 `Enter card details`） · 单包实样取证（文件体积 `1,896,652` 字节，含 1 个未加壳 DEX 共 `1,267,508` 字节）
* **涉事软件与样本**：伪装应用名 `Google Update`；随机三段包名 `ayxzygxgagiqhdnjnfduerzbeh.hme.egybgkeziplb`（`TargetSDK 28`）；恶意家族 `ERMAC`；签名证书 Subject `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（泄露 AOSP 测试密钥签名）；无障碍服务组件名 `AccesService`（带拼写变异且服务标签置空）；高危权限含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`MANAGE_OWN_CALLS` 等（Manifest 实测声明 `25` 项权限，早期摘要口径 `20` 项）；APK SHA-256 `51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40`（加密归档 ZIP SHA-256 `a0183042896b2df40d63d7182aede5d31ff669e1e850edeec280bd0b28d0eb46`）；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/ERMAC_51f9c37c3eec_51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/ERMAC_51f9c37c3eec0b6f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 Google 系统更新与随机乱码包名侧载投递

* **行为序列与强迫交互**：
  1. 攻击者将木马桌面显示名伪装为高信任度系统组件 `Google Update`，诱使受害者误以为是官方系统或浏览器安全补丁而完成下载与侧载安装。
  2. 为规避端侧应用包名黑名单与静态信誉拦截，样本随机生成三段共计 40 字符的乱码包名 `ayxzygxgagiqhdnjnfduerzbeh.hme.egybgkeziplb`，并直接采用泄露的 AOSP 测试证书（`android@android.com`）进行签名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外部推广或短信引流的具体对话原话。

#### 阶段 2：首屏阻塞式系统更新提示与诱导跳转授权

* **行为序列与强迫交互**：
  1. 受害者启动伪装的 `Google Update` 应用后，木马触发首屏阻塞式引导流程，以“完成系统更新配置”或组件验证为由阻断正常界面操作，迫使受害者按指引点击前往系统设置页面。
  2. 该阻塞式引导不提供常规功能降级出口，持续将用户交互路径导向 Android 系统的无障碍设置入口。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本借高信任系统品牌词 `Google Update` 构造首屏阻塞式引导弹窗，要求用户配合完成必要系统设置开关开启流程。

#### 阶段 3：无障碍权限授意、设备管理器锁定与批量自授权

* **行为序列与强迫交互**：
  1. 跳转进入 Android 系统 `Accessibility`（无障碍）服务列表后，木马注册拼写变异的服务类 `AccesService` 并将服务名称标签置空，以掩盖真实恶意组件身份。
  2. 受害者在系统提示“允许完全控制您的设备（包括查看和控制屏幕、跟踪交互并代表您执行操作）”的终态授权对话框中点击允许后，木马即获得屏幕内容读取与模拟点击能力。
  3. 获权后，木马利用无障碍自动点击能力批量为自身授予敏感权限，并同步激活 `BIND_DEVICE_ADMIN` 设备管理器权限以防止用户卸载或撤销授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍终态授权确认框参照（同序列实机流转）】**
> * `"Allow Protezione Cliente to have full control of your device?"`（“允许 Protezione Cliente 完全控制您的设备吗？”）
> * `"View and control screen: It can read all content on the screen and display content over other apps."`（“查看和控制屏幕：它可以读取屏幕上的所有内容并在其他应用上方显示内容。”）
> * `"View and perform actions: It can track your interactions with an app or a hardware sensor, and interact with apps on your behalf."`（“查看和执行操作：它可以跟踪您与应用或硬件传感器的交互，并代表您与应用进行交互。”）

![阶段 3 实景（同序列系统实机参照）：Android 系统 Accessibility 服务列表与 Allow full control of your device 无障碍授权确认流转](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：动态加载银行注入载荷、WebView 银行卡窃密与短信拦截

* **行为序列与强迫交互**：
  1. 完成无障碍与设备管理驻留后，木马通过 `DexClassLoader` 动态加载二阶段银行木马载荷，并调用包内预置的 15 份 HTML/JS 资源在受害者设备前端叠加仿制金融网页覆盖层。
  2. 从实提内嵌网页可见，覆盖层以纯白背景呈现仿制银行卡收集表单，顶部展示 American Express、Visa、MasterCard、Diners Club、Discover、JCB 等主流卡组织图标，引导受害者输入卡号并点击蓝色 `Continue` 按钮提交。
  3. 与此同时，木马利用 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS` 与 `MANAGE_OWN_CALLS` 等权限静默拦截银行一次性短信验证码并读取通讯录信息，完成资金盗刷与凭据收割。
* **真实诱骗原话 / 界面文案**：

> **【本样本包内实提 WebView 仿制银行卡表单文案】**
> * `"Enter card details"`（“输入银行卡详情”）
> * `"Card number"`（“卡号”）
> * `"Continue"`（“继续”）

![阶段 4 实景（本样本包内实提）：Ermac 内嵌 WebView 仿制银行卡信息窃取页（Enter card details / Card number / Continue）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础结构**：样本总体积 `1,896,652` 字节，内部仅包含 1 个未加壳 `classes.dex`（`1,267,508` 字节），无商用加固加壳特征，Manifest 与 DEX 字节明文可读。
* **包名与证书对抗特征**：
  * 包名：`ayxzygxgagiqhdnjnfduerzbeh.hme.egybgkeziplb`（三段 40 字符高熵随机小写字母组合，与显示名 `Google Update` 严重背离）。
  * 签名证书 Subject：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（公开泄露的 AOSP 测试密钥签名）。
* **组件、权限与资产特征**：
  * `AndroidManifest.xml` 实测声明 `25` 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 及 `MANAGE_OWN_CALLS`。
  * 无障碍服务类采用 `ERMAC` 家族标志性的拼写变异命名 `AccesService`，并将服务标签置空以干扰系统无障碍列表识别。
  * DEX 代码段命中 `dynamic_dex_loader`（`DexClassLoader` 动态加载二阶段注入载荷），包内资源目录携带 `15` 份内嵌 HTML/JS 网页覆盖层资产（含银行卡详情窃密表单）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页报告（本篇为基于本地落盘在野实样及其包内实提界面的独立取证档案）。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（SHA-256：`51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40`）：[MalwareBazaar 样本记录](https://bazaar.abuse.ch/sample/51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40/)
  * 本地样本总库归档 ZIP：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/ERMAC_51f9c37c3eec_51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.zip`
  * 本地样本总库解包 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/ERMAC_51f9c37c3eec0b6f.apk`
