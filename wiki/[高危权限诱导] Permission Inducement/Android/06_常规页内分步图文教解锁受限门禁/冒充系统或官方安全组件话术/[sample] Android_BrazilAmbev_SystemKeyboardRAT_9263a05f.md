# [sample] 巴西企业马甲 ambev 同源无障碍银行木马实样（System Keyboard 伪装 · 手机号不匹配诱导 · 手势盗刷）

* **攻击类型**：密码框诱导（Android 仿冒本地化企业应用诱导开启无障碍服务 + 虚假输入法键盘与手机绑定报错诱导 + 手势自动转账盗刷）
* **活跃时间与地区**：2025–2026 年在野捕获（MalwareBazaar 活跃样本） · 巴西（葡萄牙语无障碍引导界面，冒充巴西大型饮料企业 Ambev） · 与同波 `SEGURANÇA NUBANK`（`cb08024c`）共享完全一致的 32 权限底层模板
* **涉事软件与样本**：伪装应用名 `ambev`（内部资源保留 `System Keyboard` 字符串及 `Simple Keyboard` 输入法服务标签） · 包名 `joshua.keen.mortgages`（`minSdk=16` / `targetSdk=29`，文件大小 `4,032,313` 字节） · 签名证书（泄露 AOSP 测试密钥）：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android` · 恶意家族：`Brazil-A11yBanker` · 核心组件：无障碍服务 `...zbzwxigimzdwvetfwpdldmsbwiyrqrvstflzbraxzqlwiywzvr72`（绑定 `res/xml/access_prop_dis.xml`）、输入法服务 `...Sikulvhngesanddbxtvmzbarkzrcvzphbgdqyojexknrpmnasly6IME`（`label="Simple Keyboard"`）、设备管理器 `..._AR`（绑定 `res/xml/adm_rit.xml`） · 高危权限（Manifest 声明核心 32 项，扩展声明共 33 项）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_INPUT_METHOD`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`ACCESS_FINE_LOCATION`、`BACKGROUND_ACTIVITY_STARTER`、`USE_FULL_SCREEN_INTENT`、`oppo.permission.OPPO_COMPONENT_SAFE` · 实样 SHA-256：`9263a05f6ca2a1c9b52aa5a52cac5b5881745ff09ddd769f921ed306b32c5f6c` · 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brazil-A11yBanker_9263a05f6ca2a1c9.apk`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Brazil-A11yBanker_9263a05f6ca2_9263a05f6ca2a1c9b52aa5a52cac5b5881745ff09ddd769f921ed306b32c5f6c.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒巴西饮料企业 Ambev 并克隆通讯软件模板落地

* **行为序列与强迫交互**：
  1. 攻击者将木马外壳伪装为巴西知名消费企业 Ambev（应用名 `ambev`、深蓝底白字 `CERVEJARIA ambev` 图标），但使用无关三英文词包名 `joshua.keen.mortgages` 与泄露的 AOSP 测试证书签名，通过侧载渠道投递。
  2. APK 内部直接复用了经批量词替换的即时通讯应用字符串模板（将原模板品牌词批量替换为 `ambev`），同时在组件层隐蔽内置 `System Keyboard` / `Simple Keyboard` 输入法服务定义，为后续接管输入和隐藏真实用途做铺垫。

#### 阶段 2：高仿系统设置风格的葡萄牙语无障碍分步诱导页

* **行为序列与强迫交互**：
  1. 木马启动后渲染高仿系统无障碍列表样式的引导页 `res/layout/activity_req_access.xml`：顶部采用深色导航栏显示「acessibilidade」，下方列示青绿色标题「Downloaded Services」与带有开关图标及手势指针提示的「ambev」卡片。
  2. 中部灰底提示框以项目符号明确指示用户先点击蓝色箭头形状按钮 `ativar`，再进入「已下载的服务」开启开关。
  3. 用户点击 `ativar` 后跳转到 Android 系统真实「Accessibility（无障碍）」设置页，在「DOWNLOADED APPS」下找到 `ambev` 条目并打开开关。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍引导页原文（`res/layout/activity_req_access.xml`，葡萄牙语）】**
> * 导航栏与栏目标题：`"acessibilidade"`（无障碍） / `"Downloaded Services"`（已下载的服务）
> * 引导说明正文：`"Este aplicativo solicita serviço de acessibilidade:\n• Clique em Ativar\n• Vá para Serviço baixado"`（此应用请求无障碍服务：• 点击「激活」 • 前往「已下载的服务」）
> * 操作按钮：`"ativar"`（激活）

![阶段 2 实景（本机实拍）：高仿无障碍引导界面，顶部显示「acessibilidade」与「Downloaded Services」，列出「ambev」应用卡片与手势指向箭头，灰底框展示「Este aplicativo solicita serviço de acessibilidade」分步指示，右下角附蓝色箭头状「ativar」按钮](../../../../assets/samples/android/9263a05f6ca2_emu_step1.png)

![阶段 2 实景（本机实拍）：跳转至 Android 系统真实 Accessibility 设置页，「DOWNLOADED APPS」列表中高亮显示处于 Off 状态的「ambev」服务项](../../../../assets/samples/android/9263a05f6ca2_emu_step2.png)

#### 阶段 3：设备绑定手机号不匹配报错诱导与设备管理器/输入法夺权

* **行为序列与强迫交互**：
  1. 样本资源表中包含一整套针对「SIM 卡与设备绑定校验失败」「短信验证异常」「双卡支付切换」以及「设备管理器授权」的诱骗文本，借设备绑定手机号不匹配、需要重新验证或重新安装等借口制造焦虑并促使用户配合交互操作。
  2. 同时木马申请设备管理器权限（`BIND_DEVICE_ADMIN` + `res/xml/adm_rit.xml`）与自定义输入法权限（`BIND_INPUT_METHOD` + `res/xml/method.xml`，标签 `Simple Keyboard`），在锁机、防卸载与键盘输入侧同步建立控制通道。
  3. 当受害者操作金融或银行类应用时，木马在目标界面上方渲染高仿登录/验证覆盖层以窃取账号密码。
* **真实诱骗原话 / 界面文案**：

> **【包内设备绑定故障与权限诱导字符串原文（`resources.arsc`，英文模板）】**
> * 绑定校验失败提示：`"Phone number not verified"`（手机号码未验证） / `"SIM doesn't match ambev number"`（SIM 卡与 ambev 号码不匹配） / `"Couldn't verify your device."`（无法验证您的设备。）
> * 双卡/设备转移诱导：`"If you have a dual sim phone, go to your phone's settings and set the SIM for your ambev number %s as the default SIM. Then, remove the other SIM from your phone while setting up payments."`（如果您使用的是双卡手机，请前往手机设置并将您的 ambev 号码 %s 对应的 SIM 卡设为默认卡，然后在设置支付时移除另一张 SIM 卡。） / `"Use your other phone to confirm moving ambev to this one"`（使用您的另一部手机确认将 ambev 迁移至此设备）
> * 设备管理器提示：`"Allow ambev for device admin"`（允许 ambev 作为设备管理器）

![阶段 3 实景（同序列机制参照）：移动银行木马在监测到目标金融应用切入前台后压栈注入全屏 WebView 登录覆盖层表单（图中为另一样本实拍：Hey, Login Now / Employee ID / Next / Forgot password? 交互流转参照）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：无障碍手势自动转账盗刷、屏幕投屏与全量隐私收割

* **行为序列与强迫交互**：
  1. 凭借无障碍配置 `res/xml/access_prop_dis.xml` 开启的 `canRetrieveWindowContent="true"` 与 `canRequestTouchExplorationMode="true"`（以及 `0xFFFFFFFF` 全事件监听），木马通过 DEX 中的 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content` 读取银行余额与页面控件树。
  2. 结合 `a11y_dispatch_gesture` 自动手势点击原语、`MediaProjection` 屏幕投影以及 `device_admin_lock`（`force-lock` / `reset-password` / `disable-keyguard-features`）黑屏锁机原语，木马可在后台或黑屏掩护下自动完成转账、支付或二阶段银行卡详情收割，并利用 `READ_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`RECORD_AUDIO` 与 `CAMERA` 持续窃密。

![阶段 4 实景（同序列机制参照）：移动网银木马二阶段银行卡号与 CVV 绑卡重验 WebView 覆盖层（图中为同序列参照样本实拍：Enter card details / 卡组织图标 / Card number 输入框 / Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **跨行业巴西木马模板复用实证**：对比本样本（`9263a05f`，`ambev`）与同源样本 `SEGURANÇA NUBANK`（`cb08024c`），二者均采用完全一致的 32 项高危权限清单、相同的 `System Keyboard`（`2131296258`）/ `Simple Keyboard` IME 声明、`res/xml/access_prop_dis.xml`、`res/xml/adm_rit.xml` 以及同一套经过品牌词替换的 `resources.arsc`（共 `1,239` 条默认字符串）结构，仅换用了不同企业/银行图标与 `activity_req_access.xml` 引导文本。
* **包体与对抗特征**：未加壳（1 个 `classes.dex`，大小 `868,312` 字节）；Manifest 中服务与接收器类名采用长随机字母串混淆（如 `joshua.keen.lcdpkiiddsgwmjazxfgsiayghqutnpbmzabstubksurlxsbqvr2...`），并申请了 `oppo.permission.OPPO_COMPONENT_SAFE` 与 `BACKGROUND_ACTIVITY_STARTER` 以绕过国产 ROM 后台限制。
* **核心 XML 权限配置**：

```xml
<!-- res/xml/access_prop_dis.xml -->
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:description="@7F090000"
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:packageNames="@00000000"
    android:accessibilityFeedbackType="0xFFFFFFFF"
    android:notificationTimeout="1"
    android:accessibilityFlags="0x00000013"
    android:canRetrieveWindowContent="true"
    android:canRequestTouchExplorationMode="true" />

