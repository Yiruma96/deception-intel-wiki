# [事件] Smishing Triad仿冒Apple iCloud移除设备页套取失窃手机Apple ID

* **攻击类型**：密码框诱导 / 规模化短信钓鱼（Smishing）与钓鱼即服务（PhaaS）生态下的品牌/消费电子登录页仿冒
* **活跃时间与地区**：2024 年 1 月起持续活跃至 2025 年 10 月（自 2024-04 起集中针对美国居民，并扩展至全球多个国家，Unit 42 于 2025-10-23 发布全景追踪报告） · 全球（覆盖美国、德国、英国、阿联酋、马来西亚、墨西哥、阿根廷、澳大利亚、加拿大、法国、爱尔兰、以色列、俄罗斯、波兰、立陶宛等） · 定量指标：共识别关联 `194,345` 个 FQDN（跨 `136,933` 个根域名，解析至约 `43,494` 个独立 IP）；其中仿冒消费电子企业登录与身份核验页面达 `5,078` 个 FQDN（含 `icloud.com-remove-device[.]top`），重要金融服务机构 `769` 个 FQDN，美国国税局（IRS）等政府机构 `128` 个 FQDN，美国邮政（USPS）为单一被仿冒最多服务（`28,045` 个 FQDN），道路收费类总计近 `90,000` 个 FQDN；域名注册集中在香港注册商 `Dominet (HK) Limited`（68.06%，`93,197` 个根域）、`Namesilo`（11.85%，`16,227` 个）与 `Gname`（7.94%，`10,873` 个），域名存活周期极短（29.19% 即 `39,964` 个 ≤ 2 天，71.3% < 1 周，82.6% ≤ 2 周，不足 6% 存活超过 3 个月）
* **涉事软件与样本**：威胁团伙 `Smishing Triad`（通过 Telegram 群组如 `【灯塔】老王源码交流群` 运作的 PhaaS 生态）；投递渠道涵盖 `email-to-SMS` 任意邮箱发往 `iMessage`、`+63`（菲律宾）及 `+1`（美国）手机号发送的 SMS/RCS/IM 短信；典型仿冒域名（含 `[string1]-[string2].[TLD]` 连字符前缀欺骗结构）包括消费电子/iCloud 仿冒域 `icloud.com-remove-device[.]top`，金融域 `flde-lity.com-lg[.]icu`、`flde-lity.com-jw[.]icu`，政府/税务域 `irs.gov-tax[.]cfd`、`irs.org.gov-tax[.]icu`、`irs.gov-addpayment[.]info`、`irs.gov-mo[.]net`、`michigan.gov-etczhh[.]cc`、`utah.gov-etcfr[.]win`，邮政与通行费域 `usps.com-posewxts[.]top`、`usps.com-isjjz[.]top`、`usps.com-hzasr[.]bid`、`dhl.de-yiore[.]store`、`anpost.com-pay[.]online`、`anpost.id-39732[.]info`、`canpost.id-89b98[.]com`、`israeipost.co-ykk[.]vip`、`e-zpass.com-etcha[.]win`、`e-zpass.com-tollbiler[.]icu`、`e-zpassny.com-pvbfd[.]win`、`sunpass.com-hbg[.]vip`、`pikepass.com-chargedae[.]world`、`kveesh6.il-363[.]com`；DNS 基础设施集中于 `AliDNS`（45.6%）与 `Cloudflare`（34.6%），托管 IP 集中在美区 `AS13335`（`104.21.0[.]0/16` 网段，美国 IP 占 DNS 查询量 58%，其次为中国与新加坡）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：PhaaS 地下生态协同备料与 SMS/RCS/iMessage 精准引流

* **行为序列与强迫交互**：
  1. **地下产业链分工备料**：在 Telegram 群组（如 `【灯塔】老王源码交流群`，成员 2,476 人）等地下市场内，数据中间商（Data Broker）出售目标手机号与电商/购物站数据，存活检测器（Liveness Scanner）筛查有效活跃号码；域名商与主机商批量注册短生命周期域名并部署于美区云节点，黑名单扫描器（Blocklist Scanner）持续监控封禁状态以触发资产轮换；钓鱼套件开发者（Phishing Kit Developer）则开发前端高仿模板及后台数据收割面板并作为 PhaaS 平台对外租赁。
  2. **多通道高紧迫感短信投递**：下游 SMS/RCS/IM 群发手早期利用 `email-to-SMS` 机制通过任意邮箱向 `iMessage` 投递钓鱼消息，随后演进为直接批量使用 `+63`（菲律宾）及越来越多的 `+1`（美国）手机号码发送定制化欺诈短信。
  3. **多行业紧迫事由诱导点击**：短信内容围绕账户/设备异常移除核验（如仿冒消费电子设备移除页 `icloud.com-remove-device[.]top`）、未缴高速公路通行费（如 E-ZPass/SunPass）、包裹投递失败/国际关税（如 USPS/DHL/An Post）、税务部门催缴（如 IRS）或银行账户验证，利用法律/技术术语与个人定制信息制造紧迫心理，迫使受害者立即点击短信内的钓鱼链接。
* **真实诱骗原话 / 界面文案**：

