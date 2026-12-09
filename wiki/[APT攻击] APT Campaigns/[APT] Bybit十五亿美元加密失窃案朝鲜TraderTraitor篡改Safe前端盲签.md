# [APT] Bybit十五亿美元加密失窃案朝鲜TraderTraitor篡改Safe前端盲签

* **攻击类型**：APT 供应链入侵与前端界面欺骗（开发工作站社工窃取 AWS 会话令牌 + 篡改第三方多签钱包 Safe{Wallet} Web 前端 JS 诱导高管硬件盲签）
* **活跃时间与地区**：2025 年 2 月初（Safe{Wallet} 开发者遭遇社会工程攻击失陷）至 2025 年 2 月 21 日（Bybit 冷钱包调拨交易遭劫持），FBI 于 2025 年 2 月 26 日发布警报 `I-022625-PSA`；截至 2025 年 3 月 20 日 Bybit 披露清洗追踪进展 · 全球 / 加密货币交易所 Bybit · 单笔盗窃约 **15 亿美元**以太坊（ETH），创下加密货币史上最大单笔失窃纪录（超过朝鲜黑客 2023 年全年 20 起案件合计窃取的 6.605 亿美元，并与 2024 年 47 起案件合计 13.4 亿美元相当）；截至 2025 年 3 月 20 日，攻击者已将 **86.29%** 被盗 ETH 兑换为比特币（BTC）并通过跨链桥与混币器分散至数千个多链地址
* **涉事软件与样本**：
  * **威胁组织**：`TraderTraitor`（朝鲜侦察总局 RGB 第 3 局下属行动单元，属于 Lazarus Group 伞状归因体系）
  * **受侵平台与目标流程**：第三方多签托管服务 `Safe{Wallet}`（开发者工作站、AWS 账户及 Web 前端 JavaScript 代码）、加密货币交易所 `Bybit`（冷钱包至温钱包常规多签调拨流程）
  * **涉案收款与洗钱以太坊地址（FBI `I-022625-PSA` 公布 51 个地址）**：
    * `0x51E9d833Ecae4E8D9D8Be17300AEE6D3398C135D`、`0x96244D83DC15d36847C35209bBDc5bdDE9bEc3D8`、`0x83c7678492D623fb98834F0fbcb2E7b7f5Af8950`、`0x83Ef5E80faD88288F770152875Ab0bb16641a09E`、`0xAF620E6d32B1c67f3396EF5d2F7d7642Dc2e6CE9`、`0x3A21F4E6Bbe527D347ca7c157F4233c935779847`、`0xfa3FcCCB897079fD83bfBA690E7D47Eb402d6c49`、`0xFc926659Dd8808f6e3e0a8d61B20B871F3Fa6465`、`0xb172F7e99452446f18FF49A71bfEeCf0873003b4`、`0x6d46bd3AfF100f23C194e5312f93507978a6DC91`、`0xf0a16603289eAF35F64077Ba3681af41194a1c09`、`0x23Db729908137cb60852f2936D2b5c6De0e1c887`、`0x40e98FeEEbaD7Ddb0F0534Ccaa617427eA10187e`、`0x140c9Ab92347734641b1A7c124ffDeE58c20C3E3`、`0x684d4b58Dc32af786BF6D572A792fF7A883428B9`、`0xBC3e5e8C10897a81b63933348f53f2e052F89a7E`、`0x5Af75eAB6BEC227657fA3E749a8BFd55f02e4b1D`、`0xBCA02B395747D62626a65016F2e64A20bd254A39`、`0x4C198B3B5F3a4b1Aa706daC73D826c2B795ccd67`、`0xCd7eC020121Ead6f99855cbB972dF502dB5bC63a`、`0xbdE2Cc5375fa9E0383309A2cA31213f2D6cabcbd`、`0xD3C611AeD139107DEC2294032da3913BC26507fb`、`0xB72334cB9D0b614D30C4c60e2bd12fF5Ed03c305`、`0x8c7235e1A6EeF91b980D0FcA083347FBb7EE1806`、`0x1bb0970508316DC735329752a4581E0a4bAbc6B4`、`0x1eB27f136BFe7947f80d6ceE3Cf0bfDf92b45e57`、`0xCd1a4A457cA8b0931c3BF81Df3CFa227ADBdb6E9`、`0x09278b36863bE4cCd3d0c22d643E8062D7a11377`、`0x660BfcEa3A5FAF823e8f8bF57dd558db034dea1d`、`0xE9bc552fdFa54b30296d95F147e3e0280FF7f7e6`、`0x30a822CDD2782D2B2A12a08526452e885978FA1D`、`0xB4a862A81aBB2f952FcA4C6f5510962e18c7f1A2`、`0x0e8C1E2881F35Ef20343264862A242FB749d6b35`、`0x9271EDdda0F0f2bB7b1A0c712bdF8dbD0A38d1Ab`、`0xe69753Ddfbedbd249E703EB374452E78dae1ae49`、`0x2290937A4498C96eFfb87b8371a33D108F8D433f`、`0x959c4CA19c4532C97A657D82d97acCBAb70e6fb4`、`0x52207Ec7B1b43AA5DB116931a904371ae2C1619e`、`0x9eF42873Ae015AA3da0c4354AeF94a18D2B3407b`、`0x1542368a03ad1f03d96D51B414f4738961Cf4443`、`0x21032176B43d9f7E9410fB37290a78f4fEd6044C`、`0xA4B2Fd68593B6F34E51cB9eDB66E71c1B4Ab449e`、`0x55CCa2f5eB07907696afe4b9Db5102bcE5feB734`、`0xA5A023E052243b7cce34Cbd4ba20180e8Dea6Ad6`、`0xdD90071D52F20e85c89802e5Dc1eC0A7B6475f92`、`0x1512fcb09463A61862B73ec09B9b354aF1790268`、`0xF302572594a68aA8F951faE64ED3aE7DA41c72Be`、`0x723a7084028421994d4a7829108D63aB44658315`、`0xf03AfB1c6A11A7E370920ad42e6eE735dBedF0b1`、`0xEB0bAA3A556586192590CAD296b1e48dF62a8549`、`0xD5b58Cf7813c1eDC412367b97876bD400ea5c489`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工攻陷 Safe{Wallet} 开发者终端并劫持 AWS 会话令牌绕过 MFA

