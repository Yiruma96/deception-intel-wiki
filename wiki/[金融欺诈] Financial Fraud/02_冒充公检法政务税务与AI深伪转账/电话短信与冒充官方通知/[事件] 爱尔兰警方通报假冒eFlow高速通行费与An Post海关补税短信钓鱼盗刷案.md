# [事件] 爱尔兰警方通报假冒eFlow高速通行费与An Post海关补税短信钓鱼盗刷案

* **攻击类型**：交通高速欠费恐吓与邮政包裹清关补税主题短信钓鱼（Smishing + 高仿官方缴费门户套取银行卡及网银凭证盗刷）
* **活跃时间与地区**：2025 年 7 月（叠加全爱尔兰板棍球决赛期间大量 Cork 与 Tipperary 球迷经高速通行窗口期）至 2026 年 6 月、11 月持续活跃 · 爱尔兰（全国范围，重点波及都柏林 M50 环城高速通勤及过路驾驶人、跨境网购收件人群）· 爱尔兰交通基础设施局（Transport Infrastructure Ireland）记录显示 **单年度内已摧毁/关停超过 70 个** 假冒 eFlow 缴费钓鱼网页；2026 年 11 月变体样本索要金额为 **7.80 欧元（€7.80）**
* **涉事软件与样本**：
  * **被冒充平台与主题**：爱尔兰高速收费运营商 `eFlow`（含冒充 `"eFlow driving"` 雷达罚单及伪装 `eFlow` 合作律师事务所 `"solicitors"` 催缴变体）、欧盟新包裹关税政策生效背景下的包裹海关补税主题（`The Journal` 2026 年 6 月报道提及随欧盟新包裹收费政策落地引发诈骗激增，注：本地归档网页仅存标题未完整抓取正文）
  * **发送号码与仿冒域名**：
    * 2025 年 7 月波次：使用境外号码（实拍截图发件号为菲律宾区号 `+63 938 298 5431`），短信内嵌 `.icu` 顶级域名钓鱼链接（ScamWatch 典型示意样式为 `https://eflow-tollpay.icu/settle`）
    * 2026 年 11 月波次：改用 `083` 开头的爱尔兰本地普通手机号段群发（举报真实发件号码 `083 186 2216` / `+353 83 186 2216`），使用域名 `antoll-notice.help`（于 2026 年 11 月 12 日注册，5 天后即用于 11 月 17 日短信投递）
  * **钓鱼页面与盗窃目标**：高仿 `eFlow` 官方网站缴费界面，要求录入银行卡支付信息及网银登录凭据

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准卡点人群出行或政策窗口投递欠费恐吓短信

* **行为序列与强迫交互**：
  1. 攻击者利用 M50 收费高速通行后补缴机制的时间差与驾驶人缺乏即时票据的盲区，或借助大型赛事（如 2025 年 7 月 Cork 与 Tipperary 两郡大量球迷驱车通行高速前往全爱尔兰决赛）及欧盟包裹新规节点（2026 年 6 月），大规模群发短信钓鱼（Smishing）消息。
  2. 短信发件方不断演化以绕过常规识别：2025 年 7 月波次采用爱尔兰境外号码（如实拍截图中的 `+63 938 298 5431`），以 `"EFLOW DRIVING"` 名义发送长篇幅催缴短信；2026 年 11 月波次则改用看似本地的 `083` 开头爱尔兰手机号（如 11 月 17 日读者举报的 `083 186 2216` 及 11 月 12 日另一举报样本），并衍生出冒充 eFlow 律师事务所（solicitors）催收的新版本。
  3. 短信内容一方面故意将单次欠费金额压低（如 2026 年 11 月样本仅索要 `€7.80`），诱导受害者觉得“金额不大不如直接付掉”；另一方面在 2025 年 7 月波次中叠加严重法律与征信恐吓（声称未缴“雷达罚单”，逾期将被吊销车辆登记、吊销驾驶证、扣罚驾照分数、加收额外费用、面临起诉并影响信用评分），迫使在手机端匆忙查看短信的驾驶人在一分钟内直接点击附带链接。
* **真实诱骗原话 / 界面文案**：

