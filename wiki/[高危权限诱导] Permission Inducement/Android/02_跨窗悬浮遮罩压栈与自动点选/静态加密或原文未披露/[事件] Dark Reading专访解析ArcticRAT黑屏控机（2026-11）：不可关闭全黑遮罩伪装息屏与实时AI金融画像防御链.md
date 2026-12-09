# [事件] Dark Reading专访解析ArcticRAT黑屏控机（2026-11）：不可关闭全黑遮罩伪装息屏与实时AI金融画像防御链

* **攻击类型**：高危权限诱导 · 假冒应用商店侧载 ＋ Android 无障碍服务（Accessibility Services）滥用 ＋ 不可关闭全黑遮罩伪装息屏实时远控（Hidden Remote Control）＋ 大模型驱动受害者金融资产画像
* **活跃时间与地区**：2026 年 7 月起追踪到的 ArcticRAT 2.0 活跃波次（Dark Reading 于 2026 年 11 月报道并专访 Zimperium 首席科学家 Nico Chiaraviglio） · 全球范围（移动银行、加密货币与企业移动终端） · 早期版本定向针对 **11** 款特定加密货币应用；7 月以来 Zimperium 分析师共追踪到 **78** 枚独立恶意样本（含 **42** 个释放器 dropper 样本与 **36** 个核心载荷 payload）、**21** 个 C2 IP 地址以及 **129** 条用于远程控制、窃密与设备操纵的独立命令
* **涉事软件与样本**：恶意家族 **ArcticRAT** / **ArcticRAT 2.0**（由早期定向加密货币窃密木马演化为支持实时交互的全功能 Android RAT）；投递载体包括仿冒 **Google Play** 的高仿真落地页及 **Amazon Web Services（AWS）** 存储桶直链分发（具体涉诈域名、包名与样本哈希未在 Dark Reading 专访报道正文公开）；核心依赖权限为 Android `Accessibility Services` 及屏幕覆盖层（overlay）与录屏/投屏能力；服务端集成外部大模型接口 **xAI Grok** API 用于自动研判被盗应用清单与短信金融价值

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告、短信钓鱼与高仿 Google Play 落地页诱装

* **行为序列与强迫交互**：
  1. ArcticRAT 2.0 运营团伙通过恶意广告（malvertising）、短信钓鱼（smishing）以及第三方论坛帖子，将潜在受害者引流至嵌有恶意载荷的外部网页。
  2. 攻击者的核心入口载体为“高仿真冒充 Google Play 的落地页（a landing page that convincingly impersonated Google Play）”，诱骗目标点击下载并安装伪装应用；在部分案例中，攻击者还直接利用 **Amazon Web Services（AWS）** 存储桶向 Android 设备下发恶意安装包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 / 界面伪装】**
> * 攻击者利用高仿真仿冒 Google Play 商店页面诱导受害者将恶意 Android 应用视为正规应用商店分发包进行下载安装（原文未披露具体页面逐字文本）。

#### 阶段 2：诱导授予无障碍权限与全量设备侦察

* **行为序列与强迫交互**：
  1. 应用安装启动后，沿用前代机制诱导受害者开启 **Android 无障碍服务（Accessibility Services）** 权限，借此与命令与控制（C2）服务器建立持续连接。
  2. 木马首先采集受损设备基础状态并回传至攻击者，包括设备地理位置、电池电量、屏幕状态、Wi-Fi 连接情况以及当前正在运行的活跃应用，随后攻击者可基于受害者设备环境和已安装应用动态选择开启哪些监控或控制功能（涵盖 129 条远控指令）。
* **真实诱骗原话 / 界面文案**：原文未披露权限引导弹窗的逐字文案。

#### 阶段 3：调用 xAI Grok 大模型实施实时金融资产画像

* **行为序列与强迫交互**：
  1. 为解决海量受感染设备数据的筛选瓶颈，新版 ArcticRAT 集成了对 **xAI Grok** 模型的远程 API 调用能力，攻击者可远程激活该功能。
  2. 恶意体系利用 LLM 自动分析受害者的已安装应用列表，识别其中的银行、加密货币与交易平台应用；同时自动读取并筛查窃取到的手机短信（SMS），将日常通信与促销广告从一次性验证码（OTP）、账户余额变动及交易通知中剥离出来，甚至在回传 C2 前先行评估受害者的财务状况（estimate a victim's financial standing），精准锁定高价值盗转目标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：拉起“完全纯黑、不可关闭”遮罩伪装息屏并实施实时盗转

* **行为序列与强迫交互**：
  1. 当锁定高价值目标并接入实时远程控制（live remote control）时，ArcticRAT 不再依赖容易引起怀疑的假冒登录页面，而是利用合法 Android 屏幕覆盖特性，在屏幕最顶层拉起一个 **“完全纯黑、不可关闭”（`"completely black, un-dismissible"`）** 的全屏遮罩层。
  2. 该纯黑不可关闭遮罩令手机看起来如同正常息屏锁定或已关机（making the device appear locked or powered off），受害者因此不会产生心理警觉。
  3. 在纯黑遮罩掩护下，攻击者通过实时屏幕流（live screen streaming）、按键记录（keystroke capture）、麦克风监听以及短信/通讯录/通话记录窃取等能力实时操纵受害者设备上的合法金融或加密应用完成资金盗转；此外，木马还具备窃取或篡改设备锁屏凭据（steal or change device lock-screen credentials）的功能，严重时可将受害者直接锁死在自己手机之外。
* **真实诱骗原话 / 界面文案**：原文披露该阶段核心对抗视觉欺骗为无文字提示的 `"completely black, un-dismissible"`（“完全纯黑、不可关闭”）全屏遮罩，使终端外观等同于锁屏或关机状态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ArcticRAT Cybercrime Gang Profiles Victim Finances With AI - Dark Reading](https://www.darkreading.com/mobile-security/arcticrat-cybercrime-gang-profiles-victim-finances-ai)
