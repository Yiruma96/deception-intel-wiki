# [APT] 印度WazirX交易所二点三五亿美元多签界面差异诱导盲签失窃案

* **攻击类型**：APT 供应链与多签钱包基础设施攻击（托管前端显示差异诱导盲签与链上载荷替换）
* **活跃时间与地区**：2024 年 7 月 18 日（涉事多签钱包自 2023 年 2 月起启用 Liminal 托管基础设施） · 印度（WazirX 加密货币交易所） · 损失约 2.35 亿美元（WazirX 初步调查报告称超 2.3 亿美元），涵盖 200 余种加密资产（其中 Shiba Inu 约 9,670 万美元、Ether 约 5,260 万美元、Matic 约 1,100 万美元、Pepe 约 760 万美元）；案发当日交易所暂停印度卢比（INR）及加密货币提现。
* **涉事软件与样本**：归因威胁方为朝鲜关联黑客组织（North Korea-linked hackers）；受影响平台与托管基础设施包括 WazirX 多签钱包（基于 Gnosis Safe 智能合约平台，受影响钱包地址：`0x27fD43BABfbe83a81d14665b1a6fB8030A60C9b4`）、Liminal 数字资产托管与钱包基础设施（前端签名界面及目标地址白名单策略），以及 WazirX 签名人使用的 Ledger 硬件钱包（Ledger Hardware Wallets）；原文未披露独立恶意程序包名或文件哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多签治理基线与白名单交互环境建立

* **行为序列与强迫交互**：
  1. 自 2023 年 2 月起，印度加密货币交易所 WazirX 使用数字资产托管方 Liminal 提供的钱包基础设施运营其基于 Gnosis Safe 智能合约平台的多签钱包（地址 `0x27fD43BABfbe83a81d14665b1a6fB8030A60C9b4`）。
  2. 该多签钱包共配置 6 名签名人（six signatories）：5 名来自 WazirX 团队，1 名来自托管方 Liminal 负责交易核验；常规出金或资产调拨需由 3 名 WazirX 签名人先行批准（3 人均使用 Ledger 硬件钱包进行安全签名），随后由 Liminal 签名人完成最终批准。
  3. 为加强资金安全，钱包启用了目标地址白名单（whitelist destination addresses）策略，由 Liminal 在其前端界面标记并促成白名单地址管理，WazirX 团队仅能向界面预设的白名单地址发起交易。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：制造托管界面显示差异并诱导硬件钱包盲签

* **行为序列与强迫交互**：
  1. 2024 年 7 月 18 日交易发起期间，攻击者在 Liminal 前端界面展示的交易数据与链上实际待签交易内容之间制造了显示差异（discrepancy / mismatch）。
  2. WazirX 方面的 3 名签名人在 Liminal 界面中仅看到与既有白名单策略相符的常规界面展示信息，未能察觉底层交易载荷已被替换。
  3. 3 名 WazirX 签名人基于对前端界面的信任，依次使用各自的 Ledger 硬件钱包对实际已被篡改的恶意交易完成了盲签批准。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者通过 Liminal 前端界面向多签操作人呈现与链上实际待签内容不一致的交易信息，借看似符合白名单流程的界面展示诱导签名人对被替换载荷完成签名（WazirX 报告原文表述："The cyber attack stemmed from a discrepancy between the data displayed on Liminal’s interface and the transaction’s actual contents. During the cyber attack, there was a mismatch between the information displayed on Liminal’s interface and what was actually signed."）。

#### 阶段 3：恶意载荷上链执行与多签控制权接管

* **行为序列与强迫交互**：
  1. 在 3 名 WazirX 签名人完成签名后，Liminal 方的最终签名批准得以完成（或既有防护机制被突破），被替换后的恶意载荷在区块链上正式执行。
  2. WazirX 初步调查指出，该被替换载荷旨在将多签钱包控制权转移给攻击者（transfer wallet control to an attacker），导致 Gnosis Safe 多签机制与 Liminal 白名单策略失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：多币种资产转移与去中心化洗钱

* **行为序列与强迫交互**：
  1. 获取钱包控制权后，攻击者于 2024 年 7 月 18 日从受影响的 WazirX 多签钱包中转移走价值约 2.35 亿美元（WazirX 初步报告称超 2.3 亿美元）的加密资产，涉及超过 200 种代币，主要包括约 9,670 万美元 Shiba Inu、5,260 万美元 Ether、1,100 万美元 Matic 及 760 万美元 Pepe。
  2. 窃取完成后，攻击者迅速借助多个去中心化服务（decentralized services）将部分被盗代币兑换为以太坊（Ether），展开典型跨链/链上洗钱的初始转移阶段。
  3. WazirX 确认该单一多签钱包遭入侵后，暂停了印度卢比（INR）及加密货币提现，冻结了部分充币并联系相关接收钱包推进追讨。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Elliptic: $235M Lost by WazirX in North Korea-Linked Breach](https://www.elliptic.co/insights/235-million-lost-by-wazirx-in-north-korea-linked-breach)
  * [WazirX: Preliminary Report on Multisig Wallet Cyber Attack](https://wazirx.com/blog/preliminary-report-cyber-attack-on-wazirx-multisig-wallet)