> **【2025 年 7 月波次真实短信截图原文（来源：Irish Examiner 实拍图）】**
> * `"EFLOW DRIVING: Our system speed camera shows that your radar ticket is still unpaid. To avoid penalty points, please pay it before..."`（“EFLOW DRIVING：我方系统测速摄像头显示您的雷达罚单仍未缴纳。为避免扣分，请在……前完成支付。”）
>
> **【2026 年 11 月举报案件及典型模版话术（来源：ScamWatch Ireland）】**
> * 2026 年 11 月 17 日真实举报摘要词：`"Unpaid toll notice"`（“未缴通行费通知”），催促收件人立即支付以避免罚款，并附带 `antoll-notice.help` 链接。
> * ScamWatch 典型示意样本文本（Illustrative example）：`"eFlow: Our records show an unpaid M50 toll on your vehicle. Settle today to avoid a late payment penalty and suspension of your vehicle registration"`（“eFlow：我们的记录显示您的车辆存在未缴纳的 M50 高速通行费。请于今日结清以避免滞纳金及车辆登记被吊销。”）
>
> **【原文转述话术（2025 年 7 月波次威胁内容与律师函变体）】**
> * 要求目标在指定截止日期前缴清所谓“雷达罚单”，否则将面临车辆登记被吊销（having their vehicle registrations suspended）、驾驶证被吊销（driving licence suspended）、加收额外费用（further charges levied）、遭起诉（prosecution）及影响个人信用评分（affect their credit score）。
> * 冒充 eFlow 聘请的律师事务所名义发送催缴短信（"scam texts claiming to be from our solicitors"）。

![阶段 1 实景（报告原图）：境外号码 +63 938 298 5431 发送的冒充 EFLOW DRIVING 未缴雷达罚单钓鱼短信截图](../../../assets/report_screenshots/p3_ff/www-irishexaminer-com-39feb1d50f_2d81dacf.png)

#### 阶段 2：短链跳转一次性高仿官方收费页面

* **行为序列与强迫交互**：
  1. 受害者因不确定自己或刚买卖/过户的车辆是否真的存在 M50 欠费，在手机键盘与浏览器直接呼出的状态下点击短信内的恶意超链接。
  2. 链接使用新近注册且外观具有迷惑性的域名（如 2025 年 7 月波次大量使用 `.icu` 后缀域名；2026 年 11 月波次使用包含 `toll` 与 `notice` 字样但与官网 `eflow.ie` 无关的 `antoll-notice.help`），跳转至外观高度仿冒 `eFlow` 官网界面的虚假网站。
  3. 攻击者采用高频率、一次性基础设施对抗封堵，仅 Transport Infrastructure Ireland 在单年度内就记录并关停了超过 70 个此类虚假缴费站点。
* **真实诱骗原话 / 界面文案**：原文未披露高仿网页内部除缴费表单外的其他逐字文案。

#### 阶段 3：以小额补缴为由采集银行卡及网银凭据

* **行为序列与强迫交互**：
  1. 受害者进入假冒 `eFlow` 网站后，页面展示专门的输入字段（field），指示受害者填写个人资料、银行卡支付详情乃至网银登录凭据以完成小额通行费或“罚单”结算（如 `€7.80`）。
  2. 受害者提交敏感支付或网银数据后，这些凭据被后台直接截获，用于提取受害者个人财务信息。
* **真实诱骗原话 / 界面文案**：原文未披露网页表单输入框具体提示词，仅确认页面提示受害者填写银行卡支付详情。

#### 阶段 4：延后或即时盗刷及跨平台复用撞库风险

* **行为序列与强迫交互**：
  1. ScamWatch 警示指出，攻击者当天窃取的银行卡详情未必在当天立即消费（`"Card details taken today are not always used today"`），而是可能在随后数周内被实施未授权盗刷或资金盗窃。
  2. 对于在虚假页面中输入了网银登录详情且多处复用同一密码的受害者，其网银账户及关联账户均面临被持续登录盗用的风险（爱尔兰银行 Bank of Ireland 对此专门提示已泄密客户立即致电挂失并修改网银密码）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方进一步交互话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Irish Examiner: Gardaí urge public to be vigilant over latest eFlow scam texts](https://www.irishexaminer.com/news/arid-41674754.html)
  * [The Journal: Experts warn of surge in scams as new EU charges on parcels kick in](https://www.thejournal.ie/scam-warnings-new-customs-charges-7084664-Jun2026)
  * [ScamWatch Ireland: eFlow Scam Text Fake Unpaid M50 Toll Demands](https://safeandsecure.ie/scamwatch/scam/eflow-toll-text-scam)
