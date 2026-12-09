# [事件] 芬兰网安中心通报搜索广告投毒高仿OmaVero税务网银登录页窃密案

* **攻击类型**：凭据钓鱼与品牌仿冒（Credential Phishing）——搜索引擎付费广告投毒（Search Engine Sponsored Ad Poisoning）、多后缀微调域名仿冒及冒充税务局电子邮件诱导进入网银凭据钓鱼页
* **活跃时间与地区**：2023 年 3 月（NCSC-FI 第 10/2023 期周报，统计周期 2023 年 3 月 3 日 – 9 日，发布于 2023 年 3 月 14 日）及 2026 年 6 月（NCSC-FI 第 24/2026 期周报，发布于 2026 年 6 月 12 日） · 芬兰 · 定量指标：NCSC-FI 表示每周均需针对此类钓鱼网站提交大量下线请求（takedown requests），具体受骗人数与涉案金额未在两期周报中披露
* **涉事软件与样本**：伪装平台为芬兰税务局（Finnish Tax Authority / Vero）及其线上税务门户 `OmaVero`；钓鱼域名构造特征为在合法名称后附加混淆后缀（例如额外添加 `'-fi.org'`）；窃密目标为芬兰本地网上银行登录凭据（pankkitunnukset）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索引擎付费广告置顶投毒与税务主题钓鱼投递

* **行为序列与强迫交互**：
  1. **搜索引擎广告投毒路径（2023 年 3 月披露）**：攻击者在多个主流搜索引擎购买关键词 `"OmaVero"` 的付费赞助广告位。尽管搜索服务商尝试过滤恶意页面，攻击者投放的付费广告仍多次出现在搜索结果最顶端的赞助位（sponsored top search result）。
  2. **短信与电子邮件导流路径（2023 年 3 月 & 2026 年 6 月披露）**：除搜索广告外，攻击者同步群发冒充芬兰税务局（Vero）的诈骗消息与钓鱼电子邮件，在正文中嵌入伪造的 `"Avaa OmaVero"`（打开 OmaVero）操作按钮或链接。
  3. 诈骗消息与邮件分别利用“您可获得退税（entitled to tax returns）”或“您必须向芬兰税务局补缴特定金额（required to pay a specific sum back）”等与报税季强相关的说辞制造关切与紧迫感，诱使受害者点击按钮或搜索置顶广告。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件按钮原文（NCSC-FI 第 24/2026 期周报）】**
> * `"Avaa OmaVero"`（中文直译：打开 OmaVero）
>
> **【原文转述话术（NCSC-FI 第 10/2023 期周报）】**
> * 诈骗消息话术：声称收件人有权领取退税（claimed that the user is entitled to tax returns），或声称收件人必须向芬兰税务局补缴一笔特定款项（required to pay a specific sum back to the Finnish Tax Authority）。

#### 阶段 2：细微域名前后缀伪装与移动端地址栏视觉遮蔽

* **行为序列与强迫交互**：
  1. 受害者通过移动端或桌面端点击搜索置顶赞助广告链接或钓鱼邮件/短信中的按钮后，被跳转至高仿芬兰税务局 `OmaVero` 的钓鱼网站。
  2. 攻击者在钓鱼域名上采用极细微的差异化构造，例如在真实品牌标识后附加 `'-fi.org'` 等额外域名字段（additional domain name `'-fi.org'`）。
  3. 当受害者在手机等移动设备上打开恶意链接时，由于完整 URL 长度较长且移动端浏览器地址栏宽度受限，真实注册域名部分（如末尾的 `'-fi.org'`）往往无法在地址栏中正常可见，导致受害者难以从 URL 上直观识破伪装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段页面跳转中间文案；该高仿页面外观在视觉布局上与官方认证页面高度相似，NCSC-FI 对比图说明指出仅凭浏览器地址栏差异即可分辨真伪。

#### 阶段 3：高仿认证页与网银凭据钓鱼界面诱导输入

* **行为序列与强迫交互**：
  1. 进入高仿 `OmaVero` 认证页面（2023 年 3 月通报）或由冒充 `Vero` 邮件按钮跳转的网银凭据钓鱼页面（2026 年 6 月通报：`pankkitunnusten kalastelusivusto`）后，界面模拟芬兰政务强认证与网银登录流程。
  2. 受害者在误以为自己正在登录 `OmaVero` 查询退税或办理补税的认知惯性下，在仿冒表单中主动填入个人网上银行登录凭据（pankkitunnukset）及其他敏感认证信息。
* **真实诱骗原话 / 界面文案**：原文未披露钓鱼表单页内具体逐字提示文案。

#### 阶段 4：网银凭据窃取与账户资金盗转风险

* **行为序列与强迫交互**：
  1. 攻击者实时回收受害者在钓鱼页面输入的银行登录凭据与认证信息。
  2. 若受害者未在第一时间联系银行冻结并向警方报案，犯罪分子即可利用窃取的网银凭据接管其银行账户并转移资金（get their hands on the victim's account and money）。
  3. NCSC-FI 在第 24/2026 期周报中同时警示，同期芬兰境内还并发了冒充电子健康门户 `OmaKanta` 的银行凭据钓鱼邮件、冒充银行 `Aktia` 声称“设备已关联 `Aktia ID` 应用 / 账户发生变更”并诱导回拨诈骗电话的语音钓鱼，以及冒充 `Klarna` 催缴 `299 €` 账单并诱导安装伪装为 `"KlarnaViewer"` 的远控软件 `UltraViewer` 等多线社会工程攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体后续诈骗话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The National Cyber Security Centre Finland's weekly review – 10/2023 - Traficom](https://kyberturvallisuuskeskus.fi/en/news/national-cyber-security-centre-finlands-weekly-review-102023)
  * [Kyberturvallisuuskeskuksen viikkokatsaus - 24/2026 - Traficomin Kyberturvallisuuskeskus](https://www.kyberturvallisuuskeskus.fi/fi/uutiset/kyberturvallisuuskeskuksen-viikkokatsaus-242026)
