# [事件] Lazarus Stealer伪装实用工具GiftFlipSoft诱导授予默认短信角色与使用情况访问及悬浮层权限隐身窃密案

* **攻击类型**：Android 银行窃密木马（Banking Trojan） · 实用工具伪装 + 诱导授予默认短信角色、使用情况访问与悬浮窗组合高危权限 + 隐身 WebView 钓鱼覆盖与短信 OTP 拦截
* **活跃时间与地区**：由 CYFIRMA 率先披露并经 Zimperium 跟进扩展分析（具体首发日期原文未披露） · 俄罗斯（定向针对俄语区 Android 用户） · Zimperium 在初始公开样本之外主动检出额外 **46 份**关联样本
* **涉事软件与样本**：
  * **恶意家族**：`Lazarus Stealer`（Android 银行木马）
  * **伪装应用名**：`GiftFlipSoft`（伪装为合法实用工具应用）
  * **核心诱骗权限组合**：默认短信应用角色（Default SMS role）、应用使用情况访问权限（Usage Access）、悬浮窗覆盖权限（Overlay capabilities）
  * **样本哈希与 C2**：报告关联初始披露样本及 46 份扩展样本（原文正文未直接列出包名、SHA-256 哈希或 C2 域名，由 CYFIRMA 原报告与 Zimperium 外部仓库维护）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装实用工具引流安装

* **行为序列与强迫交互**：
  1. 攻击者将 `Lazarus Stealer` 银行木马伪装为名为 `GiftFlipSoft` 的正常实用工具应用，面向俄罗斯 Android 用户分发并诱导安装启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内诱导授予三项高危权限

* **行为序列与强迫交互**：
  1. 应用启动后向受害者集中索取三项关键侵入性权限与系统角色：默认短信应用角色（Default SMS role）、应用使用情况访问权限（Usage Access）与悬浮窗覆盖权限（Overlay capabilities）。
  2. 受害者在实用工具伪装下逐一批准上述授权，使木马同时具备前台应用感知、顶层界面覆盖与全量短信拦截能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：抹除桌面图标与任务列表实现完全隐身

* **行为序列与强迫交互**：
  1. 关键权限获取完成后，木马立即从设备桌面启动器（Launcher）以及系统最近任务列表（Recent lists）中隐藏自身入口与卡片。
  2. 随后转入纯后台持久化服务运行，在不被用户察觉的情况下持续驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：前台银行检测、动态 WebView 覆盖与短信 OTP 窃密

* **行为序列与强迫交互**：
  1. 利用使用情况访问权限持续监控用户前台切换的应用活动，一旦检测到真实手机银行应用启动，即通过悬浮窗能力动态加载远端 WebView 钓鱼页面覆盖于真银行界面之上，诱导受害者输入账号登录凭据。
  2. 同时借助默认短信应用角色在后台静默拦截银行下发的一次性验证码（OTP），并将窃取的凭据与验证码经持久化后台服务回传至 C2 基础设施。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Rapid Response: Zimperium Detects GiftFlipSoft / Lazarus Stealer Abusing Default SMS Role, Usage Access & Overlays](https://zimperium.com/blog/rapid-response-zimperium-detects-lazarus-stealer-campaign-with-full-coverage-and-additional-samples)
