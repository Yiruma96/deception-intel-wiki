# [事件] 阿联酋网安机构与迪拜警方通报假冒交通罚单缴费页及滥用UAE PASS推送确认欺诈案

* **攻击类型**：假冒警务与危机管理机构电话语音钓鱼（Vishing）、短信/邮件钓鱼缴费（Smishing/Phishing）及国家数字身份 `UAE PASS` 凭据窃取（Credential Phishing / SIM Swap Fraud）
* **活跃时间与地区**：2021 年至 2026 年 3 月（UAEFIU 统计 2021–2023 年阿联酋欺诈总损失；Gulf News 于 2026 年 3 月 2 日报道迪拜警方最新预警） · 阿联酋（重点涉及迪拜及阿联酋居民） · 日均发送欺诈消息 50,000 至 100,000 条；Resecurity 识别逾 144 个关联钓鱼域名；2021–2023 年全国欺诈损失达 12 亿迪拉姆（3.26 亿美元）
* **涉事软件与样本**：仿冒机构与系统包括迪拜警方（Dubai Police）、虚构部门“迪拜危机管理部门（Dubai Crisis Management）”及阿联酋国家数字身份平台 `UAE PASS`；关联工具包为 Telegram 中文母语行为体提供的 `Smishing Triad`；涉诈基础设施包含逾 144 个廉价通用顶级域（gTLD）；侵害目标涵盖阿联酋身份证（Emirates ID）信息、`UAE PASS` 登录凭据、手机银行应用及电信 SIM 卡换卡权限；原文未披露具体域名清单或样本哈希，无本地归档样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒警局/危机管理部门来电与伪造交通罚单、UAE PASS 通知触达

* **行为序列与强迫交互**：
  1. **冒充“迪拜危机管理部门”电话诱骗（2026 年 3 月通报）**：诈骗分子冒充所谓“迪拜危机管理部门（Dubai Crisis Management）”工作人员并虚假声称隶属于迪拜警方（Dubai Police），借当前局势发展直接致电阿联酋居民。
  2. **仿冒警局罚单与 UAE PASS 通知群发（Smishing / Phishing）**：依托暗网泄露的手机号与个人数据，团伙利用 `Smishing Triad` 工具以日均 50,000–100,000 条的规模群发仿冒迪拜警方品牌的短信和邮件（伪造不存在的交通违章、停车罚款或驾照续期缴费请求），以及模仿 `UAE PASS` 等合法政务系统的虚假通知消息。
  3. **呼叫中心话术施压（Vishing）**：配合带有呼叫中心背景音的脚本来电，例如由自称“督察（inspector）”的诈骗分子以扣押车辆（vehicle seizure）和吊销驾照（license revocation）相威胁，制造紧迫恐慌。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 欺诈来电自称隶属与迪拜警方关联的“迪拜危机管理部门（Dubai Crisis Management）”，借当前事态联络居民并要求提供敏感个人信息；另一路冒充迪拜警方“督察”的语音来电则威胁受害者若不按要求付款或配合调查，将面临扣押车辆（vehicle seizure）与吊销驾照（license revocation）后果。
> * 配套短信、邮件与虚假通知则模仿迪拜警方与 `UAE PASS` 系统外观，要求核验或缴纳并不存在的交通违章、停车罚款与驾照续期费用。

#### 阶段 2：诱导跳转仿冒缴费门户或配合电话索取身份认证信息

* **行为序列与强迫交互**：
  1. 收到短信或邮件的受害者点击内嵌链接后，跳转至攻击者搭建在廉价 gTLD 上的逾 144 个仿冒迪拜警方支付页面或仿冒政务通知页面。
  2. 接到假冒“迪拜危机管理部门”或伪造警务调查电话的受害者，则在通话压力下被引导直接配合提供核心身份凭据，同时迪拜警方及阿联酋电信与数字政府监管局（TDRA）、内政部、网络安全委员会均针对此类冒充征集 `UAE PASS` 信息的欺诈行为密集发出警告。
* **真实诱骗原话 / 界面文案**：原文未披露假冒缴费网页或钓鱼弹窗的逐字界面文案。

#### 阶段 3：套取 UAE PASS 登录凭据、Emirates ID 与财务数据

* **行为序列与强迫交互**：
  1. 在假冒通话与仿冒页面交互中，诈骗分子明确向受害者索要 `UAE PASS` 登录详情（login details）、阿联酋身份证（Emirates ID）数据、密码、验证码以及银行支付信息。
  2. 受害者一旦在仿冒页输入或向来电者透露上述敏感信息，即丧失国家数字身份与通信身份的控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互原话。

#### 阶段 4：实施 SIM 卡劫持（SIM Swap）与手机银行账户非法接管

* **行为序列与强迫交互**：
  1. 迪拜警方指出，犯罪分子获取受害者的 `UAE PASS` 登录详情与阿联酋身份证（Emirates ID）数据后，可在受害者不知情的情况下实施 **SIM 卡交换欺诈（SIM swap fraud）**，劫持受害者手机号段与短信通道。
  2. 借助窃取的数字身份凭据与劫持后的手机通信能力，攻击者进一步突破身份核验，非法访问受害者的**手机银行应用程序（mobile banking applications）**并盗转银行账户资金，形成从政务/警务诱骗到电信与金融账户全面失陷的收割闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Gulf News: Dubai Police caution residents against fake calls seeking UAE Pass details](https://gulfnews.com/uae/crime/dubai-police-caution-residents-against-fake-calls-seeking-uae-pass-details-1.500460239)
  * [Infosecurity Magazine: Sophisticated Scam Targets UAE Residents with Fake Police Fines](https://www.infosecurity-magazine.com/news/scam-uae-residents-fake-police)
* [The UAE Times (citing Dubai Police): Fake 70% Traffic Fine Discount](https://theuaetimes.ae/uae-traffic-fine-discount)