* **行为序列与强迫交互**：
  1. **上游供应链精准刺探**：2025 年 2 月初，朝鲜 `TraderTraitor` 针对第三方多签钱包服务商 `Safe{Wallet}`（Bybit 用于执行多签审批的核心基础设施）的一名开发人员发起社会工程攻击，成功入侵其工作站。
  2. **窃取 AWS 临时会话令牌绕过 MFA**：攻击者从受控开发机中窃取活跃的 AWS 会话令牌（AWS session tokens，即用于向雇主 AWS 账号申请临时访问凭据的密钥），借此直接绕过多因素认证（MFA）控制并取得 Safe{Wallet} AWS 账号的访问权限。
  3. **错峰作案隐蔽潜伏**：攻击者刻意将操作时间窗口精准对齐该名开发人员的正常工作时段，直至劫持发生前均未触发安全团队异常警报。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段攻击者针对 Safe{Wallet} 开发人员实施社会工程攻击的具体聊天或邮件话术。

#### 阶段 2：定向替换 Safe{Wallet} 前端 JavaScript 并锁定 Bybit 特定钱包

* **行为序列与强迫交互**：
  1. **篡改前端 UI 业务代码**：取得 Safe{Wallet} 系统权限后，攻击者将平台前端原本良性的 JavaScript 代码替换为专门定制的恶意 JS 逻辑，用于暗中篡改签名交易的真实资金流向至朝鲜控制钱包。
  2. **高隐蔽性定向激活**：为避免惊动其他普通平台用户，恶意脚本被精确限定为**仅对特定的 Bybit 钱包地址生效**，其余用户交易均保持正常。
* **真实诱骗原话 / 界面文案**：原文未披露恶意 JavaScript 源码或本阶段具体界面文案。

#### 阶段 3：常规冷钱包调拨时伪造合法交易详情界面诱导多签人员盲签

* **行为序列与强迫交互**：
  1. **常规多签调拨触发前端欺骗**：2025 年 2 月 21 日，Bybit 交易所按惯例执行从冷钱包（离线高安全存储）向温钱包（联网日常调度）转移用户资金的多重签名审批流程。
  2. **所见非所签（UI 掩盖真实目的地）**：当多名 Bybit 员工打开 Safe{Wallet} 前端审查并审批该笔交易时，被篡改后的前端页面向签名人员展示了一笔**外观完全正常、目标地址看似为预设合法温钱包**的交易信息。
  3. **多签确认后发现被盗**：Bybit 多签审批人员依据前端 UI 展示的虚假正常信息完成签名放行；直至资产实际转入恶意脚本在底层隐藏设定的朝鲜控制地址后，Bybit 员工才察觉异常（报告指出，若事前采用交易预签名模拟、校验智能合约原始交易数据 `raw transaction validation` 或链下验证 `off-chain validation`，以及对大额提现设置延迟审核窗口，本可阻断该盲签攻击）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Safe{Wallet} 被篡改前端交易审批界面）】**
> * 当 Bybit 员工前往审批并签署常规资金调拨交易时，Safe{Wallet} 前端 UI 向其展示的是一笔看起来完全合法、收款地址为预期目标钱包的正常交易界面（实际上底层目的地已被恶意 JavaScript 改写为朝鲜攻击者控制地址）。

#### 阶段 4：15 亿美元 ETH 迅速跨链转换、混币分散与地下洗钱网络变现

* **行为序列与强迫交互**：
  1. **闪电换币至更难追踪的 BTC UTXO 网络**：作案得手后，`TraderTraitor` 迅速将以太坊账户模型下的被盗 ETH 兑换为基于未花费交易输出（UTXO）模型的比特币（BTC）及其他虚拟资产。Bybit CEO Ben Zhou 于 2025 年 3 月 20 日披露，攻击者已将 **86.29%** 的被盗 ETH 兑换为 BTC。
  2. **DEX、跨链桥、混币器与「饱和泛洪（flood the zone）」洗钱**：据 TRM Labs 与 Bybit 披露，攻击者动用大量中间钱包、去中心化交易所（DEX）、跨链桥及 BTC/ETH 混币器切断链上关联，随后接入点对点（P2P）场外交易商，并疑似借助位于中国及东南亚有组织犯罪团伙提供的“洗钱即服务（money laundering-as-a-service）”，通过成千上万笔钱包间与 DEX 交易实施“饱和泛洪”战术瘫痪合规分析与执法追踪，最终在交易所兑付为美元、欧元等法定货币。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FBI Public Service Announcement: North Korea Responsible for $1.5B Bybit Hack](https://www.fbi.gov/investigate/cyber/alerts/2025/north-korea-responsible-for-1-5-billion-bybit-hack)
  * [Wilson Center: The Bybit Heist - What Happened & What Now?](https://www.wilsoncenter.org/article/bybit-heist-what-happened-what-now)
