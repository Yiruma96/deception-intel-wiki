# [事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案

* **攻击类型**：恶意软件即服务（MaaS）信息窃密与凭据诱导（仿冒品牌鱼叉式钓鱼、恶意广告及虚假 CAPTCHA 验证码诱导执行，批量窃取凭据、金融账户与加密钱包）
* **活跃时间与地区**：2022 年起在地下论坛售卖 · 2025 年 3 月 16 日 – 5 月 16 日仅两个月内全球检测到超 **394,000 台** Windows 计算机感染 · 2025 年 5 月 13 日微软 DCU 提起民事诉讼，5 月 21 日联合多国执法机构公布捣毁 **约 2,300 个**核心域名（其中超 **1,300 个**含 Europol 协助处置的 **300 个**域名被重定向至微软沉洞，**900+** 域名展示查封公告页）· 波及酒店业、游戏社区、教育系统及制造、电信、物流、金融、医疗等关键基础设施
* **涉事软件与样本**：恶意家族 `Lumma Stealer`（“Lumma”）；核心开发者代号 `Shamel`（据称驻俄罗斯，2023 年 11 月自述拥有约 `400` 名活跃客户）；MaaS 订阅分级为 `Experienced`（$250）、`Professional`（$500）、`Corporate`（$1000）及源码级（Source）；仿冒品牌包括 `Booking.com` 与 `Microsoft`；下游买方包含勒索团伙 `Octo Tempest`（`Scattered Spider`）；原文未披露具体样本哈希或单条恶意域名列表

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（MaaS 分发、鱼叉钓鱼与恶意广告）

* **行为序列与强迫交互**：
  1. 主开发者 `Shamel` 通过 Telegram 及俄语地下论坛运营 `Lumma Stealer` 商业化生态，提供定制木马构建、免杀混淆分发工具及在线窃密管理面板，并以鸟形标志和商业化口号对外招揽数百个下游威胁团伙。
  2. 下游攻击者通过仿冒 `Booking.com`（2025 年 3 月监测到针对酒店团队的钓鱼活动）、仿冒 `Microsoft` 品牌邮件以及搜索引擎恶意广告（malvertising）向全球个人、教育机构、游戏社区及企业目标投递诱饵。
* **真实诱骗原话 / 界面文案**：

> **【MaaS 商业推广标语（开发者 Shamel 对外宣传文案）】**
> * "peace, lightness, and tranquility"（“和平、轻盈与宁静”——用于阐释其鸟形品牌标志寓意）
> * "making money with us is just as easy"（“与我们一起赚钱同样轻松”）
>
> **【原文转述话术（仿冒 Booking.com 钓鱼邮件）】**
> * 邮件伪装为 `Booking.com` 发给酒店工作团队的通知，声称住客反馈遇到预订或入住相关问题并投诉，诱导工作人员点击查验。

#### 阶段 2：诱导交互与假验证码执行（Fake CAPTCHA）

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼邮件链接或恶意广告后进入伪造网页，页面向用户弹出高仿人机验证（`rCAPTCHA` / 假 CAPTCHA）弹窗。
  2. 界面提示用户确认“机器人还是人类”并引导勾选验证框或执行后续欺骗性验证步骤，借此绕过邮件网关与常规安全软件拦截，触发 `Lumma Stealer` 载荷在 Windows 终端落地。
* **真实诱骗原话 / 界面文案**：

> **【假 CAPTCHA 验证弹窗文案】**
> * "Robot or human?"（“机器人还是人类？”）
> * "I'm not a robot"（“我不是机器人”）

#### 阶段 3：终端静默驻留与凭据/资产收割

* **行为序列与强迫交互**：
  1. `Lumma Stealer` 在受害者 Windows 终端执行后，在不触发明显用户感知的情况下全面扫描并提取本地存储的高价值敏感数据。
  2. 窃取范围覆盖浏览器与系统保存的登录密码、信用卡信息、银行账户凭据以及加密货币钱包资产数据，并持续回传至由约 2,300 个恶意域名支撑的后端基础设施。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：地下变现、勒索二次利用与全球联合捣毁

* **行为序列与强迫交互**：
  1. 窃密数据汇聚至 Lumma 在线门户与地下黑市交易渠道，被用于直接盗刷银行账户、勒索学校、中断关键服务，或售予 `Octo Tempest`（`Scattered Spider`）等勒索软件团伙作为企业内网初始访问入口。
  2. 2025 年 3 月 16 日至 5 月 16 日期间微软累计观测到超 394,000 台 Windows 设备感染；2025 年 5 月 13 日微软 DCU 依据佐治亚州北区联邦地方法院裁定联合美国司法部（DOJ）、Europol EC3、日本 JC3 及 ESET、Bitsight、Lumen、Cloudflare、CleanDNS、GMO Registry 等机构，集中扣押、关停与沉洞接管约 2,300 个核心域名及中央控制基础设施。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Lumma Stealer 全球 Windows 终端感染与遇阻分布热力图](../../assets/report_screenshots/p2_cred/blogs-microsoft-com-d7bc9d4bdd_8c5c83de.png)

![阶段 4 实景（报告原图）：微软联合执法机构接管 900 余个 Lumma 恶意域名后展示的查封公告页](../../assets/report_screenshots/p2_cred/blogs-microsoft-com-d7bc9d4bdd_10b62919.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Disrupting Lumma Stealer: Microsoft leads global action against favored cybercrime tool - Microsoft DCU](https://blogs.microsoft.com/on-the-issues/2025/05/21/microsoft-leads-global-action-against-favored-cybercrime-tool)
