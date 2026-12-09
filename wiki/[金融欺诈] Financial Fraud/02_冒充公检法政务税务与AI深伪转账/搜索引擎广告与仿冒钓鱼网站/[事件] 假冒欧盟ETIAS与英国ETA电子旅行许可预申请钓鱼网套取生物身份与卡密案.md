# [事件] 假冒欧盟ETIAS与英国ETA电子旅行许可预申请钓鱼网套取生物身份与卡密案

* **攻击类型**：政务仿冒钓鱼（Government Impersonation Phishing）——借跨境电子旅行许可（EU ETIAS / UK ETA）新政生效窗口，通过搜索引擎赞助广告（Sponsored Search Results）引流至高仿官方门户网站，以“已开放申请”或“加急办理”话术诱骗旅客提交个人身份与申请资料并超额缴费（部分纯属欺诈不签发有效许可）
* **活跃时间与地区**：2024 年 6 月（Frontex 就 2025 年上半年即将实施的 ETIAS 发布预警）至 2025 年 4 月（英国 ETA 自 2025 年 4 月 2 日起对包括比利时在内的旅客强制实施，Safeonweb 于 2025 年 4 月 17 日发布预警） · 欧盟 30 个参与 ETIAS 的欧洲国家及英国（潜在波及约 60 个免签国家和地区的 14 亿潜在旅客，含比利时赴英旅客） · 定量指标：Frontex 已识别 **100 余个**（over 100）向非欧盟旅客提供 ETIAS 信息的非官方网站；假冒或非官方 UK ETA 网站单笔收费最高可达 **€100**（而英国政府官方申请费仅 **£16**，约合 **€18**）
* **涉事软件与样本**：
  * **被仿冒官方平台与唯一正版入口**：欧盟欧洲旅行信息与授权系统 ETIAS 官方门户（`europa.eu/etias`）、英国政府官方 ETA 网站及应用（`gov.uk`）
  * **涉诈载体**：Frontex 监测到的 **100 余个**非官方 ETIAS 网站（部分模仿官网版式、注册看似官方的域名或盗用受版权保护的欧盟素材）；Google 等搜索引擎顶部以“赞助广告（Sponsored Search Results）”形式展示的仿冒/非官方 `"ETA UK"` 申请网站（两份权威通报均未公开具体涉诈域名列表、应用包名或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借势跨境免签新政窗口与搜索引擎竞价引流

* **行为序列与强迫交互**：
  1. **EU ETIAS 场景（2024 年 6 月）**：针对欧盟计划于 2025 年上半年面向约 60 个免签国家和地区 14 亿潜在旅客启用 ETIAS 旅行授权的新规信息差，不法分子及可疑第三方批量搭建逾 100 个非官方 ETIAS 网站，针对非欧盟旅客发布有关适用对象与申请流程的错误信息，吸引搜索新政的旅客访问。
  2. **UK ETA 场景（2025 年 4 月）**：围绕英国政府自 2025 年 4 月 2 日起强制实施电子旅行授权（ETA）的要求，诈骗分子在 Google 等主流搜索引擎投放 `"ETA UK"` 关键词的赞助搜索广告（Sponsored Search Results），使其非官方网站链接长期占据搜索结果页面顶部位置，诱导准备赴英的旅客误点击进入。
* **真实诱骗原话 / 界面文案**：

> **【搜索引擎触发词】**
> * `"ETA UK"`（在 Google 等搜索引擎触发顶部赞助推广结果的高频检索词）

#### 阶段 2：仿冒官方政务门户视觉并虚构“已开放申请 / 加急通道”

* **行为序列与强迫交互**：
  1. 在 ETIAS 尚未正式投入运行、官方门户明确提示暂不接受任何申请的阶段，多个非官方站点公然宣称已可受理 ETIAS 申请。
  2. 涉诈站点通过注册看似官方的域名（domain names that seem official）、高度模仿 `europa.eu/etias` 官网版式、盗用受版权保护的欧盟官方素材（copyrighted EU materials），或在 UK ETA 场景中营造专业可靠的政府代办外观，降低受害者戒心。
  3. 针对临近出行的 UK ETA 申请者，部分涉诈站点在页面突出提供英国政府官方实际上并不存在的所谓“加急程序（urgent procedure）”，制造时间紧迫感并以此合理化高额收费。
* **真实诱骗原话 / 界面文案**：

> **【UK ETA 涉诈网页加急诱骗标签】**
> * `"urgent procedure"`（“加急办理/紧急审批程序”）
>
> **【原文转述话术（ETIAS 非官方站点页面宣称）】**
> * 多个非官方站点声称已开始受理 ETIAS 申请（`claim to already accept ETIAS applications`），向非欧盟旅客错误传达其适用范围与办理流程。

![阶段 2 实景（报告原图）：欧盟边境局 Frontex 发布的官方唯一 ETIAS 门户（europa.eu/etias）页面版式对照与防诈警示图（涉诈网站常仿冒该页面布局与欧盟视觉元素并谎称已开放申请）](../../../assets/report_screenshots/p3_ff/www-frontex-europa-eu-13b6bdd8ba_32269d01.png)

#### 阶段 3：高仿申请表单套取敏感个人身份信息

* **行为序列与强迫交互**：
  1. 受害者进入看似专业可信的假冒 ETIAS 或 ETA 网页后，被引导按流程填写个人资料。
  2. 据比利时网络安全中心（Safeonweb）披露，这类假冒 UK ETA 网站索取的个人详细信息与英国政府官方站点完全一致（`ask for the same details as the official site`），从而在表面合规的流程伪装下系统性收集受害者的敏感身份与旅行数据。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段表单内的逐字字段文本，仅确认涉诈网站索取与官方站点相同的全套个人申请信息。

#### 阶段 4：超额收取虚假审理费、窃取数据与拒绝交付有效许可

* **行为序列与强迫交互**：
  1. **UK ETA 场景**：在支付环节，涉诈或无资质中介网站向受害者收取远超英国官方定价（£16 / 约 €18）的费用，部分网站收费高达 **€100**。部分网站虽代为转办但无任何实际增值服务；而纯属欺诈的网站则在扣款并收集个人数据后，根本不会为受害者生成任何有效的 UK ETA 旅行许可。
  2. **EU ETIAS 场景**：Frontex 指出，此类可疑第三方站点不仅收取高昂（extortionate）费用，还会带来身份盗窃（identity theft）及个人数据保护泄露等严重后果。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段收款页面具体弹窗或提示原文。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Beware of risks posed by unofficial ETIAS websites - Frontex European Union](https://www.frontex.europa.eu/media-centre/news/news-release/beware-of-risks-posed-by-unofficial-etias-websites-eNZniu)
  * [Travelling to the UK? Beware of fake websites for ETA application | Safeonweb](https://safeonweb.be/en/news/travelling-uk-beware-fake-websites-eta-application)