> **【Unit 42 报告图 1：Telegram 地下 PhaaS 生态群组交易原话（`【灯塔】老王源码交流群`）】**
> * 群置顶与频道标识：「【灯塔】老王源码交流群」「老王官方RCS」「包鱼给客户的建议到系统设置把这几个给关了…」
> * 虚拟卡商：「VCC虚拟卡VISA万事达官方直营卡台：代采、投流专用虚拟卡，费率低至1%起，欢迎咨询」
> * 数据中间商：「收US购物站数据。电商 劫持 电商都可以。」
> * 群主机器人欢迎词与交易提示：「群内禁广，禁止买卖授权码」「交易请警惕，谨防上当受骗」
>
> **【原文转述话术（Unit 42 报告正文）】**
> * 攻击者向目标发送高度定制的短信通知，声称存在未缴道路通行费、包裹投递失败或国际关税、税务核查及消费电子设备登录/身份验证需求，借紧急事态话术催促收件人立即点击所附链接核验。

![阶段 1 实景（报告原图）：Unit 42 捕获的 Smishing Triad Telegram 地下群组（【灯塔】老王源码交流群）内虚拟卡、RCS/IM 猫池代发、数据交易与域名服务器广告截图](../../assets/report_screenshots/p2_cred/unit42-paloaltonetworks--658697ffa1_17fe6a4d.png)

![阶段 1 实景（报告原图）：Unit 42 绘制的 Smishing Triad 钓鱼即服务（PhaaS）上下游协同与短信投递攻击架构图](../../assets/report_screenshots/p2_cred/unit42-paloaltonetworks--658697ffa1_953f1aea.png)

#### 阶段 2：连字符仿冒域名误导与欺骗性人机校验拦截

* **行为序列与强迫交互**：
  1. **连字符前缀域名视觉欺骗**：受害者点击短信中的 URL 后，浏览器打开采用 `[string1]-[string2].[TLD]` 结构的钓鱼域名（例如 `icloud.com-remove-device[.]top`、`irs.gov-addpayment[.]info`、`usps.com-posewxts[.]top`）。由于域名最左侧前缀直接嵌入了 `icloud.com-`、`irs.gov-` 或 `usps.com-`（136,933 个根域中 `.COM` 前缀占 80.0%、`.GOV` 占 8.7%、`.ORG` 占 5.9%、`.DE` 占 1.9%），移动端窄屏地址栏下的普通用户极易误将其当作官方网站。
  2. **恶意人机验证/二次分流（部分政务变体）**：在仿冒 IRS 等政府机构的落地页（128 个 FQDN）中，页面还嵌入了伪造的 `"Robot or human?"` CAPTCHA 提示框，诱骗受害者在设备上执行恶意脚本；在大部分消费电子、金融与物流主题站点中，则直接展示与对应品牌完全一致的视觉界面与官方徽标。
* **真实诱骗原话 / 界面文案**：

> **【Unit 42 报告图 10：仿冒政府机构落地页伪造人机验证文案】**
> * `"Robot or human?"`（“机器人还是人类？”）

![阶段 2 实景（报告原图）：Unit 42 统计的 Smishing Triad 136,933 个根域名中最常见的欺骗性域名缀词分布（COM 占 80.0%、GOV 占 8.7%、ORG 占 5.9%、DE 占 1.9%）](../../assets/report_screenshots/p2_cred/unit42-paloaltonetworks--658697ffa1_898f77ec.png)

#### 阶段 3：高仿消费电子/iCloud 登录核验页诱骗输入凭据与身份信息

* **行为序列与强迫交互**：
  1. **消费电子与 iCloud 移除设备登录界面诱骗**：在 `5,078` 个仿冒消费电子企业的域名（如 `icloud.com-remove-device[.]top`）上，落地页高度还原目标企业的登录与身份核验界面，诱导受害者在密码框内输入账号、密码及身份核验信息。
  2. **跨行业全要素凭据与 PII 采集**：在仿冒大型金融服务机构（769 个 FQDN）、各州电子收费站（近 90,000 个 FQDN，嵌入州政府徽章与高速实景图）及各国邮政关税页面上，引导表单依次要求受害者填写登录账密、社会安全号码（SSN）或其他国家身份证号、家庭住址、联系方式及银行卡支付信息。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Unit 42 报告正文）】**
> * 仿冒消费电子企业（5,078 个 FQDN，如 `icloud.com-remove-device[.]top`）与金融服务机构的落地页模拟官方登录与身份验证流程，提示用户输入账号登录凭据以及社会安全号码（SSN）等敏感信息；仿冒电子收费站与邮政关税页面则以“未缴通行费/投递失败/国际关税收费”名义要求填写家庭住址、联系方式与支付详情。

#### 阶段 4：凭据归集入库、资产变现与短周期域名高频轮换

* **行为序列与强迫交互**：
  1. **PhaaS 控制面板实时收割**：受害者在钓鱼网页提交的登录凭据、国家身份证号（SSN）、家庭住址及银行卡支付详情，由钓鱼套件后端即时汇总至 PhaaS 管理仪表盘供购买者提取使用，实现账号接管、金融盗刷或消费电子设备解锁/信息变现。
  2. **高频域名轮换对抗封禁**：依托 `Blocklist Scanner` 对安全厂商黑名单的持续监测，团伙在域名失效后立即弃用并启用新一批预注册域名（71.3% 域名活跃时间不足一周），维持大规模全球诈骗基础设施的持续运转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: The Smishing Deluge Global Campaign (iCloud)](https://unit42.paloaltonetworks.com/global-smishing-campaign)
