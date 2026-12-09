# [APT] 朝鲜远程IT员工笔记本农场冒用美国公民身份渗透三百余企业创收千七百万

* **攻击类型**：APT 身份盗用与远程用工渗透（冒用/伪造公民身份应聘远程 IT 岗位 → “笔记本农场”硬件 KVM 与远控代理接入企业内网 → 薪资洗钱与企业敏感数据窃取勒索）
* **活跃时间与地区**：2019 年至 2026 年 10 月（涵盖两起美国司法部重磅起诉与查处行动：2023 年 10 月搜查 Chapman 住所并由法院于 2025 年 7 月 24 日宣判；2019 年至 2025 年 7 月俄亥俄北区 Sun Sheng Ming 等人案；2026 年 9 月 21 日至 25 日在得克萨斯州实施“Operation Lonestar Roundup”并于 2026 年 10 月 13 日公告） · 美国（亚利桑那州 Litchfield Park、得克萨斯州、宾夕法尼亚州、俄亥俄州及另外 16 个州和哥伦比亚特区）、中国边境城市及跨国企业 · 全部定量指标：
  * **Christina Chapman 案（2025 年 7 月 24 日宣判）**：盗用 68 名美国公民身份，渗透 309 家美国企业（含《财富》500 强、五大电视网之一、硅谷科技公司、航空航天制造商、美国汽车制造商、奢侈品零售商及美国媒体与娱乐公司）及 2 家国际企业，并试图渗透 2 家美国政府机构（基本未遂）；为 Chapman 及朝鲜（DPRK）创收超 1,700 万美元。主谋 Christina Marie Chapman（50 岁）被判 102 个月监禁、3 年监督释放，没收 284,555.92 美元待付朝鲜资金并判缴 176,850 美元罚金；其家中扣押 90 余台企业配发笔记本电脑，另有 49 台笔记本及其他设备被寄往海外（含多次寄往中朝边境的中国城市）。
  * **Sun Sheng Ming 等人起诉案与“Operation Lonestar Roundup”（2026 年 10 月 13 日公告）**：波及超 70 家美国企业雇主（涉及医疗健康、通信、网络支持、零售及制造业，横跨俄亥俄州、另外 16 个州及哥伦比亚特区），创收约 300 万美元；共起诉 14 名被告（美籍人员 Michael James Bostelle 与 Juan Cecilio Pena Carrillo 被捕，中国境内人员 Sun Sheng Ming、Pei Li Guang、Weng Shou Cheng、Han Guo Bin、Wang Jian Jun、Sheng Zhang Kun、Zhang Wei Ping、Zhang Li Ping、Yu Yang、Jin Long 被控，另有 2 名被告身份封存）；行动在得克萨斯州 40 余处疑似或已知“笔记本农场”住宅查获约 187 台（导语亦作近 190 台）笔记本电脑与 KVM（键盘、视频、鼠标）切换设备。
  * **历史总体评估（引用 2022 年 5 月跨部门通报）**：单名朝鲜 IT 员工年收入最高可达 30 万美元，整体每年为朝鲜受制裁实体（如国防部及武器项目相关实体）创收数亿美元。
* **涉事软件与样本**：归因威胁集群为朝鲜远程 IT 员工网络（CrowdStrike 追踪为 **Famous Chollima**）；作案基础设施与物理/软件载体包括美国本土住宅“笔记本农场”（Laptop Farms）、硬件 KVM 设备（Keyboard, Video, Mouse devices）、远程访问软件（remote-access software）、VPN 与代理基础设施（proxy infrastructure / proxy computers）、虚假网站、在线求职平台账号、社交媒体与在线跨境支付平台；已披露 11 个涉案欺诈 Gmail 邮箱账号：`Bright.star.me208@gmail.com`、`Merrttank.bz@gmail.com`、`randyryang@gmail.com`、`michaelb860102@gmail.com`、`assassinki211@gmail.com`、`dev.jerryyang@gmail.com`、`denis.turgenev2021@gmail.com`、`yesiree.cano825@gmail.com`、`thomasdenzelbrown@gmail.com`、`anthonyortega4592@gmail.com`、`tyler.j.palmi38@gmail.com`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：身份盗用、伪造证件与本土协同招募

