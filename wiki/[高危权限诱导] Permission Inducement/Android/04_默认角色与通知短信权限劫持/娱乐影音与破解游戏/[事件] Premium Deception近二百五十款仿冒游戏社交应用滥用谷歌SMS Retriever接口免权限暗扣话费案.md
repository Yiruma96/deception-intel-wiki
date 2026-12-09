# [事件] Premium Deception近二百五十款仿冒游戏社交应用滥用谷歌SMS Retriever接口免权限暗扣话费案

* **攻击类型**：运营商代计费欺诈（话费暗扣） · 合法 API 滥用与防御规避
* **活跃时间与地区**：2025 年 3 月至 2026 年 1 月第二周（持续约 10 个月，披露时部分基础设施仍在线） · 马来西亚（68.2%）、罗马尼亚（15.6%）、泰国（15.1%）、克罗地亚（1.0%） · 定量指标：累计捕获近 250 款恶意应用、拆解出 3 类演化变种，滥用至少 12 个运营商增值短信短号。
* **涉事软件与样本**：仿冒应用覆盖 Minecraft、Grand Theft Auto（GTA）、Facebook Messenger、Instagram Threads、TikTok、Fortnite、Farming Simulator 25、Counter-Strike 2 等热门游戏与社交软件；恶意基础设施域名包括 `apizep.mwmze[.]com`、`modobomz[.]com`、`api.modobomco[.]com`、`onesignalmdb.modobomz[.]com`、`onesignal.mwmze[.]com` 及 Telegram Bot 回传通道；目标运营商涵盖 DiGi、Maxis、Celcom、U Mobile、TrueMove H、AIS、dtac TriNet、Vodafone、Orange、Telekom、A1/VIP、Telemach、T-Mobile；关键滥用能力涉及 Google `SMS Retriever API`、隐藏 WebView、`CookieManager` 及 Wi-Fi 控制。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门品牌仿冒与多平台精准引流

* **行为序列与强迫交互**：
  1. 攻击者制作近 250 款盗用国民级游戏（Minecraft、GTA、Fortnite 等）与社交应用（Facebook Messenger、Instagram Threads、TikTok 等）图标的恶意 APK，经 Facebook、TikTok 与 Google 搜索等渠道投放诱导侧载。
  2. 样本内置结构化自定义 HTTP Referrer 追踪标识（包含仿冒名、目标国家、分发平台与运营商代号），以便幕后团伙统计各社交渠道与伪装身份的安装转化率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体投放话术。

![阶段 1 实景（报告原图）：Premium Deception 战役仿冒 Minecraft、GTA、Threads、TikTok、Messenger 等热门游戏与社交应用的图标合集](../../../../assets/report_screenshots/p1_perm/zimperium-com-0ebfa44e7f_3e053bbb.png)

#### 阶段 2：SIM 运营商地理围栏与良性伪装规避

* **行为序列与强迫交互**：
  1. 恶意应用启动后读取设备 SIM 卡运营商标识（MCC-MNC），与内置的四国目标运营商清单进行比对。
  2. 若受害者不属于目标运营商，应用自动降级展示良性网页（如 `apkafa[.]com` / APKafe 门户页面），规避动态分析沙箱检测与用户卸载。
  3. 针对目标用户，部分变种在前台加载看似正常的网页并自动模拟随机点击和滚动浏览，以此掩盖后台正在进行的计费交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Premium Deception 目标运营商分布占比（左）与马来西亚、罗马尼亚、泰国、克罗地亚四国分布（右）](../../../../assets/report_screenshots/p1_perm/zimperium-com-0ebfa44e7f_6f3e73e0.png)

#### 阶段 3：伪装验证弹窗、强制切网与免权限截码订购

* **行为序列与强迫交互**：
  1. **变种 1（自动化订阅引擎）**：针对马来西亚 DiGi 用户，应用弹出马来语伪造弹窗将扣费认证包装为游戏账号验证；同时程序化关闭设备 Wi-Fi 强制流量经由蜂窝网络以满足运营商计费认证要求，并在隐藏 WebView 中经由攻击者中转页跳转至官方代计费页面。
  2. 恶意软件滥用本用于合法便捷登录的 Google `SMS Retriever API`，在无需弹出传统短信读取权限框的情况下截获运营商下发的一次性确认码（TAC/OTP），随后在隐藏页面自动完成请求验证码、填入确认码与点击最终确认按钮的闭环。
  3. 针对马来西亚 Maxis/U Mobile、泰国及罗马尼亚、克罗地亚部分运营商，样本亦结合直接发送增值订阅短信，并采用首轮触发后延迟 60 秒与 90 秒分批发送的定时策略以规避运营商反欺诈频控。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（马来语伪造游戏验证弹窗）】**
> * 面向马来西亚 DiGi 用户弹出马来语伪造确认对话框，诱导受害者误以为正在完成游戏账号身份验证，实则配合后台完成付费运营商增值业务订阅授权。

#### 阶段 4：动态目标下发、Cookie 窃取与 Telegram 实时战报

* **行为序列与强迫交互**：
  1. **变种 2（多阶段订阅与 Cookie 窃取）**：针对泰国目标，应用从远控服务器动态拉取最新订阅指令与短号配置；对 TrueMove H 用户在关闭 Wi-Fi 加载隐藏计费页后，调用 Android `CookieManager` 接口窃取计费会话 Cookie，并将后台加载页面的 HTML 源码持续回传至 C2 服务器用于迭代优化绕过效果。
  2. **变种 3（Telegram 实时监控）**：每当完成安装、获权或暗扣短信发送等关键步骤，样本即经 Telegram Bot API 向攻击者私有频道实时上报设备标识、时间戳、仿冒应用名、分发来源、运营商及执行结果。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **三阶段模块化演化**：整个战役横跨 10 个月，形成由隐藏 WebView 自动化交互（变种 1）、远控动态下发与分时发信及会话 Cookie 窃取（变种 2）、Telegram 实时遥测回传（变种 3）构成的完整商业化欺诈体系。
* **核心绕过机理**：以合法 Google `SMS Retriever API` 替代敏感短信读取权限获取验证码，结合程序化关闭 Wi-Fi 强制蜂窝链路认证、非目标卡回退良性页面以及前台拟人化自动滚动，显著降低传统静态签名与权限弹窗的拦截率。
* **防御与检测要点**：需依赖端侧动态运行时行为检测与网络侧 Web 内容过滤，综合识别非官方签名品牌仿冒、异常调用 `SMS Retriever` 叠加隐藏 WebView 访问运营商计费网关及可疑 C2 外联行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Premium Deception: ~250 Fake Gaming & Social Apps Abusing Google SMS Retriever API for Carrier Billing Fraud - Zimperium](https://zimperium.com/blog/premium-deception-uncovering-a-global-android-carrier-billing-fraud-campaign)
