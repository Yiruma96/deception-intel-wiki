# [sample] Android_TeaBot_DHL_InMemoryDex_VirtualDisplay_WebView_a34c1e33（TeaBot 仿 DHL 快递：共享商业内存 DEX 壳与无障碍网银覆盖层实样）

* **攻击类型**：密码框诱导 · 仿冒国际快递品牌诱导侧载的 Android 银行木马（利用内存 DEX 加载壳隐藏逻辑，通过无障碍服务、虚拟屏幕与 WebView 覆盖层窃取网银凭据与 2FA 验证码）
* **活跃时间与地区**：2021-05-23（MalwareBazaar 首次捕获） · 主要面向欧洲移动银行用户群体 · 关联定量指标为单包实样 `4,247,039` 字节（约 4.25 MB），内含 1 个未加壳 `classes.dex`（`4,651,856` 字节）及 `15` 份内嵌 HTML/JS 资产
* **涉事软件与样本**：
  * **伪装应用与标识**：原始交付文件名 `DHL663.apk` · 仿冒品牌 `DHL` · 随机三英文词包名 `subject.exhaust.play` · 所属恶意家族 `TeaBot (Anatsa)`
  * **签名证书主题**：泄露的 AOSP 测试密钥（`testkey`）
  * **高危权限与关键能力**：`AndroidManifest.xml` 声明 `27` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`MediaProjection`；DEX 命中 `InMemoryDexClassLoader`、`dynamic_dex_loader`、`virtual_display`、`webview_js_interface` 及 AWS S3 引用
  * **样本哈希**：SHA-256 `a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af`
  * **本地归档路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot_(Anatsa)_a34c1e334e9d_a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot_(Anatsa)_a34c1e334e9d76e9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：快递短信引流与仿冒安装包投递

* **行为序列与强迫交互**：
  1. 攻击者通过短信钓鱼（Smishing）向受害者发送快递包裹追踪或派送异常通知，诱导其点击链接下载名为 `DHL663.apk` 的仿冒快递应用。
  2. 安装包在包名构造上使用三段式自然英文单词随机组合 `subject.exhaust.play` 规避高熵乱码包名检测，并使用泄露的 AOSP 测试密钥签名。
* **真实诱骗原话 / 界面文案**：原文未披露短信引流阶段的具体逐字文本。

#### 阶段 2：共享商业加壳载体解包与内存 DEX 加载

* **行为序列与强迫交互**：
  1. 样本启动后利用与 `Anubis` 家族共享同一商业加密加壳服务（Crypter-as-a-Service）的加载框架，通过 `InMemoryDexClassLoader` 与动态 DEX 加载原语在内存中解密并装载核心银行木马逻辑。
  2. APK 内部同时混杂了 `15` 份静态 HTML/JS 资产（包内提取可见与当前快递主题无关的中文「微信连Wi-Fi使用帮助」静态网页），用于掩护打包载体或充当冗余资源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内向受害者展示的独立诱导文案。

![阶段 2 实景（本样本实提）：从该 SHA-256 样本包内提取的混杂中文静态网页资产（画面实景：「微信连Wi-Fi使用帮助」问答页，包含「什么是微信连Wi-Fi？」「微信连Wi-Fi安全吗？」「如何退出微信连Wi-Fi？」条目及配图，疑为二次打包或加壳载体携带的冗余掩护资产）](../../../../assets/samples/android/a34c1e334e9d_apk_webview_overlay.png)

#### 阶段 3：伪装 DHL 界面引导开启无障碍服务

* **行为序列与强迫交互**：
  1. 在真机/仿真器实测运行中，应用顶部标题栏显示伪装品牌 `DHL`，引导并跳转至 Android 系统 `Accessibility`（无障碍）设置页，展示 `Visibility enhancements`、`Hearing enhancements`、`Interaction and dexterity`、`Advanced settings` 与 `Installed services（5 services）` 列表。
  2. 页面底部持续弹出悬浮提示引导受害者开启无障碍服务权限，从而为木马开放全局界面读取、手势模拟及悬浮窗覆盖权限。
* **真实诱骗原话 / 界面文案**：

> **【应用内悬浮引导提示原话】**
> * `"You need enable Accessibility"`（您需要启用无障碍功能）

![阶段 3 实景（本样本实拍）：顶部标题伪装为 DHL 的 Android 无障碍设置跳转引导界面（画面实景：顶部标题栏显示“DHL”，页面主体为 Android Accessibility 设置项列表与“Installed services / 5 services”，底部悬浮提示框显示“Tooltip: You need enable Accessibility”）](../../../../assets/samples/android/a34c1e334e9d_emu_step1.png)

#### 阶段 4：后台虚拟屏操控、2FA 截取与网银 WebView 覆盖窃密

* **行为序列与强迫交互**：
  1. 获取无障碍权限后，核心载荷在后台监控受害者设备，实施实时按键记录，并结合 `MediaProjection` 与无障碍节点读取能力抓取 `Google Authenticator` 两步验证（2FA）动态口令。
  2. 当受害者打开目标网银或金融 App 时，木马利用 `virtual_display` 与 `webview_js_interface` 机制在原应用上方渲染全屏 WebView 钓鱼覆盖层，诱骗输入账号密码与银行卡详细信息；同时配合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 权限截获短信验证码完成资金盗转。
* **真实诱骗原话 / 界面文案**：具体网银覆盖层表单随远端加载的注入包变化，本单包静态与仿真取证未提取到特定银行页面的逐字话术。

![阶段 4 实景（同序列参考 · 账密覆盖层）：侦测目标应用切前台瞬时压栈的通用 WebView 登录覆盖层参考（画面实景：8 帧流转，展示全屏白底网页“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接与软键盘输入状态，第 6 帧为蓝色群组图标“Document”页）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列参考 · 二阶段卡密核验）：银行覆盖层木马在窃取登录凭据后串联的仿制银行卡信息填写页参考（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **跨家族共享商业加壳服务（Crypter-as-a-Service）特征**：
  * 本样本（捕获于 `2021-05-23`）比同类 `Anubis DHL` 样本（`b74b65f6`）早两日出现，两者在三英文词包名生成模式（`subject.exhaust.play`）、泄露 AOSP 证书、AWS S3 引用以及 4 项核心 DEX 原语（`inmemory_dex_loader`、`dynamic_dex_loader`、`virtual_display`、`webview_js_interface`）上高度镜像一致。
* **DEX 与清单实测特征**：
  * 本地字节取证确认 APK 包含 1 个未商业加壳的主 `classes.dex`（`4,651,856` 字节），`AndroidManifest.xml` 明文声明 27 项权限，直接暴露 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW` 等敏感组件与权限，并携带 `15` 份内嵌 HTML/JS 资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（首次捕获日期 `2021-05-23`）
  * 完整 SHA-256：`a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/TeaBot_(Anatsa)_a34c1e334e9d_a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TeaBot_(Anatsa)_a34c1e334e9d76e9.apk`
