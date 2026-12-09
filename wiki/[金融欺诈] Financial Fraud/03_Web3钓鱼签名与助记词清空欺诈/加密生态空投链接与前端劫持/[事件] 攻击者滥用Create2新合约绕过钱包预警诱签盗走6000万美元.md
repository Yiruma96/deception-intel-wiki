# [事件] 攻击者滥用Create2新合约绕过钱包预警诱签盗走6000万美元

* **攻击类型**：金融欺诈 · 加密钱包授权钓鱼（Wallet Drainer）+ 以太坊 `CREATE2` 预计算零历史合约绕过钱包安全警报 + `CREATE2` 近似地址混淆欺诈（Address Spoofing）
* **活跃时间与地区**：2023-05 – 2023-11（TWCERT/CC 于 2023-11-24 通报；近似地址混淆变体自 2023-08 起持续观测；WalletProbe 于 2025-04 发布实证评估） · 全球以太坊及多链钱包用户 · 半年内累计窃得高达 6,000 万美元加密资金、波及近 10 万名（99K）受害者；单案受害者被转走价值 927,000 美元的 GMX 代币；2023-08 起记录到 11 起近似地址混淆案共损失 300 万美元（最大单笔 160 万美元）；WalletProbe 对 39 款主流浏览器钱包扩展测试显示全部存在可被滥用的资产窃取攻击面（其中 29 款存在过失授权隐匿 `V5`、29 款对已知钓鱼地址 `V7` 无提示、6 款支持 ENS 解析的扩展全部受跨链 `CREATE2` 解析缺陷 `V12` 影响）
* **涉事软件与样本**：滥用机制：以太坊 Constantinople 升级引入的 `CREATE2` 操作码；恶意调用与欺骗函数：`approve`、`increaseAllowance`、`setApprovalForAll`、`Permit`、`Permit2Single`、`Permit2Batch`、`PermitForAll`、`claimRewards`、`getBonus`、`securityUpdate`、`upgradeReward`、`upgradeStrength`；受测浏览器钱包生态样本（WalletProbe 实测 39 款浏览器钱包与安全扩展，含 MetaMask、OKX、Rabby、Coinbase、Phantom、Trust Wallet、Bitget、TokenPocket、Wallet Guard、Pocket Universe、Web3 Antivirus、Fire 等）；原始通报未披露单一钓鱼域名或涉案合约完整地址哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用 `CREATE2` 预计算零历史合约地址与近似混淆地址

* **行为序列与强迫交互**：
  1. **预计算零历史新合约地址（绕过静态黑名单）**：攻击者滥用以太坊在「Constantinople」改版中推出的 `CREATE2` 功能，在链上正式部署智能合约之前，提前计算出全新的合约/钱包地址。由于该地址尚未部署过合约且不含任何过往恶意交易记录，常规基于历史风险地址库的风控规则无法提前命中。
  2. **生成近似混淆地址与跨链同名部署**：另一类变体中，攻击者利用 `CREATE2` 凭空构造出与受害者个人自有地址高度相似的钱包地址以混淆视线；此外 WalletProbe 论文（攻击向量 `V12`）揭示，在多链 ENS 场景下，若钱包扩展仅按以太坊主网解析 ENS 而不校验当前连接链，攻击者可通过 `CREATE2` 在用户所连的其他链上部署与以太坊 ENS 解析结果完全相同的地址并接管资金（受测 6 款支持 ENS 解析的钱包扩展全部受影响，在逾 200 万个以太坊 ENS 中检出超 6.4 万个存在跨链暴露风险）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：钓鱼前端构造恶意授权与欺骗性合约调用

* **行为序列与强迫交互**：
  1. 钓鱼前端向受害者的浏览器钱包扩展推送恶意智能合约签名或交易请求，诱导受害者交互确认。
  2. 为规避钱包前端提示，攻击者可采用 `increaseAllowance`、`setApprovalForAll`、`Permit`、`Permit2Single`、`Permit2Batch`、`PermitForAll` 等进阶授权函数，或剥离输入数据（`input data`）中的 `0x` 前缀，绕过部分仅监控标准 `approve()` 调用的钱包告警（WalletProbe 攻击向量 `V5`）。
  3. 另一类攻击者在恶意合约中使用 `claimRewards`、`getBonus`、`securityUpdate` 等欺骗性函数名称（WalletProbe 攻击向量 `V8`），在无交易模拟（Transaction Simulation）的钱包弹窗中伪装为领奖或安全升级操作。
  4. 在近似地址混淆案件中，攻击者将 `CREATE2` 生成的近似地址混入历史交互记录或目标地址栏，诱导受害者误判收款地址为本人自有钱包。
