# [事件] 智能电视YouTube与Prime_Video激活码搜索广告截流与无条件报错诈骗

* **攻击类型**：金融欺诈 · 搜索引擎仿冒广告（Imposter Ads）与高权重托管域名寄生钓鱼 + 虚假技术支持与礼品卡/不可逆转账勒索
* **活跃时间与地区**：2024–2026（含 2025年4月/10月 BBB 通报与 Case #1082298、2025年 Mashable 调查及 2026年9月/11月 FTC 仿冒广告警示） · 北美（美国路易斯安那州等）与全球智能电视及流媒体用户 · **定量指标**：单个典型案件损失达 `$100` 至数千美元（Mashable 核实有多名受害者损失数百乃至数千美元；Case #1082298 受害者被索要 `$119` 注册费并实际损失 `$100`；另有个案被诱骗购买 3 张 `$100` 面值 Xbox 礼品卡共 `$300`）；Google 搜索中同名高流量的闲置仿冒频道 `"youtube.com/activate"` 累计订阅高达 **399 万**（0 个视频上传、0 次播放，3 年间每月仍新增 1 万至 25 万订阅），印证海量用户将激活 URL 直接输入搜索引擎引发截流。
* **涉事软件与样本**：
  * **受仿冒平台与设备**：YouTube TV 应用、Roku、Amazon Fire TV、Vizio 智能电视（`VIZIOCastDisplay 7198` / 仿冒 `www.vizio.com` 技术支持 `Vizio Support Imposter`），以及 Netflix、Disney+、PBS Passport、Hulu 等流媒体服务。
  * **寄生钓鱼站点与仿冒频道**：托管于 Google 免费建站服务域名下的假激活门户 `https://sites.google.com/view/activateyou/`（页面标题伪装为 `"Youtube.com/Activate - Enter Youtube Activation Code."`）、其他形似域名（Typosquatting，仅差一两个字母）仿冒站，以及闲置高订阅频道 `"youtube.com/activate"`。
  * **涉案电话与支付通道**：涉诈客服热线 `1-747-212-9168`（BBB Case #1082298 关联号码 `(307) 226-8326`）；支付通道包括钓鱼支付链接、信用卡/借记卡扣款、**Zelle** 不可逆转账、**Uber 在线礼品卡商店（Uber's online gift card store）**及 **Xbox 礼品卡**（`$100 × 3`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：电视端激活引导与搜索引擎/寄生站点截流

* **行为序列与强迫交互**：
  1. 用户购入内置 Amazon Fire TV、Roku 或 Vizio 系统的智能电视（如 Case #1082298 中受害人新购一台 43 英寸智能电视），打开 YouTube 或其他流媒体应用时，电视大屏弹出激活码或二维码，提示用户在手机或电脑端访问 `youtube.com/activate` 完成账号与设备同步。
  2. **搜索截流机制**：大量非技术背景或年长用户习惯将电视屏幕上的网址直接键入 Google 搜索引擎而非浏览器地址栏。由于正版 `youtube.com/activate` 实际跳转至 Google 域名，搜索结果首页第一条仅显示为晦涩的 `"Connect a Device - Google"`；而诈骗团伙利用 Google 自家的免费建站域名 `sites.google.com/view/activateyou/` 搭建仿冒页，并将标题精准命名为 `"Youtube.com/Activate - Enter Youtube Activation Code."`，配合竞价仿冒广告（Imposter Ads）与 SEO 霸占搜索结果第二位乃至整页下方大多数位置，诱导用户点击进入。
  3. **相似变体（BBB 2025-04/2025 披露）**：部分受害人在搜索流媒体服务名（如 Netflix、Disney+、PBS Passport、Hulu）激活页时点入置顶广告或仿冒官网，被直接弹窗要求点击 `"Update"` 更新浏览器（实为捆绑恶意软件/木马下载），或在假登录页被窃取用户名与密码；另一变体则在用户打开智能电视应用无法登录时，直接在屏幕弹窗报错并附上客服电话或链接。
* **真实诱骗原话 / 界面文案**：

> **【搜索结果与寄生仿冒页标题文案】**
> * `"Youtube.com/Activate - Enter Youtube Activation Code."`（YouTube.com/Activate - 输入 YouTube 激活码。）
>
> **【仿冒激活页假浏览器更新按钮文案】**
> * `"Update"`（更新——点击即下载恶意软件）
>
> **【原文转述话术（电视弹窗变体）】**
> * BBB 报告指出，部分智能电视端假弹窗会在用户无法登录流媒体应用时直接弹出提示，谎称用户的设备或流媒体订阅出现问题，必须拨打屏幕上的电话号码或访问指定网站进行修复。

#### 阶段 2：无条件报错阻断并引导拨打海外虚假客服热线

* **行为序列与强迫交互**：
  1. **YouTube 假激活页无条件报错（Mashable 实测）**：受害人在 `sites.google.com/view/activateyou/` 页面中输入电视大屏上的真实激活码并提交后，**无论用户输入任何内容，页面都会无条件弹出错误提示**，强行将用户导向下一界面，声称激活发生错误，要求立即拨打页面显示的“YouTube 官方客服电话”解决。
  2. **Vizio 扫码致电案例（BBB Scam Tracker #1082298，2025 年 7 月起发生）**：路易斯安那州（邮编 70615）一名消费者购买 43 英寸智能电视（系统显示 `VIZIOCastDisplay 7198`）并扫描屏幕二维码后，电视屏幕出现激活码及一串提示拨打的电话号码 `1-747-212-9168`（关联号码 `(307) 226-8326`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Mashable 实测假激活页报错逻辑）】**
