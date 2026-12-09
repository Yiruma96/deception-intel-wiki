# [事件] Google 2026安卓安全架构更新：Live Threat Detection新增无障碍透明覆盖层与短信转发AI检测及银行App来电真伪核验

* **攻击类型**：高危权限诱导 / 仿冒银行来电号码欺诈（Caller ID Spoofing）、无障碍不可见覆盖层（Accessibility Overlay）误触诱骗与恶意短信转发（SMS Forwarding）窃取一次性验证码（OTP）
* **活跃时间与地区**：2026年5月12日公布（覆盖 Android 11+、Android 16+ 及 Android 17 生态；银行来电核验首批在未来数周面向 Revolut、Itaú 与 Nubank 用户推出，默认防盗保护继巴西试点后推广至全球并覆盖阿根廷、智利、哥伦比亚、墨西哥、秘鲁及英国的 Android 10+ 设备） · 全球 · 报告援引数据指出此类来电仿冒驱动的社交工程诈骗与金融欺诈每年造成全球预估 9.8 亿美元（`$980M`）损失
* **涉事软件与样本**：涉诈手段涉及网络电话来电显示篡改（Caller ID Spoofing）、无障碍权限滥用（Accessibility permission / Accessibility Overlay）、隐藏或更改应用图标并后台启动、短信权限滥用与后台短信转发（SMS Forwarding）、非官方篡改版 Android OS 镜像；报告配图示例展示的端侧实时威胁检测告警目标应用名为 `Wifi Booster`；官方防御合作金融应用首批为 Revolut、Itaú、Nubank；报告未披露具体实样 SHA-256、包名、签名证书或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（网络电话篡改来电显示冒充金融机构客服）

* **行为序列与强迫交互**：
  1. 诈骗分子利用网络电话系统篡改主叫号码（Caller ID Spoofing），使来电显示看似来自受害者熟悉且信赖的银行或金融机构客服热线。
  2. 攻击者借仿冒的金融机构权威身份开展社交工程欺诈，诱骗受害者配合转账汇款、泄露账户凭据或按指示下载所谓安全应用。
  3. 作为端侧应对机制，Android 11 及以上版本推出「已验证金融来电（Verified Financial Calls）」防护（首批联动 Revolut、Itaú、Nubank）：当收到看似来自合作金融机构的来电且用户设备已安装并登录对应正版银行 App 时，系统会在后台静默向该银行 App 核验对方是否确在拨号；若银行 App 确认并未外呼，或命中银行预设的「仅接听不外呼（inbound-only）」号码，系统将直接挂断电话并向用户发出疑似银行仿冒诈骗告警。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗分子通过网络电话篡改来电显示（Caller ID Spoofing），冒充受害者信赖的银行或金融机构致电，诱导受害者相信来电真实性并进一步转账或泄露个人账户信息。

#### 阶段 2：诱导进入与下载 / 侧载（网页 APK 下载投毒与非官方篡改系统分发）

* **行为序列与强迫交互**：
  1. 除通话引导转账外，攻击者还通过 Chrome 等移动浏览器渠道诱骗用户下载恶意 APK 安装包，或向用户分发外观与官方 Android 系统高度相似的非官方篡改版操作系统镜像（unofficial, modified versions of the OS），试图在破坏设备完整性的同时隐藏恶意载荷。
  2. 为在下载与系统层提前拦截，Android 版 Chrome 在开启 Safe Browsing 时会在用户下载 APK 前对其执行已知恶意软件评估并提前阻断；Android 17 则在 Pixel 设备率先引入 Android OS 验证机制及公开只追加加密账本（append-only ledger），用于校验运行中的系统与 Google 签名官方应用及 GMS API 的真实性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限隐藏滥用（图标隐藏、后台唤醒与无障碍不可见覆盖层）

* **行为序列与强迫交互**：
  1. 恶意应用落地并骗取无障碍（Accessibility）等高危权限后，开始采取隐蔽持久化操作：修改或隐藏自身桌面应用图标，并从后台静默启动。
  2. 随后，恶意应用滥用无障碍权限在屏幕上持续绘制人眼无法察觉的不可见覆盖层内容（accessibility overlay），借由透明劫持点击区域诱骗用户在毫无防备的情况下误触并执行非预期操作（如授权敏感权限或确认转账）。
  3. 针对此类隐蔽交互对抗，Google 在 Android 17（下半年推送）为端侧 AI 引擎 Live Threat Detection 正式引入动态信号监测（dynamic signal monitoring），实时监控应用与系统交互中的“改/藏图标并后台自启”“滥用无障碍权限渲染不可见覆盖层”等可疑模式，并支持云端动态下发新规则；同时，Android 17 在开启 Advanced Protection 后直接禁止所有未被标记为无障碍工具的应用访问无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意应用利用已获取的无障碍权限，在屏幕顶层持续渲染人眼不可感知的透明内容（imperceptible content），诱骗用户在正常浏览或操作界面时误触非预期功能按键。

#### 阶段 4：窃密、盗刷与端侧 AI 实时告警拦截（短信 / OTP 转发与账户劫持）

* **行为序列与强迫交互**：
  1. 恶意应用同步利用已获取的短信（SMS）权限截获受害者收到的敏感一次性验证码（OTP），或通过后台将受害者收到的短信直接转发至攻击者控制的外部手机号码（SMS forwarding），以此劫持受害者私人及金融账户。
  2. Live Threat Detection 在 2026 年更新中正式将 `SMS forwarding`（应用向其他号码转发短信）与 `accessibility overlay`（无障碍不可见覆盖层）纳入核心高危实时告警类别；端侧检测一旦发现应用试图通过钓鱼窃密或暗中监控设备活动，即向用户弹出“发现不安全应用（Unsafe app found）”提示并引导一键卸载（如图示中对 `Wifi Booster` 的告警界面）。
  3. 此外，Android 现已默认对大多数应用将短信中的敏感 OTP 安全验证码自动隐藏 3 小时以防被恶意读取，并在 Android 17 中进一步集成聊天通知诈骗检测、运营商默认关闭 2G 开关以及基于硬件隔离（AISeal with pKVM）的隐私计算保护。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Google 官方公布的 Live Threat Detection 端侧 AI 实时威胁检测告警界面，提示发现不安全应用 Wifi Booster 并提供卸载处置按钮](../assets/report_screenshots/p1_perm/blog-google-9f9c10c8f9_282c5c15.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What's New in Android Security and Privacy in 2026 - Google Blog](https://blog.google/security/whats-new-in-android-security-privacy-2026)
