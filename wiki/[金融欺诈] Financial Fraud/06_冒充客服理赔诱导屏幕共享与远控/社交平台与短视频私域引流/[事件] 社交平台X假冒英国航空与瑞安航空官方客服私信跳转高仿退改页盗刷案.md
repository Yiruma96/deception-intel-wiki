# [事件] 社交平台X假冒英国航空与瑞安航空官方客服私信跳转高仿退改页盗刷案

* **攻击类型**：社交媒体官方客服仿冒（Social Media Impersonation） / 自动化爬虫劫持客诉与钓鱼盗刷（Phishing & Identity Fraud）
* **活跃时间与地区**：2023 年 7 月首次被曝出仿冒 easyJet 客服，2024 年 5 月—6 月大规模卷土重来（Which? 与 ITV News 于 2024 年 6 月 10 日同步曝光，报告内实测仿冒推文截图时间为 2024 年 5 月 22 日） · 英国及欧洲航线 · 英国消费者权益组织 Which? 实测发现，覆盖英国全部 7 家主要航空公司（British Airways、easyJet、Jet2、Ryanair、Tui、Virgin Atlantic、Wizz Air）均存在高仿 X 客服账号，相关仿冒账号长期存活，直至 Which? 向 X 新闻办通报后方被批量封禁
* **涉事软件与样本**：社交平台 X（原 Twitter）、即时通讯软件 WhatsApp；被仿冒的 7 家英国主要航司官方账号及报告披露的对应仿冒账号样本：
  * 英国航空 British Airways（官方 `@British_Airways`，金色认证；报告截图曝光的仿冒账号 `@BritishAir_Btsh`，显示名 `British Airways`，落款 `- Grande`）
  * 威兹航空 Wizz Air（官方 `@wizzair`，蓝色认证，2012 年 7 月注册，粉丝超 80,000；报告曝光的仿冒账号 `@AskAirWizz`，2024 年 2 月注册，仅 217 名粉丝）
  * 易捷航空 easyJet（官方 `@easyJet`，金色认证）、捷特二航空 Jet2（官方 `@jet2tweets`，金色认证）、瑞安航空 Ryanair（官方 `@askryanair`）、途易航空 Tui（官方 `@tuiuk`，蓝色认证）、维珍航空 Virgin Atlantic（官方 `@VirginAtlantic`，金色认证）
  * 涉案引导下载支付应用：`Remitly`、`Skrill`、`WorldRemit`（以及第三方航司钓鱼网站）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：自动化爬虫实时盯梢社交平台客诉帖

* **行为序列与强迫交互**：
  1. 欺诈团伙在 X（原 Twitter）平台批量注册高仿航空公司客服账号，使用与官方品牌一致的头像和显示名称（如截图中的 `British Airways` / `@BritishAir_Btsh`），甚至付费购买 X 平台蓝色认证标识（blue tick verification）以制造官方权威假象。
  2. 团伙部署自动化爬虫软件（bots）实时抓取 X 平台上公开 `@` 航空公司官方账号询问航班延误、退改签或投诉求助的焦虑旅客帖子。
  3. Which? 研究人员亲测向真正的 Wizz Air 官方账号 `@wizzair` 发帖询问航班是否延误，结果几乎在瞬间就收到了两个高仿假账号的自动抢答回复。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：抢先秒回或插队劫持对话，诱导互关与转入私信/WhatsApp

* **行为序列与强迫交互**：
  1. 假客服账号往往比真实航空公司客服更快作出响应，甚至直接插入旅客与真实航司已建立的公开回复对话流中，使焦急等待航班动态的旅客极难察觉账号切换。
  2. 假账号采用高度一致的模板化客服致歉话术，谎称“已将此事升级至相关部门处理”，要求旅客回关（follow back）并通过 X 私信（DM）或点击贴文下方的私信按钮（`Send us a private message`），发送其可联系的电话号码或 WhatsApp 号码以获取“快速协助”。
  3. 为进一步伪装正规客服身份，假账号往往在第一步先索要旅客的预订参考号（booking reference）或航班号（flight number），随后逐步索取更多个人身份资料。