> * 无论用户输入何种激活码，仿冒站点均固定跳转到错误提示页，告知用户激活过程出现错误，必须拨打页面提供的电话号码联系 YouTube 客服支持。
>
> **【电视屏幕扫码致电提示（BBB Case #1082298 受害者自述）】**
> * `"Purchased a 43" smart tv. Upon scanning the QR code a code appeared on the tv screen i was told to call 1-747-212-9168."`（购买了一台 43 英寸智能电视。扫描二维码后电视屏幕出现一个代码，提示我拨打 `1-747-212-9168`。）

#### 阶段 3：话术围困、采集个人信息与虚构收费/礼品卡/远程控制

* **行为序列与强迫交互**：
  1. 受害人拨通号码后，电话被转接至看似位于海外的呼叫中心。诈骗分子冒充 YouTube、Roku 或 Vizio 官方技术支持人员，利用话术将受害人长时间困在通话中（有时持续数小时），并在通话期间顺手收集受害人姓名、联系方式等个人敏感信息，同时向受害者发送操作链接。
  2. **多层虚构收费话术**：
     * **可退还验证费话术（Mashable）**：谎称 YouTube 需要向受害人的信用卡或银行账户收取一笔类似 PayPal/Venmo 绑卡验证（约 1 美元或更低）的“可退还激活费”，并承诺电视激活成功后立即原路退回，诱导用户反复通过 **Zelle** 转账或在 **Uber 在线礼品卡商店**购买礼品卡支付。
     * **智能电视注册费话术（BBB Case #1082298）**：假客服声称注册该智能电视必须缴纳 `$119` 费用，随后向受害人手机发送支付链接。
     * **防黑客礼品卡话术（BBB Smart TV Alert）**：另一名消费者致电智能电视弹窗号码后，假客服要求其购买 3 张 `$100` 面值的 **Xbox 礼品卡**，谎称用于为其账户添加“防黑客保护（anti-hacking protection）”。
     * **远程控制变体**：部分假客服还会强迫用户授予智能电视或电脑的远程控制权限，或诱导点击恶意链接以便在设备上植入恶意软件窃密。
* **真实诱骗原话 / 界面文案**：

> **【虚构电视设备注册费原话（BBB Case #1082298）】**
> * `"Upon calling he gathered some personal information at the same time sending me information to click on to set up the tv. He said it was a $119 to register a smart tv this started July 2025. He send me a link to pay."`（拨通电话后，他收集了一些个人信息，同时发来设置电视的点击链接。他说注册一台智能电视需要 119 美元——此事始于 2025 年 7 月——并发来一个付款链接。）
>
> **【虚构“防黑客保护”礼品卡原话（BBB Smart TV Alert）】**
> * `"anti-hacking protection"`（防黑客保护——诈骗分子指示受害人购买三张 100 美元 Xbox 礼品卡，声称用于为其账号添加“防黑客保护”）
>
> **【原文转述话术（Mashable 假冒 YouTube 客服话术）】**
> * 诈骗分子自称 YouTube 官方代表，谎称 YouTube 需要向用户的信用卡或银行账户收取一笔激活费以完成服务激活，且该笔费用在电视激活完成后会全额退还（refundable fee），借此说服用户通过 Zelle 或 Uber 在线礼品卡商店连续转出多笔资金。

#### 阶段 4：不可逆资金收割与失联

* **行为序列与强迫交互**：
  1. 受害人一旦点击对方发送的支付链接、在仿冒网页填写银行卡信息或“免费试用/低价捆绑套餐”信用卡资料，或通过 Zelle、Xbox/Uber 礼品卡卡密完成资金交付，款项立即不可逆转地落入诈骗分子账户（如 Case #1082298 确认损失 `$100`，Mashable 确认多名受害者累计损失数百乃至数千美元）。
  2. 受害人在交付礼品卡卡密并再次回拨或等待退款时，才发现所谓激活费根本不存在（正版 YouTube、Roku 等流媒体电视激活全程完全免费），对方随即失联或拒绝退款。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BBB Scam Alert: Don't fall for fake streaming service TV activation prompts (2025-04)](https://www.bbb.org/article/scams/26274-bbb-scam-alert-dont-fall-for-fake-streaming-service-activation-prompts)
  * [BBB Scam Alert: Scammers may be targeting your smart TV via QR & activation codes (2025)](https://www.bbb.org/article/scams/28221-bbb-scam-alert-scammers-may-be-target-your-smart-tv)
  * [BBB Scam Tracker Case #1082298: $119 Smart TV QR Code Registration Scam (2025-10-16)](https://www.bbb.org/scamtracker/lookupscam/1082298)
  * [Mashable: YouTube Smart TV 'youtube.com/activate' Google Search Scam Investigation (2025)](https://mashable.com/article/youtube-com-activate-smart-tv-google-scam)
  * [FTC Consumer Alert: Imposter Ads & QR Code Phishing Warnings (2026-09 / 2026-11)](https://consumer.ftc.gov/consumer-alerts/2026/11/tell-ftc-about-imposter-ads-online)
