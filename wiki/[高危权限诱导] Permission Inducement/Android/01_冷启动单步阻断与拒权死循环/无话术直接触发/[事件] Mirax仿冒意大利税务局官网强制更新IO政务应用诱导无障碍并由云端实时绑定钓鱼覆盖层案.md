# [事件] Mirax仿冒意大利税务局官网强制更新IO政务应用诱导无障碍并由云端实时绑定钓鱼覆盖层案

* **攻击类型**：高危权限诱导（无障碍服务滥用） · 仿冒政务/应用更新侧载投递与服务端驱动覆盖层接管（Device Takeover RAT）
* **活跃时间与地区**：2026年3月至9月（中东、土耳其及非洲零售银行客户，研究人员估算数千台设备受感染，并刻意选择开斋节假期及7月下旬等警惕性较低时段投放）；2026年11月（CERT-AGID 披露针对意大利用户的最新活动；IsacChain 报道日期为2026年11月19日）
* **涉事软件与样本**：恶意家族 `Mirax`（Android）；伪装对象为意大利税务局（Agenzia delle Entrate）官网、意大利官方政务应用 `IO`、免费视频流媒体应用内恶意广告、`Google Play Services` 伪装组件及二阶段加载器 `Tiktok 18+`（旧档案记载）；关键服务端指令与权限为 Android `AccessibilityService`（无障碍服务）、`addHtmlInjectionConfig`、`requestPermission`（旧档案援引 Group-IB 披露）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿政务站引流与多渠道伪装触达

* **行为序列与强迫交互**：
  1. 意大利方向活动中，攻击者构建高度仿冒意大利税务局（Agenzia delle Entrate）视觉风格的钓鱼网站诱导访问。
  2. 中东、土耳其与非洲早期战役中，攻击者借由免费流媒体应用内置恶意广告或伪造 `Google Play Services` 组件，将用户跳转至外部下载器及二阶段载荷（旧档案指出曾借低信誉流媒体应用投递 `Tiktok 18+`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒意大利税务局页面向访问者提示下载所谓官方政务应用 `IO` 的“紧急更新”（`"what appears to be an urgent update for the IO app"`）；其余变体通过免费流媒体应用内置广告引导跳转外部安装器或伪装 `Google Play Services` 组件。

#### 阶段 2：诱导绕过官方商店侧载恶意 APK

* **行为序列与强迫交互**：
  1. 诱导用户脱离官方 Google Play 商店，从外部链接直接下载并侧载名为 `IO` 紧急更新的恶意 APK 安装包。
  2. 恶意安装包本地保留极简逻辑以降低静态审计可见性，为后续云端动态能力加载铺路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱授无障碍核心权限与按需动态扩权

* **行为序列与强迫交互**：
  1. 安装后请求授予 Android `AccessibilityService`（无障碍服务）权限，作为整条接管链路的核心控制支点。
  2. 服务端可在运行时通过 `requestPermission` 指令按需下发附加系统权限请求，扩大设备控制面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：云端下发覆盖层与实机网银盗转

* **行为序列与强迫交互**：
  1. C2 服务端通过 `addHtmlInjectionConfig` 动态下发目标银行包名与 HTML 钓鱼覆盖层模板，在本地正当银行应用之上弹框窃取登录凭据。
  2. 依托无障碍权限实时查看并远程操控屏幕，拦截短信及一次性验证码（OTP）、捕获设备 PIN 码或解锁图案。
  3. 直接操纵受害者手机内已安装的合法银行客户端发起未授权资金转账（强密码与常规认证机制在设备被完全接管后均告失效）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [From Streaming to Stealing: Mirax Server-Side Android Device Takeover (addHtmlInjectionConfig) - Group-IB](https://www.group-ib.com/blog/mirax-android-device-takeover-rat)
  * [Mirax: Fake Agenzia delle Entrate & IO Government App Update Stealing Banking Credentials - IsacChain](https://www.isacchain.com/blog/mirax-the-fake-io-app-stealing-banking-credentials-and-taking-over-your-smartphone)
