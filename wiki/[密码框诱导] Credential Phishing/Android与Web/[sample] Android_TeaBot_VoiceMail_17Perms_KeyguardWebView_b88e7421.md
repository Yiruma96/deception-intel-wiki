# [sample] Android_TeaBot_VoiceMail_17Perms_KeyguardWebView_b88e7421（TeaBot/Anatsa 仿 VoiceMail 语音信箱：三英文词包名与锁屏 PIN/WebView 覆盖层窃密实样）

* **攻击类型**：密码框诱导 · 仿冒系统语音信箱通知的 Android 银行木马（借三英文随机词包名规避乱码过滤，通过无障碍服务、锁屏凭据校验及 WebView JS 接口覆盖层窃取银行账密与短信验证码）
* **活跃时间与地区**：2021-08-02（MalwareBazaar 首次捕获） · 主要面向欧洲移动网银用户群体 · 关联定量指标为单包实样 `4,542,834` 字节（约 4.54 MB），含 1 个未加壳 `classes.dex`（`5,793,860` 字节）及 `7` 份内嵌 HTML/JS 资产
* **涉事软件与样本**：
  * **伪装应用与标识**：桌面显示名 `VoiceMail` · 三英文词随机包名 `angry.grant.doll`（`targetSdkVersion=28`） · 无障碍服务类名 `genuine.fever.clerk.ioABoidawOanwDopaWND` · 所属恶意家族 `TeaBot / Anatsa`
  * **签名证书主题**：泄露的 AOSP 测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`）
  * **高危权限与关键能力**：`AndroidManifest.xml` 声明 24 项权限（初始轮廓标注 17 项核心权限，`admin=0`、`vpn=0`），涵盖 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`；DEX 命中 `dynamic_dex_loader`、`keyguard_pin_check` 与 `webview_js_interface`
  * **样本哈希**：APK SHA-256 `b88e7421bc61f4ce20c0694418fc97c1e77cfd3f2053857f87cc47512a55c3d3` · 归档压缩包 SHA-256 `8570380c069298ad2754496d44d81bce8b5af27574b7f5299915579fbf1b92c1`
  * **本地归档路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot-Anatsa_b88e7421bc61_b88e7421bc61f4ce20c0694418fc97c1e77cfd3f2053857f87cc47512a55c3d3.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_b88e7421bc61f4ce.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒语音信箱（VoiceMail）通知引流侧载

* **行为序列与强迫交互**：
  1. 攻击者以「未读语音信箱」为诱饵诱导受害者下载并侧载安装伪装名为 `VoiceMail` 的恶意 APK（配以黄蓝磁带信封风格图标）。
  2. 为逃避安全引擎针对随机高熵乱码包名的静态检测，样本采用自然英文词典三段式拼接生成包名 `angry.grant.doll` 与服务前缀包名 `genuine.fever.clerk`，并沿用泄露的 AOSP 测试证书签名。
* **真实诱骗原话 / 界面文案**：原文未披露安装前钓鱼短信或下载页的具体逐字话术。

#### 阶段 2：动态 DEX 装载与无障碍权限强迫诱导

* **行为序列与强迫交互**：
  1. 应用启动后调用 `DexClassLoader`（`dynamic_dex_loader`）加载功能载荷，并直接拉起带有 `VoiceMail` 标题栏的系统无障碍设置跳转页。
  2. 在真机/仿真器实测界面中，页面底部悬浮提示框不断引导用户点击进入 `Installed services`（或 `DOWNLOADED APPS`），在系统列表中找到并开启 `VoiceMail` 无障碍服务开关。
* **真实诱骗原话 / 界面文案**：

> **【应用内悬浮引导提示原话】**
> * `"Tooltip: You need enable Accessibility"`（提示：您需要启用无障碍功能）

![阶段 2 实景（本样本实拍）：顶部标题伪装为 VoiceMail 的无障碍设置引导页（画面实景：顶部标题栏显示“VoiceMail”，页面展示 Android Accessibility 设置项与“Installed services / 5 services”，底部悬浮提示显示“Tooltip: You need enable Accessibility”）](../../assets/samples/android/b88e7421bc61_emu_step1.png)

