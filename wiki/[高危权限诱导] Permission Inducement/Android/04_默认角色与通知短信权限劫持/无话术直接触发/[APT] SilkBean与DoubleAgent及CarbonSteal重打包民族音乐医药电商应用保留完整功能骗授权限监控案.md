# [APT] SilkBean与DoubleAgent及CarbonSteal重打包民族音乐医药电商应用保留完整功能骗授权限监控案

* **攻击类型**：mAPT（移动高级持续性威胁）间谍软件行动 / 正版功能完整保留式应用重打包与定向钓鱼、仿冒第三方应用商店投递
* **活跃时间与地区**：最早活动可追溯至 2013 年，2014 年中及 2015 年相关政策颁布后样本量显著激增，2020 年 7 月 1 日由 Lookout Threat Intelligence 公开披露 · 覆盖中国境内及至少 14 个境外国家（涉及亚洲、中东及欧洲部分地区，其中 12 个位于公开报道所称“26 个敏感国家”名单，应用语言指向土耳其、科威特、叙利亚等地）
* **涉事软件与样本**：
  * **恶意家族工具链**：`SilkBean`、`DoubleAgent`、`CarbonSteal`、`GoldenEagle`（与同一 mAPT 团伙过往移动武器库 `HenBox`、`PluginPhantom`、`Spywaller`、`DarthPusher` 关联，并与桌面端 APT 组织 `GREF` / `APT15` / `Ke3chang` / `Mirage` / `Vixen Panda` / `Playful Dragon` 存在关联）
  * **重打包/仿冒应用名称**：维吾尔语音乐服务应用 `"Sarkuy"`、维吾尔语医药应用 `"TIBBIYJAWHAR"`、维吾尔语电商应用 `"Tawarim"`，以及面向境外目标的 `"Turkey Navigation"`（土耳其导航）、`"A2Z Kuwait FM Radio"`（科威特 FM 广播）、`"اخبار سوريا"`（叙利亚新闻）
  * **分发渠道**：定向钓鱼（Targeted Phishing）与仿冒第三方应用商店（从未上架 Google Play）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：面向特定人群与地区的定向钓鱼及仿冒商店引流

* **行为序列与强迫交互**：
  1. 攻击者围绕特定族裔群体及境外重点关注国家用户的日常文化与生活需求，在 Google Play 之外搭建仿冒第三方应用商店，并结合定向钓鱼分发渠道投放恶意 Android 安装包。
  2. 在国内针对性行动中，攻击者重点选用维吾尔语高频生活服务作为诱饵主题（包括音乐平台 `"Sarkuy"`、医药指南 `"TIBBIYJAWHAR"` 及电商平台 `"Tawarim"`）；在境外行动中，则按目标国家语种定制 `"Turkey Navigation"`、`"A2Z Kuwait FM Radio"` 与 `"اخبار سوريا"` 等本土化应用，波及至少 14 个国家。
* **真实诱骗原话 / 界面文案**：原文未披露钓鱼邮件或仿冒商店页面的具体宣传文案，仅记录所仿冒的本土化应用名称（`"Sarkuy"`、`"TIBBIYJAWHAR"`、`"Tawarim"`、`"Turkey Navigation"`、`"A2Z Kuwait FM Radio"`、`"اخبار سوريا"`）。

![阶段 1 实景（报告原图）：Lookout 披露受该系列 mAPT 监控行动波及的亚太、中东及欧洲至少 14 个国家地理分布图](../../../../assets/report_screenshots/p1_perm/www-lookout-com-13b0a61212_690c6030.png)

#### 阶段 2：全功能重打包应用安装与无感使用

* **行为序列与强迫交互**：
  1. 受害者通过钓鱼链接或仿冒第三方应用商店下载并侧载安装上述木马化 Android 应用。
  2. 与粗制滥造的空壳诱饵不同，该系列行动中的大量样本属于“功能完整保留”的重打包正版应用（Trojanized legitimate apps）：安装后应用自身原本提供的音乐播放、医药查询、电商购物、地图导航、广播收听或新闻浏览功能均可正常使用。
  3. 凭借完整的正常业务体验，应用消除了受害者的怀疑，促使其长期保留应用并将之纳入日常高频使用。
* **真实诱骗原话 / 界面文案**：原文未披露安装包内的具体弹窗诱导文字。

#### 阶段 3：借正常业务使用完成权限留存与后台驻留

* **行为序列与强迫交互**：
  1. 在正常安装与日常使用音乐、医药、电商及导航等生活类应用的过程中，受害者不会察觉底层被植入了隐蔽监控组件。
  2. `SilkBean`、`DoubleAgent`、`CarbonSteal` 与 `GoldenEagle` 四大监控工具作为隐藏模块驻留于重打包应用内部，各自采用独立的数据采集优先级与技术路径（公开摘要指出详细技术细节载于 Lookout 完整报告）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐蔽采集个人数据并回传 C2 服务器

* **行为序列与强迫交互**：
  1. 恶意模块在不破坏宿主应用前台正常功能的前提下，在后台持续收集设备上的个人用户数据。
  2. 采集到的个人数据被隐蔽外泄至由攻击者控制的命令与控制（C2）服务器，实现跨地域、长周期的持续监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **“全功能保留”重打包伪装策略**：Lookout 威胁情报指出，该行动大量样本直接在真实可用的商业或公共应用（如音乐、医药、电商、导航与新闻类 Android App）中植入恶意监控代码，在提供完整原始功能的同时运行隐藏间谍模块，显著降低了用户卸载率与异常感知。
* **多家族模块化演进与历史归因**：`SilkBean`、`DoubleAgent`、`CarbonSteal` 与 `GoldenEagle` 均服务于采集并向 C2 外传个人数据的核心目标，且各自拥有差异化的采集优先级与技术实现；同一 mAPT 行为体此前还曾使用 `HenBox`、`PluginPhantom`、`Spywaller` 与 `DarthPusher` 等 Android 工具，并在基础设施与历史活动上与桌面端 APT 团伙 `GREF`（`APT15` / `Ke3chang` / `Mirage` / `Vixen Panda` / `Playful Dragon`）存在关联。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Threat Intelligence: SilkBean, DoubleAgent, CarbonSteal & GoldenEagle Trojanized Apps](https://www.lookout.com/threat-intelligence/article/multiyear-surveillance-campaigns-discovered-targeting-uyghurs)