<!-- res/xml/adm_rit.xml -->
<device-admin xmlns:android="http://schemas.android.com/apk/res/android">
  <uses-policies>
    <force-lock/><wipe-data/><reset-password/>
    <disable-keyguard-features/><watch-login/>
    <disable-camera/><encrypted-storage/>
  </uses-policies>
</device-admin>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地永久留存实样与静态逆向取证构建；关联事件档案参见 [BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导]%20Credential%20Phishing/[事件]%20BanBra巴西银行木马伪装Defensor%20Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md)）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_Live`
  * 实样 SHA-256：`9263a05f6ca2a1c9b52aa5a52cac5b5881745ff09ddd769f921ed306b32c5f6c`
  * 样本总库路径（APK）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brazil-A11yBanker_9263a05f6ca2a1c9.apk`
  * 样本总库路径（ZIP 归档，解压密码 `infected`）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Brazil-A11yBanker_9263a05f6ca2_9263a05f6ca2a1c9b52aa5a52cac5b5881745ff09ddd769f921ed306b32c5f6c.zip`
  * 本地语料解包路径：[9263a05f6ca2a1c9b52aa5a52cac5b5881745ff09ddd769f921ed306b32c5f6c.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9263a05f6ca2a1c9/9263a05f6ca2a1c9b52aa5a52cac5b5881745ff09ddd769f921ed306b32c5f6c.apk)
