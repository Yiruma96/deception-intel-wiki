# [sample] Android_Hydra_Chrome_5Alias_DualSigned_AMap_Overlay_9cf1ad53（2024-02 Hydra 仿 `Chrome` 5 入口别名与高德/友盟 SDK 混淆银行木马实样剖析）

* **攻击类型**：密码框诱导 · 仿冒 `Chrome` 浏览器的 Android 银行覆盖与动态 DEX 加载木马（AOSP+NP 双证书 + 5 入口别名换标 + 商业 SDK 字符串填充抗静态分析）
* **活跃时间与地区**：`2024-02-04`（MalwareBazaar 捕获） · 面向欧洲移动网银用户群体 · 关联定量指标为单包实样 `4,166,220` 字节（约 4.17 MB），声明 `28` 项权限
* **涉事软件与样本**：
  * **伪装标识与家族**：应用显示名与图标均仿冒 `Chrome`（原始交付文件名 `chrome.apk`） · 所属家族 `Hydra`
  * **包名与组件特征**：随机生成包名 `com.lzqpbjlnr.lmrmmdyei`（`28` 项权限，声明 `5` 个 Launcher 活动别名，同时开启无障碍服务 `a11y=1`、设备管理 `admin=1` 与通知监听 `notif=1`）
  * **双签名证书**：同时携带泄露 AOSP 测试密钥与南京 `CN=np`（NP Manager）双证书
  * **关键代码痕迹与混淆填充**：DEX 命中 `dynamic_dex_loader` 与 `keyguard_pin_check`，内嵌 `3` 份 HTML/JS 资产；刻意混入友盟（`developer.umeng.com`）与高德定位（`lbs.amap.com`）正规商业 SDK 字符串，并遗留内网调试测试地址 `10.38.162.35:9085`
  * **样本哈希**：SHA-256 `9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hydra_9cf1ad53db4a_9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_9cf1ad53db4a31e4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒 Chrome 更新侧载与多入口图标伪装）

* **行为序列与强迫交互**：
  1. 攻击者以浏览器或安全插件更新为诱饵，分发名为 `chrome.apk` 的恶意安装包（包名 `com.lzqpbjlnr.lmrmmdyei`），诱使受害者绕过官方应用商店完成侧载。
  2. 安装包在 `AndroidManifest.xml` 中注册多达 `5` 个 Launcher 入口别名（activity-alias），借多入口换标与图标伪装维持桌面入口混淆与驻留弹性。
* **真实诱骗原话 / 界面文案**：原文未披露投递落地页具体文本。

#### 阶段 2：端内强迫交互与四步无障碍开启教学

* **行为序列与强迫交互**：
  1. 应用冷启动后展示全屏白底高仿 Chrome 教学引导页，顶部放置彩色 Chrome 图标，以「最新版 Chrome 必须开启无障碍权限才能正常工作」为理由，列出从 `Settings` 到开启 `Chrome` 服务的四步详细操作指引。
  2. 页面底部设置唯一的蓝色 `GO TO SETTINGS` 按钮诱导直接跳转系统设置，未提供取消或跳过选项；同时界面顶部叠加黑底系统通知横幅同步催促开启无障碍权限。
* **真实诱骗原话 / 界面文案**：

> **【仿 Chrome 无障碍引导页与通知横幅文案（实测截屏原文）】**
> * 顶部黑底通知条：`"Chrome / In order for the latest version of Chrome to work, you w.."`（Chrome / 为使最新版 Chrome 正常工作，您需……）
> * 页面主标题：`"In order for the latest version of Chrome to work, you will need to enable accessibility. Please follow the steps below:"`（为使最新版 Chrome 正常工作，您需要启用无障碍功能。请按以下步骤操作：）
> * 分步引导项：
>   * `"Step 1 - Go to “Settings”"`（第 1 步 - 前往“设置”）
>   * `"Step 2 - Open “Accessibility”"`（第 2 步 - 打开“无障碍”）
>   * `"Step 3 - Open “Installed Services”"`（第 3 步 - 打开“已安装的服务”）
>   * `"Step 4 - Turn “Chrome” on"`（第 4 步 - 开启“Chrome”）
> * 底部唯一按钮：`"GO TO SETTINGS"`（前往设置）

![阶段 2 实景（本样本实采 · 引导页）：仿 Chrome 四步无障碍开启引导页（画面实景：白底页面顶部展示彩色 Chrome 标志，加粗英文提示须启用无障碍方可运行最新版 Chrome，依次列明 Step 1 至 Step 4，底部设蓝色“GO TO SETTINGS”按钮）](../../../../assets/samples/android/9cf1ad53db4a_emu_step1.png)

![阶段 2 实景（本样本实采 · 通知催促态）：顶部叠加黑底 Chrome 通知横幅的引导界面（画面实景：在同款仿 Chrome 无障碍四步教学页顶部弹出黑底通知条，展示“Chrome”与“In order for the latest version of Chrome to work, you w..”，底部仍为蓝色“GO TO SETTINGS”按钮）](../../../../assets/samples/android/9cf1ad53db4a_emu_step2.png)

#### 阶段 3：三高危权限站稳脚跟与动态二阶段加载

* **行为序列与强迫交互**：
  1. 诱导受害者在系统设置中授予无障碍服务权限（`a11y=1`）后，木马联动激活设备管理器（`admin=1`）与通知监听服务（`notif=1`）形成权限铁三角，既阻断普通卸载路径又可全量读取系统通知栏。
  2. 借助 DEX 中集成的 `dynamic_dex_loader` 原语，样本在运行期动态加载二阶段银行注入模块，避免全部银行攻击逻辑直接暴露在初始静态代码层。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗文案。

#### 阶段 4：窃密、银行覆盖层注入与锁屏 PIN/OTP 收割

* **行为序列与强迫交互**：
  1. 二阶段银行模块加载后，无障碍服务持续监控目标银行及支付应用切前台事件，一旦命中即瞬时弹出内嵌或下发的 WebView 登录与银行卡核验覆盖层，窃取受害者网银账号、密码及银行卡敏感要素。
  2. 同步触发 `keyguard_pin_check` 在锁屏界面或认证环节套取设备解锁 PIN 码，并由通知监听服务拦截银行发出的短信及推送 OTP 验证码完成盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露远端或二阶段动态加载覆盖层的具体局部银行页面文本。

![阶段 4 实景（同序列机制参照）：银行卡信息 WebView 覆盖层实景参照（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应获权后覆盖银行界面窃取卡密信息的典型形态）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **正规商业 SDK 噪音填充（对抗静态白名单降权）**：样本在 DEX URL 字符串列表中刻意混入大量正规商业 SDK 官方文档与服务域名——包括友盟统计 `developer.umeng.com` 与高德地图定位 `lbs.amap.com`，企图利用传统静态检测引擎的 SDK 白名单降噪机制掩盖真正负责二阶段银行注入的 `dynamic_dex_loader` 模块。
* **双证书重打包、5 入口别名与调试残留**：同时携带 `android@android.com`（泄露 AOSP 测试钥）与 `CN=np, L=南京`（NP Manager）双重签名；Manifest 声明 `5` 个 Launcher 活动别名及 `28` 项权限（`a11y=1 + admin=1 + notif=1`）；代码内遗留测试调试端址 `10.38.162.35:9085`，包内含 `3` 份 HTML/JS 资产及 `keyguard_pin_check` 锁屏检测原语。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md`）。
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（首次捕获日期 `2024-02-04`）
  * 完整 SHA-256：`9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hydra_9cf1ad53db4a_9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_9cf1ad53db4a31e4.apk`
