# [事件] Broadcom赛门铁克通报Copybara仿冒N26银行远控链（2026-07）：语音钓鱼Fake Control面板、设备认证APK与无障碍接管

* **攻击类型**：高危权限诱导（TOAD 语音钓鱼协同恶意侧载、虚假“设备认证文件”伪装、过度无障碍权限授权）/ 移动银行远控木马（RAT）
* **活跃时间与地区**：2026 年 7 月 30 日（Broadcom Symantec 援引 D3Lab 研究发布官方防护通告） · 针对欧洲数字银行 **N26** 客户 · 原文未披露具体感染数量或涉案金额
* **涉事软件与样本**：
  * **恶意家族**：**Copybara** Remote Access Trojan (RAT)
  * **攻击控制面板**：`"Fake Control 1.0"`（实时监控受害者页面输入、窃取凭据并动态推送恶意下载的管理面板）
  * **仿冒对象与伪装载体**：仿冒 N26 银行官方客服来电、仿冒 N26 品牌登录页；恶意 APK 伪装为“设备认证文件（device certification file）”
  * **高危权限**：过度 Android `AccessibilityService`（无障碍服务）权限
  * **安全厂商检出特征（Symantec）**：移动端检测为 `Android.Reputation.1`、`Android.Reputation.2`、`AppRisk:Generisk`；Web 侧通过 WebPulse 覆盖已观测域名与 IP

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充 N26 客服语音钓鱼与引导访问 `Fake Control 1.0` 登录页

* **行为序列与强迫交互**：
  1. 攻击者通过虚假客户支持电话（spoofed customer support calls / 语音钓鱼）联系 N26 银行受害者，声称对方必须完成一次例行账户认证（routine account certification）。
  2. 在通话指引下，受害者被重定向至由 `"Fake Control 1.0"` 管理面板实时操控的仿冒 N26 品牌登录网页。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（冒充 N26 客服语音钓鱼说辞）】**
> * 来电者冒充 N26 官方客户支持人员，声称受害者必须进行例行账户认证（routine account certification），并引导其打开仿冒品牌登录页面。

#### 阶段 2：面板实时窃密并推送“设备认证文件”恶意 APK

* **行为序列与强迫交互**：
  1. 受害者在仿冒页面输入银行登录信息期间，攻击者通过 `"Fake Control 1.0"` 管理面板实时监控其键盘输入并窃取网银凭据。
  2. 凭据一经得手，操作员立即通过该面板向受害者页面动态推送恶意下载提示，要求其下载并安装一个伪装为“设备认证文件（device certification file）”的恶意 Android 应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（恶意安装包伪装名义）】**
> * 窃取凭据后，界面提示受害者安装一个伪装成“设备认证文件”（device certification file）的应用程序以继续认证流程。

#### 阶段 3：诱导授予过度无障碍权限以激活 Copybara RAT

* **行为序列与强迫交互**：
  1. 恶意 APK 安装完成后，应用界面欺骗受害者授权过度的 **无障碍服务（Accessibility）** 权限。
  2. 受害者一旦开启无障碍权限，**Copybara** 远控木马（RAT）即被正式激活部署，获取对设备的深层交互与控制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱导开启无障碍权限时的具体弹窗文案。

#### 阶段 4：击键记录、动态 OTP 窃取、篡改设置与未授权转账

* **行为序列与强迫交互**：
  1. 部署完成的 Copybara RAT 持续在后台记录受害者击键内容，并拦截窃取动态一次性验证码（dynamic one-time codes）。
  2. 木马进一步篡改覆盖系统安全设置（override system settings），并直接利用窃取的信息和设备通道发起未授权金融资金转账（unauthorized financial transfers）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Copybara Android malware spread via legitimate app impersonation - Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/copybara-android-malware-spread-via-legitimate-app-impersonation)