* **真实诱骗原话 / 界面文案**：

> **【报告截图实录：高仿英国航空 X 账号 `@BritishAir_Btsh` 回复推文（2024-05-22）】**
> * `"Hi, we apologize for the inconvenience. Please note that we have already escalated this matter to the relevant department, kindly follow back and DM your number for quick assistance.Thank you. - Grande"`（“您好，对于给您带来的不便我们深表歉意。请注意，我们已将此事升级至相关部门处理，请回关并私信您的电话号码以获取快速协助。谢谢。- Grande”）
> * 推文下方内嵌交互按钮：`"Send us a private message"`（“向我们发送私信”）
>
> **【Which? 实测高仿 Wizz Air 账号秒回原话片段】**
> * `'already escalated this matter to the relevant department'`（“已将此事升级至相关部门处理”）
> * `'reachable WhatsApp number for assistance'`（通过私信提供“可联系的 WhatsApp 号码以便协助”）

![阶段 2 实景（报告原图）：假冒英国航空官方客服的 X 账号 @BritishAir_Btsh（显示名 British Airways）发布模板化致歉抢答推文，诱导旅客回关并点击“Send us a private message”发送电话号码](../../../assets/report_screenshots/p3_ff/www-which-co-uk-e9aefeb2a5_b2cfd69b.png)

#### 阶段 3：私信或 WhatsApp 内引流至钓鱼网页或诱骗下载第三方汇款 App

* **行为序列与强迫交互**：
  1. 一旦旅客按要求回关并转入 X 私信（DM）或 WhatsApp 等私密信道，脱离平台公开视野后，施害方即发送指向高仿航司理赔/退改签钓鱼网站的外链。
  2. 另一种变体中，假客服向旅客谎称其符合航班延误/取消的“赔偿”（`'compensation'`）条件，或者声称需先支付一笔“小额手续费”才能解锁处理流程，进而诱骗旅客下载并安装外部支付转账应用（Which? 接到受害者上报的涉事应用包括 `Remitly`、`Skrill` 和 `WorldRemit`）。
* **真实诱骗原话 / 界面文案**：

> **【高仿客服私信诱骗原词】**
> * `'compensation'`（宣称旅客有权获得的“赔偿”）
>
> **【原文转述话术】**
> * 假账号在私信中首先索要预订参考号、航班号、电话号码等资料以显得正规，随后要求旅客发送敏感个人数据，或指引旅客点击旨在窃取银行卡信息的钓鱼网站链接；或谎称旅客有权领取 `'compensation'`（赔偿）或需补缴小额费用以解决当前问题，从而诱骗其下载 `Remitly`、`Skrill`、`WorldRemit` 等支付应用。

#### 阶段 4：套取银行卡详情、个人身份信息及资金盗刷

* **行为序列与强迫交互**：
  1. 急于改签或领取赔偿的旅客在高仿钓鱼网页提交银行卡号、有效期、CVV 等卡片详情与敏感个人资料，或通过第三方支付应用按指示完成小额费用/验证款汇出。
  2. 欺诈团伙直接窃取银行卡信息实施盗刷，并利用收集到的姓名、预订号、联系方式、护照/身份资料等实施身份欺诈（identity fraud），或将其打包转卖给其他犯罪团伙实施二次精准诈骗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Travel scams: airline customers targeted by fake accounts on X - Which?](https://www.which.co.uk/news/article/travel-scams-airline-customers-targeted-by-fake-accounts-on-x-aZ06a7s683Xj)
  * [Warning as social media scammers impersonate major UK airlines | ITV News](https://www.itv.com/news/2024-06-10/warning-as-social-media-scammers-impersonate-major-uk-airlines)
