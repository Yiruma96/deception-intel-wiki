# [sample] 巴西数字银行 SEGURANÇA NUBANK 安全包木马实样（System Keyboard 身份分裂 · 手势点击与黑屏设备锁）

* **攻击类型**：密码框诱导（Android 仿冒数字银行官方安全加固模块诱导开启无障碍与设备管理器 + 假键盘输入法 + 手势自动转账与黑屏锁机）
* **活跃时间与地区**：2025–2026 年在野捕获（MalwareBazaar 活跃样本） · 巴西（冒充拉美最大数字银行 Nubank 推出「Nubank 安全包」葡萄牙语界面） · 与同波 `ambev`（`9263a05f`）共享同一套 32 权限底层木马产线模板
* **涉事软件与样本**：伪装应用名 `SEGURANÇA NUBANK`（内部 `resources.arsc` 保留 `System Keyboard` 资源名及 `Simple Keyboard` 输入法服务标签） · 包名 `excluding.albuquerque.neural`（`minSdk=16` / `targetSdk=29`，文件大小 `2,066,333` 字节） · 签名证书（泄露 AOSP 测试密钥）：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android` · 恶意家族：`Brazil-A11yBanker` · 核心组件：采用藏文/马拉雅拉姆文/泰文/僧伽罗文等非拉丁 Unicode 字符混淆的无障碍服务、输入法服务（`label="Simple Keyboard"`）与设备管理器接收器（绑定 `res/xml/access_prop_dis.xml`、`res/xml/adm_rit.xml`、`res/xml/method.xml`） · 高危权限（Manifest 声明核心 32 项，扩展声明共 33 项）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_INPUT_METHOD`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`ACCESS_FINE_LOCATION`、`BACKGROUND_ACTIVITY_STARTER`、`USE_FULL_SCREEN_INTENT`、`oppo.permission.OPPO_COMPONENT_SAFE` · 实样 SHA-256：`cb08024c0c1f7cfdb415a84497b19df8f676e14eab59aeb92bff06b69330356e` · 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brazil-A11yBanker_cb08024c0c1f7cfd.apk`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Brazil-A11yBanker_cb08024c0c1f_cb08024c0c1f7cfdb415a84497b19df8f676e14eab59aeb92bff06b69330356e.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充 Nubank 安全组件落地与加载页诱导

* **行为序列与强迫交互**：
  1. 攻击者以「SEGURANÇA NUBANK（Nubank 安全保护）」名义诱骗用户安装伪造应用，但在底层包名使用随机三英文词 `excluding.albuquerque.neural` 并以公开泄露的 AOSP 测试证书签名，同时未声明标准默认 `MAIN/LAUNCHER` 主活动入口以规避常规静态遍历启动（在实测动态拉起中前 7 步探测主桌面无果，至直接触发加载页时方显现深灰底 `SEGURANÇA NUBANK` 转圈画面）。
  2. 样本启动闪屏 `res/layout/loading.xml` 时显示深灰背景的 `SEGURANÇA NUBANK` 加载界面，同时通知栏推送未本地化的伪安装催促提示，引导受害者点击完成后续所谓「安全组件安装」。
* **真实诱骗原话 / 界面文案**：

> **【闪屏界面与系统通知横幅原文（实测 UTG 画面与 `loading.xml`）】**
> * 加载闪屏文本：`"SEGURANÇA NUBANK"`（Nubank 安全）
> * 通知栏催促提示：`"String (Complete install)"` / `"String (Click Here to Complete installing)"`

![阶段 1 实景（本机实拍）：前 7 步停留桌面启动探测，第 8 步切入目标应用深灰全屏加载闪屏页，居中显示「SEGURANÇA NUBANK」与旋转等待圈](../../../../assets/samples/android/cb08024c0c1f_utg_storyboard.png)

#### 阶段 2：葡语「Nubank 安全包」护卡话术与无障碍分步诱导

* **行为序列与强迫交互**：
  1. 木马通过 `res/layout/activity_req_access.xml` 向受害者展示高仿系统设置风格的引导页，标题为「Acessibilidade」与「Downloaded Services」，列出「SEGURANÇA NUBANK」并提示点击绿色/蓝色 `Ativar` 按钮。
  2. 提示正文以客服口吻指示用户前往「已安装的应用（Aplicativos Instalados）」或「已安装的服务（Seviços Instalados）」，找到并启用 `SEGURANCA BANCO NUBANK`，甚至要求「启用并允许后请告知我们（Após ativar e permitir nos informe por gentileza）」，贴合社工客服远程指导受害者安装安全包的诈骗话术场景。
  3. 系统无障碍列表描述则直接声明为「NUBANK 安全包保护您的数据、您的银行卡和您的账户」，将全窗口读取与模拟点击权限彻底包装为银行官方防盗刷安全模块。
* **真实诱骗原话 / 界面文案**：

> **【应用内分步无障碍诱导页原文（`res/layout/activity_req_access.xml`，葡萄牙语）】**
> * 标题与栏目：`"Acessibilidade"`（无障碍） / `"Downloaded Services"`（已下载的服务） / `"SEGURANÇA NUBANK"`
> * 引导操作说明：`"Clique No local indicado:\nEm seguida procure por Aplicativos Instalados ou Seviços Instalados\n• Selecione essa opção e ative a SEGURANCA BANCO NUBANK\nApós ativar e permitir nos informe por gentileza"`（点击指示位置：随后查找「已安装的应用」或「已安装的服务」 • 选择该选项并启用 SEGURANCA BANCO NUBANK • 启用并允许后请告知我们）
> * 按钮文本：`"Ativar"`（激活）
>
> **【系统无障碍服务描述原文（`resources.arsc` `@7F090000`，葡萄牙语）】**
> * `"Pacote de Seguranca NUBANK protege seus dados, seus cartoes e a sua conta."`（NUBANK 安全包保护您的数据、您的银行卡和您的账户。）

#### 阶段 3：设备管理器锁机授权与网银覆盖层账密窃密

* **行为序列与强迫交互**：
  1. 与同源样本 `ambev`（`9263a05f`）一致，本样本资源表中内置「SIM 卡与设备号不匹配」「手机号未验证」「设备无法校验」及「允许设备管理器权限」等英文模板话术，配合 `res/xml/adm_rit.xml` 申请包括锁屏、重置密码与清除数据在内的 7 项设备管理策略。
  2. 同时在组件层面注册 `Simple Keyboard`（`BIND_INPUT_METHOD`）及保留 `System Keyboard` 内部 `app_name` 资源，造成外部银行安全品牌与内部系统键盘身份的分裂伪装。
  3. 当监测到目标银行或支付应用切入前台时，通过透明或全屏 WebView 覆盖层索取账号密码。
* **真实诱骗原话 / 界面文案**：

> **【包内设备绑定与权限诱导字符串原文（`resources.arsc`，英文模板）】**
> * `"Allow SEGURANÇA NUBANK for device admin"`（允许 SEGURANÇA NUBANK 作为设备管理器）
> * `"Phone number not verified"`（手机号码未验证） / `"SIM doesn't match SEGURANÇA NUBANK number"`（SIM 卡与 SEGURANÇA NUBANK 号码不匹配） / `"Couldn't verify SEGURANÇA NUBANK device."`（无法验证 SEGURANÇA NUBANK 设备。）

![阶段 3 实景（同序列机制参照）：移动银行木马在监测到目标金融应用切入前台后压栈注入全屏 WebView 登录覆盖层表单（图中为另一样本实拍：Hey, Login Now / Employee ID / Next / Forgot password? 交互流转参照）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：自动转账手势劫持、黑屏锁机与银行卡/短信收割

* **行为序列与强迫交互**：
  1. 获得无障碍权限后，样本借助 `res/xml/access_prop_dis.xml` 声明的 `0xFFFFFFFF` 全事件监听与 `canRequestTouchExplorationMode="true"`，结合 DEX 中的 `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content` 原语，在后台自动点击、填写并提交转账与银行卡验证页面。
  2. 配合 `device_admin_lock` 黑屏锁机、`MediaProjection` 屏幕投影以及 `READ_SMS` / `SEND_SMS` / `READ_CONTACTS` 权限拦截短信验证码，完成资金转移闭环。

![阶段 4 实景（同序列机制参照）：移动网银木马二阶段银行卡号与 CVV 绑卡重验 WebView 覆盖层（图中为同序列参照样本实拍：Enter card details / 卡组织图标 / Card number 输入框 / Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **外部银行安全伪装 vs 内部 `System Keyboard` 身份分裂**：资源 `2131296259` 设为 `SEGURANÇA NUBANK`，而资源 `2131296258` 仍保留 `System Keyboard`，输入法服务 `BIND_INPUT_METHOD` 标签设为 `Simple Keyboard`，且 `resources.arsc` 中的 `1,239` 条文本均由通讯软件模板批量替换 `SEGURANÇA NUBANK` 生成（甚至出现 `SEGURANÇA NUBANK phone` 等机械替换痕迹）。
* **多语种 Unicode 非拉丁字符类名混淆**：APK 含 4 个未加壳 `classes.dex`（总计 `2,228,180` 字节）；`AndroidManifest.xml` 中全部服务、接收器与活动类名均混用藏文、马拉雅拉姆文、泰文与僧伽罗文等 Unicode 字符进行混淆（如 `excluding.albuquerque.ഷഡಲགྷི...`、`excluding.albuquerque.༺ཬཚ...`），用于干扰人工分析与常规字符串匹配。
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
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地永久留存实样与静态逆向取证构建；关联事件档案参见 [BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导]%20Credential%20Phishing/[事件]%20BanBra巴西银行木马伪装Defensor%20Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md)）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_Live`
  * 实样 SHA-256：`cb08024c0c1f7cfdb415a84497b19df8f676e14eab59aeb92bff06b69330356e`
  * 样本总库路径（APK）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brazil-A11yBanker_cb08024c0c1f7cfd.apk`
  * 样本总库路径（ZIP 归档，解压密码 `infected`）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Brazil-A11yBanker_cb08024c0c1f_cb08024c0c1f7cfdb415a84497b19df8f676e14eab59aeb92bff06b69330356e.zip`
  * 本地语料解包路径：[cb08024c0c1f7cfdb415a84497b19df8f676e14eab59aeb92bff06b69330356e.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cb08024c0c1f7cfd/cb08024c0c1f7cfdb415a84497b19df8f676e14eab59aeb92bff06b69330356e.apk)
