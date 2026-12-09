# [APT] Ronin跨链桥6.25亿美元失窃案朝鲜Lazarus假LinkedIn招聘PDF社工渗透

* **攻击类型**：朝鲜国家级 APT 社交工程渗透 · 虚假招聘文档投毒窃取多签验证者密钥（Social Engineering Compromise of Validator Nodes）
* **活跃时间与地区**：2022 年 3 月 23 日发生资金盗窃，3 月 29 日因用户提现 5,000 ETH 失败而正式曝光披露，4 月 14 日美国财政部 OFAC 宣布制裁并归因朝鲜 Lazarus Group，洗钱追踪延续至 2022–2023 年 · 全球去中心化跨链桥 **Ronin Network**（开发主体 **Sky Mavis** 位于越南） · 被盗 `173,600 ETH` 与 `2,550 万 USDC`（案发时估值约 **5.4 亿美元**，为当时加密货币史上第二大盗窃案；至 3 月 29 日发现时估值升至 **6.15 亿–6.25 亿美元**）；至 2022 年 4 月 14 日已清洗 18%（约 1.07 亿美元等值 ETH，其中 1,670 万美元流经 3 家中心化交易所、8,030 万美元进入 Tornado Cash、970 万美元滞留中继钱包，4.33 亿美元留存攻击者原钱包）
* **涉事软件与样本**：受害基础设施为 **Ronin Network** 跨链桥（9 个验证者节点中需 5 个批准即可划转资金）；攻击归因主体为朝鲜国家支持的黑客组织 **Lazarus Group**（FBI 亦追踪为 **TraderTraitor** 关联行为体 / **APT38**）；社工渗透诱饵为 LinkedIn 虚假高薪招聘与含间谍软件的 PDF 录用函（原档案记载）；洗钱涉及去中心化交易所（DEX）、3 家中心化交易所及智能合约混币器 **Tornado Cash**；FBI 于 2023 年 8 月披露同一行为体（关联 Harmony Horizon、Ronin Bridge、Atomic Wallet 等系列劫案）在约 1,580 BTC（超 4,000 万美元）清洗中使用的 6 个比特币归集地址：`3LU8wRu4ZnXP4UM8Yo6kkTiGHM9BubgyiG`、`39idqitN9tYNmq3wYanwg3MitFB5TZCjWu`、`3AAUBbKJorvNhEUFhKnep9YTwmZECxE4Nk`、`3PjNaSeP8GzLjGeu51JR19Q2Lu8W2Te9oc`、`3NbdrezMzAVVfXv5MTQJn4hWqKhYCTCJoB`、`34VXKa5upLWVYMXmgid6bFM4BaQXHxSUoL`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用 LinkedIn 虚假高薪招聘建立多轮社工接触

* **行为序列与强迫交互**：
  1. 朝鲜国家级黑客组织 Lazarus Group（TraderTraitor / APT38）自 2021 年起将攻击重心从亚洲中心化交易所转向 DeFi 协议，并锁定位于越南的 Sky Mavis 团队及其负责运营的 Ronin Network 跨链桥。
  2. 攻击者并未寻找智能合约代码漏洞，而是展开长期的社交工程渗透（原档案记述其在 LinkedIn 平台冒充知名企业招聘官，主动联系 Ronin 核心工程师并精心安排多轮逼真面试以建立高度信任）。
  3. Ronin 事后复盘明确指出，全部证据均指向本次入侵源于社交工程攻击，而非技术缺陷。
* **真实诱骗原话 / 界面文案**：公开权威报告（Elliptic 与 FBI 公告）未披露攻击者在招聘对话中的逐字原话；据原事件档案记载，攻击者以 LinkedIn 知名企业高薪职位招聘为名推进多轮面试接触。

#### 阶段 2：投递含间谍软件的 PDF 录用函诱导公司电脑打开

* **行为序列与强迫交互**：
  1. 经过多轮面试铺垫后，攻击者向核心工程师发送伪装为高薪正式录用通知（Offer）的恶意 PDF 文档（原档案记述内含间谍软件载荷）。
  2. 受害工程师在日常办公/联网的公司电脑上打开该 PDF 诱饵文件，导致端侧恶意载荷被触发执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体文档标题或邮件正文原话（诱饵伪装为正式高薪录用通知 PDF）。

#### 阶段 3：入侵工程师终端并横向窃取 5/9 验证者节点私钥

* **行为序列与强迫交互**：
  1. 借助被控核心工程师的终端权限与内网访问环境，攻击者横向渗透至 Ronin 跨链桥验证者基础设施。
  2. Ronin 跨链桥采用 5/9 多签验证机制（9 个验证者节点中取得 5 个节点批准即可动用资金）；攻击者成功获取其中 5 个验证者节点所持有的加密私钥，直接突破跨链桥审批阈值。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：清空跨链桥逾 6 亿美元资产并多路径链上洗钱

* **行为序列与强迫交互**：
  1. 2022 年 3 月 23 日，攻击者使用窃取的 5 个验证者签名权限直接批准大额跨链提款，从 Ronin Bridge 一次性转走 `173,600 ETH` 与 `2,550 万 USDC`（窃取时价值 5.4 亿美元，6 天后一名用户尝试提取 5,000 ETH 失败方才暴露，彼时被盗资产估值已达 6.15 亿–6.25 亿美元）。
  2. 为防止稳定币发行方冻结 USDC 并绕过中心化交易所的 AML/KYC 审查，攻击者首先通过去中心化交易所（DEX）将全部被盗 USDC 兑换为 ETH。
  3. 随后，攻击者尝试通过 3 家中心化交易所清洗 1,670 万美元等值 ETH；当受影响交易所公开宣布配合执法部门追查身份后，攻击者迅速切换至以太坊混币器 **Tornado Cash**，截至 2022 年 4 月 14 日美国 OFAC 宣布制裁时，已累计向 Tornado Cash 转入 8,030 万美元 ETH（另在 2022–2023 年间配合 CISA AA22-108A 预警持续将跨案多币种资金归集清洗）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Elliptic 统计 Ronin Network 跨链桥案发时被盗 5.4 亿美元位列当时加密史上第二大盗窃案对比图](../assets/report_screenshots/p5_apt/www-elliptic-co-b1d2b202f0_62c28faa.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Elliptic: $540M–$625M Stolen from Ronin Bridge (Lazarus)](https://www.elliptic.co/insights/540-million-stolen-from-the-ronin-defi-bridge)
  * [FBI Press Release: DPRK Responsible for Ronin Bridge Theft](https://www.fbi.gov/news/press-releases/fbi-identifies-cryptocurrency-funds-stolen-by-dprk)