* **真实诱骗原话 / 界面文案**：

> **【恶意合约欺骗性函数名界面标识（WalletProbe 实证汇总）】**
> * `claimRewards`（“领取奖励”）、`getBonus`（“获取奖金”）、`securityUpdate`（“安全更新”）、`upgradeReward`（“升级奖励”）、`upgradeStrength`（“提升强度”）

#### 阶段 3：钱包端侧预警静默与受害者诱签确认

* **行为序列与强迫交互**：
  1. 当签名或转账目标为 `CREATE2` 预计算的全新合约地址时，由于该地址无任何历史恶意记录，钱包内置的风险地址交易警示未能触发（TWCERT/CC 披露特征）；WalletProbe 实测亦表明，针对 Scam Sniffer 标注的 1,000 个钓鱼地址，29 款钱包扩展完全不触发提醒，而可检测的 10 款扩展中除 Phantom、Coinbase、Core 外，其余 7 款平均识别率仅 8.56% 且对近两个月内新标注地址均无响应（攻击向量 `V7`）。
  2. 受害者在钱包扩展弹窗未出现高危红色告警或仅见诱导性函数名的情况下，最终签署恶意智能合约授权或确认资金转出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗文案。

#### 阶段 4：链上动态部署合约与资产清扫收割

* **行为序列与强迫交互**：
  1. 受害者完成签署后，攻击者将窃取的代币资金直接转入前述预计算的新合约地址并部署对应合约执行收割，资金一旦转出便不可逆转。
  2. **典型大案实证（GMX 代币窃案）**：TWCERT/CC 引用 Scam Sniffer 披露的一起近期窃取记录显示，一名受害者签署恶意智能合约后，价值 927,000 美元的 GMX 代币被转移至此类 `CREATE2` 预计算合约地址中遭到窃取。
  3. **整体受损规模**：该类手法在六个月内累计窃取高达 6,000 万美元加密资金，受害者接近 10 万人（99K）；自 2023 年 8 月起观测到的 11 起近似地址混淆诈骗亦造成共计 300 万美元损失，最大单笔损失达 160 万美元。

---

### 真实样本静态逆向与代码对抗特征

* **高级授权与格式化绕过（WalletProbe `V5`）**：
  * 除基础 ERC-20 `approve()` 外，攻击者常利用 `increaseAllowance`、`setApprovalForAll`、`Permit`、`Permit2Single`、`Permit2Batch`、`PermitForAll` 获取代币支配权。WalletProbe 在 39 款钱包扩展上的实测显示：29 款受 `V5` 影响，其中 26 款对上述进阶授权函数预警失效，14 款在移除 `input data` 的 `0x` 前缀后告警消失，20 款存在语义不敏感缺陷（如 `setApprovalForAll()` 会触发警告，但语义等价的 `approve(amount=0xff...)` 却不告警）。
* **已知高危函数与恶意模式对照（WalletProbe Table 6）**：
  * `Overlooked Approval` 链上函数：`approve`、`increaseAllowance`、`setApprovalForAll`、`Permit`、`Permit2Single`、`Permit2Batch`、`PermitForAll`
  * `NFT listing` 链上函数：`fulfillAdvancedOrder()`、`fulfillBasicOrder()`、`fulfillOrder()`、`execute()`、`bulkExecute()`
  * `Deceptive Function Name` 函数族：`claimRewards`、`getBonus`、`securityUpdate`、`upgradeReward`、`upgradeStrength`（研究统计到 7,049 个含此类函数且只进不出的欺诈合约，涉及 36,019 笔受害交易、逾 1,550 万美元损失）
  * `Dangerous eth_sign`：利用 `eth_sign` 诱导盲签任意消息
* **`CREATE2` 地址生成与黑名单滞后对抗**：
  * 攻击者通过 `CREATE2` 为不同钓鱼会话或跨链场景（`V12`）生成尚未部署的零历史地址，令依赖事后黑名单同步与过往恶意交易记录的安全检测模块在交易签名时刻处于盲区。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [駭侵者濫用以太坊功能，竊得6000 萬美元加密資金 - TWCERT/CC](https://www.twcert.org.tw/tw/cp-104-7543-ff1bf-1.html)
  * [WalletProbe: A Testing Framework for Browser-based Cryptocurrency Wallet Extensions - ResearchGate](https://www.researchgate.net/publication/390846047_WalletProbe_A_Testing_Framework_for_Browser-based_Cryptocurrency_Wallet_Extensions)