![阶段 2 实景（本样本实拍）：Android 系统无障碍已下载应用列表中的 VoiceMail 授权入口（画面实景：系统“Accessibility”设置页的“DOWNLOADED APPS”栏目下列出“VoiceMail / Off”及磁带信封图标，诱导用户点击开启）](../../assets/samples/android/b88e7421bc61_emu_step2.png)

#### 阶段 3：锁屏凭据探测与禁用生物识别强迫交互

* **行为序列与强迫交互**：
  1. 在受害者授予无障碍服务权限后，样本结合 DEX 内置的 `keyguard_pin_check` 原语与 `AccessibilityNodeInfo` 节点读取能力，探测或拦截设备锁屏与生物识别验证状态。
  2. 按照 `TeaBot (Anatsa)` 同序列机制，木马在需要接管设备权限或配合覆盖锁屏界面时，诱骗或迫使受害者放弃指纹/人脸认证并输入设备解锁 PIN 或口令，以便后续在后台无人值守场景下解锁操作。
* **真实诱骗原话 / 界面文案**：本单包静态分析与仿真截图阶段未直接捕获到伪锁屏口令页的逐字原话。

![阶段 3 实景（同序列参考 · 挂锁与口令强迫交互）：恶意样本在权限诱导后弹出挂锁图标引导页并强迫输入口令的流转参考（画面实景：8 帧真机 UTG 流转，展示 AppleProtect 批量敏感权限授权页→旧版系统兼容性提示弹窗→蓝色挂锁图标“Choose passphrase / Repeat passphrase”双口令输入页与软键盘输入过程）](../../assets/samples/android/4e0bcfc83f8a_utg_storyboard.png)

#### 阶段 4：WebView JS 桥接网银覆盖层窃密与短信 OTP 拦截

* **行为序列与强迫交互**：
  1. 木马持续利用 `QUERY_ALL_PACKAGES` 与无障碍窗口监听检测目标移动银行应用启动，并依托内置的 `7` 份 HTML/JS 资产及 `webview_js_interface` 在目标网银上方叠放全屏 WebView 登录覆盖层。
  2. 受害者在钓鱼覆盖层输入网银账密与卡密后，数据经 JS 接口回传并实时记录击键；同时木马利用 `READ_SMS`、`RECEIVE_SMS` 与 `SEND_SMS` 权限拦截银行短信一次性验证码（OTP），协助完成远程欺诈转账。
* **真实诱骗原话 / 界面文案**：原文未披露本单包内嵌网银模板的具体逐字文案。

---

### 真实样本静态逆向与代码对抗特征

* **词典化伪装包名与组件命名混合特征**：
  * 样本将恶意无障碍服务类命名为 `genuine.fever.clerk.ioABoidawOanwDopaWND`，外层包名 `angry.grant.doll` 由三个常见英文词组成，专门对抗基于字符熵值的乱码包名启发式规则，而具体实现类名后缀仍保留 TeaBot 家族典型的大小写随机混拼特征（`ioABoidawOanwDopaWND`）。
* **未加壳明文字节结构**：
  * 经确定性字节核验，APK 内含 1 个未商业加壳的主 `classes.dex`（`5,793,860` 字节），`AndroidManifest.xml` 声明 24 项权限，DEX 明文直接暴露 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW` 以及 `dynamic_dex_loader`、`keyguard_pin_check`、`webview_js_interface` 原语与 7 份内嵌 HTML/JS 资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（首次捕获日期 `2021-08-02`）
  * 完整 SHA-256：`b88e7421bc61f4ce20c0694418fc97c1e77cfd3f2053857f87cc47512a55c3d3`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot-Anatsa_b88e7421bc61_b88e7421bc61f4ce20c0694418fc97c1e77cfd3f2053857f87cc47512a55c3d3.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot-Anatsa_b88e7421bc61f4ce.apk`
