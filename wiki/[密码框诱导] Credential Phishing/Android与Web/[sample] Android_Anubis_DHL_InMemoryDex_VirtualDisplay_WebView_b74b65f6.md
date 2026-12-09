# [sample] Android Anubis 银行木马仿冒 DHL 快递借内存 DEX 加载与虚拟显示实施 WebView 覆盖窃密实样

* **攻击类型**：移动银行木马（Mobile Banking Trojan）· 仿冒快递短信诱导侧载、Android 无障碍服务滥用、无文件内存 DEX 加载（`InMemoryDexClassLoader`）、隐藏虚拟屏操控（`VirtualDisplay`）及 WebView 覆盖层凭据窃取
* **活跃时间与地区**：2021-05-25 首次捕获归档（MalwareBazaar 在野样本池）；原文未披露本单包具体感染量、地区分布或涉案金额
* **涉事软件与样本**：伪装应用 `DHL`（原始交付文件名 `DHL768.apk`，诱饵投递名亦见 `DHL.apk`，体积 `4,293,343` 字节）；包名 `cake.ice.reform`（三词随机英文词典包名）；恶意家族 `Anubis`；签名证书为泄露的 AOSP 测试签名密钥（leaked AOSP testkey）；远端配置引用 AWS S3 域名 `acs.amazonaws.com`；AndroidManifest 声明 26 项权限（核心运行态能力含 19 项关键权限及 `AccessibilityService` / `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`）；SHA-256 `b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Anubis_b74b65f68641_b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Anubis_b74b65f68641feb4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与快递清关异常短信诱饵投放

* **行为序列与强迫交互**：
  1. 攻击者冒充国际快递品牌 `DHL` 向受害者投递欺诈短信，虚构包裹清关或派送异常场景，诱导受害者点击链接下载并侧载安装恶意 APK（交付名 `DHL768.apk` / `DHL.apk`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以「DHL 包裹清关异常」为由发送短信诱骗用户侧载安装伪装的 `DHL.apk`（原有静态取证档案未收录完整短信逐字文本）。

#### 阶段 2：端内拉起无障碍设置与悬浮提示强迫授权

* **行为序列与强迫交互**：
  1. 恶意 `DHL` 应用启动后，保持顶部深色标题栏显示 `DHL`，随即自动跳转至 Android 系统 `Accessibility`（无障碍）设置页，并在界面底部持续叠加悬浮提示条 `Tooltip: You need enable Accessibility`，催促用户开启辅助功能。
  2. 用户点击进入 `Installed services` / `DOWNLOADED APPS` 列表后，可看到带黄色 `DHL` 图标的服务项（同页亦列出 `media player` 条目），诱导受害者手动将其开关由 `Off` 切换为开启状态。
* **真实诱骗原话 / 界面文案**：

> **【本样本实拍界面提示文案】**
> * 悬浮提示条：`"Tooltip: You need enable Accessibility"`（中文直译：提示：您需要启用无障碍功能）
> * 无障碍列表伪装服务名：`DHL`

![阶段 2 实景（本样本实拍截图）：应用保留 DHL 顶栏并拉起 Android Accessibility 设置页，底部弹出灰色悬浮提示“Tooltip: You need enable Accessibility”](../../assets/samples/android/b74b65f68641_emu_step1.png)

![阶段 2 实景（本样本实拍截图）：Android Accessibility“DOWNLOADED APPS”列表内展示黄色 DHL 图标恶意服务条目（当前为 Off）](../../assets/samples/android/b74b65f68641_emu_step2.png)

#### 阶段 3：内存无文件 DEX 加载与隐藏虚拟显示操控

* **行为序列与强迫交互**：
  1. 获取无障碍服务与 `SYSTEM_ALERT_WINDOW` / `MediaProjection` 等能力后，样本不将二阶段恶意代码写入本地磁盘，而是通过 `inmemory_dex_loader` 与 `dynamic_dex_loader` 直接在内存中解密并加载银行覆盖层核心 DEX 引擎。
  2. 结合 `virtual_display` 原语建立隐藏虚拟显示画面以执行后台隐蔽交互，并引用 AWS S3 托管配置端点 `acs.amazonaws.com` 拉取后续指令或注入配置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：目标网银/支付应用切前台劫持与 WebView 覆盖窃密

* **行为序列与强迫交互**：
  1. 内存加载的覆盖层引擎利用无障碍服务及 `QUERY_ALL_PACKAGES` 实时捕捉用户前台应用包名切换。
  2. 当用户打开网银或移动支付应用时，木马通过 `webview_js_interface` 与内嵌 HTML/JS 资产在原应用上方渲染全屏高仿 WebView 登录表单与银行卡核验页面，套取账号、口令、卡号与 CVV。
  3. 同步依托 `READ_SMS`、`RECEIVE_SMS` 与 `SEND_SMS` 权限拦截银行动态验证码（OTP），完成账户接管与资金盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同行为序列真机实拍参照）：侦测目标应用切前台后压栈的通用 WebView 登录覆盖层（示例如 Chameleon 同序列样本中渲染“Hey, Login Now”“Employee ID”“Next”与“Forgot password?”表单）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列包内提取参照）：移动网银覆盖层二阶段银行卡号核验表单（白底网页显示“Enter card details”、卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 结构**：经本地二进制取证校验，该 APK 未检测到商用加壳器，含 1 个 `classes.dex`（`4,764,364` 字节），Manifest 权限与核心原语调用链静态明文可读。
* **三词词典随机包名与同源构建指纹**：包名 `cake.ice.reform` 由三个随机英文单词拼接而成，与同周捕获的 `TeaBot DHL` 样本（`subject.exhaust.play`）呈现出高度一致的三词词典包名生成器指纹，且均使用泄露的 AOSP 测试签名密钥（leaked AOSP testkey）签发。
* **四大高危执行原语并发**：DEX 静态字节明文命中 `inmemory_dex_loader`（内存无文件加载 DEX）、`dynamic_dex_loader`（动态 DEX 加载）、`virtual_display`（隐藏虚拟显示操控）与 `webview_js_interface`（WebView JS 注入桥接），同时内嵌 15 份 HTML/JS 资产并引用 AWS S3 配置路径 `acs.amazonaws.com`。
* **Manifest 高敏权限与组件命中**：声明 26 项权限，完整覆盖 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案无新增独立外部网页报告（本档案为基于本地捕获在野样本的独立静态逆向与实机截图取证剖析，关联父级背景事件：`[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密`）。
* **真实下载样本**：
  * MalwareBazaar 归档：[b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230](https://bazaar.abuse.ch/sample/b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230/)
  * 完整 SHA-256：`b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Anubis_b74b65f68641_b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Anubis_b74b65f68641feb4.apk`（解包副本：`诱骗类调研wiki/corpus/samples/unpacked/b74b65f68641feb4/b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.apk`）