* **行为序列与强迫交互**：
  1. 朝鲜政权向全球派遣数千名受过专业训练的 IT 技术人员，利用被盗、借用或伪造的美国公民/居民身份信息及身份证件，搭配别名邮箱（如上述 11 个 Gmail 账号）、虚假网站与求职平台账号，批量投递目标企业远程 IT 岗位（包括专门整理并保存目标公司招聘帖的资料库）。
  2. 为绕过美国企业针对海外非法 IT 员工的风控核验，并应对私营部门检测升级与执法打击，朝鲜 IT 员工主动招募美国本土人员作为境内协助者（U.S.-based facilitators），如亚利桑那州居民 Christina Marie Chapman、宾夕法尼亚州居民 Michael James Bostelle 与得克萨斯州居民 Juan Cecilio Pena Carrillo；部分人员还雇佣协助者处理更多任务，甚至将整份工作转包给第三方外国公民。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 朝鲜远程 IT 员工向目标美国及跨国雇主持续冒充居住在美国境内的美国公民或合法居民，并在入职与报税环节向美国国税局（IRS）及社会保障署（SSA）以被盗美国公民名义虚假申报所得。

#### 阶段 2：入职获聘与诱骗企业寄送办公笔记本至“笔记本农场”

* **行为序列与强迫交互**：
  1. 朝鲜 IT 员工凭借伪造/冒用的美国公民身份及技术面试表现，成功在 309 家美国企业（Chapman 案）及超 70 家美国企业（俄亥俄北区案）获得远程信息技术岗位录用。
  2. 入职设备配发环节中，攻击者提供美国境内协助者的住宅地址作为收货地，欺骗企业 HR 与 IT 资产管理部门将公司配发的办公笔记本电脑邮寄至美国本土“笔记本农场”（laptop farms），制造“员工身处美国本土居家办公”的假象。
  3. **跨案例实体规模**：Christina Chapman 在亚利桑那州 Litchfield Park 家中集中接收、存放并管理了 90 余台（2023 年 10 月搜查时扣押）美国企业笔记本电脑，并在每台笔记本上附纸条标注对应的美国公司名称与被冒用身份信息；她还将另外 49 台企业笔记本及其他设备直接寄往海外（包括多次寄往位于中朝边境的中国城市）。在得克萨斯州“Operation Lonestar Roundup”中，FBI 于 2026 年 9 月 21 日至 25 日搜查了超过 40 处同类住宅。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：硬件 KVM 物理接管与远程软件代理登录企业内网

* **行为序列与强迫交互**：
  1. 境内协助者在“笔记本农场”住宅内对受害企业寄来的笔记本进行拆封、通电配置，接入美国本土住宅宽带网络，使其呈现合规的美国境内 IP 归属。
  2. 协助者在设备上安装远程访问软件（remote-access software）或连接硬件 **KVM**（键盘、视频、鼠标）切换设备，并配合 VPN 与代理基础设施（proxy infrastructure）。
  3. 位于境外的朝鲜 IT 员工通过上述代理通道远程操作美国本土实体笔记本，直接登录受害企业内网、代码库与业务系统开展日常远程工作，从而完全规避基于地理围栏与 IP 属地的入职后监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：薪资洗钱回流朝鲜与企业敏感数据窃取勒索

* **行为序列与强迫交互**：
  1. **薪酬截留与洗钱**：在 Chapman 案中，受害企业以被盗美国公民名义发放的工资支票由 Chapman 接收并伪造背书兑付，或直接通过直接存款（direct deposit）打入 Chapman 控制的美国金融账户，随后转移至海外相关人员账户，累计创收超 1,700 万美元；在俄亥俄北区起诉案中，协助者亦将约 300 万美元薪资收入转入朝鲜控制的受制裁实体账户，并假借真实美国受害者名义向 IRS 与 SSA 报税。
  2. **敏感数据窃取与勒索（2025 年 1 月 FBI 通报及 2026 年 10 月公告披露）**：除非法获取工资收入外，成功潜伏进企业网络的朝鲜远程 IT 员工还利用内网权限窃取受害企业的专有及敏感数据（proprietary and sensitive data），并向企业实施数据勒索（data extortion）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [U.S. DOJ: Arizona Woman Sentenced for $17M DPRK IT Worker Scheme](https://www.justice.gov/opa/pr/arizona-woman-sentenced-17m-information-technology-worker-fraud-scheme-generated-revenue)
  * [U.S. DOJ: Coordinated Actions Against DPRK Remote IT Workers](https://www.justice.gov/opa/pr/justice-department-announces-coordinated-actions-combat-north-korean-remote-it-worker)
