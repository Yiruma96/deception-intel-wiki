# [事件] Solana假空投页诱导签署Assign权限转让指令绕过钱包余额变动预览盗币

* **攻击类型**：Web3 钱包权限劫持钓鱼（利用 Solana `Assign` / `SetAuthority` 指令篡改账户底层 `Owner` 权限并绕过交易模拟余额变动预览）
* **活跃时间与地区**：2024 年 5 月披露（受害者当日遭遇钓鱼攻击后向慢雾求助） · 全球 Solana 生态用户 · 单起典型案例直接损失超过 3,000,000 美元加密资产（其中流向主洗钱路径 Flow 1 约 238 万美元、Flow 2 约 79 万美元），另有约 2,000,000 美元资产被锁死在 DeFi 协议中无法移动（后经相关 DeFi 协议及多方协助成功追回，包括约 217 万枚 `PYUSD` 与 4,548 枚 `USDC`）
* **涉事软件与样本**：
  * **受害者钱包地址**：`9w2e3kpt5XUQXLdGb51nRWZoh4JFs6FL7TdEYsvKq6Wb`
  * **接管权限的恶意地址**：`GKJBELftW5Rjg24wP88NRaKGsEBtrPLgMiv3DhbJwbzQ`
  * **滥用指令与系统程序**：`assign` 指令（修改系统账户 Owner）、`SetAuthority` 指令（修改代币账户权限）；Solana 官方系统程序 `11111111111111111111111111111111` 与代币程序 `TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA`
  * **涉案代币种类**：`SOL`、`PAYAI`、`CASH`、`CARDS`、`JitoSOL`、`POLYFACTS`、`PUMP`、`PYUSD`、`CAP`、`USDC`、`ETH`、`DAI`
  * **链上洗钱主控地址与关联地址**：
    * Flow 1 主地址：`BaBcXDgbPgn85XtEQK7TZV8kZuFpT4iWVAs4QJoyNSmd`；关联中继地址 `YDrMfsB…`、`7E4eNkK…`、`FyB2jDJbTdmW…`、`25nULbv…`、`6qdtH5D…`、`5rJdvkp…`、`2etvjZH…`、`2xFzAda…`
    * Flow 2 主地址：`7pSj1RxHf77G3XeisvnNAtbyx5AFjYPcChswWhZe9bM8`；关联中继与跨链地址 `FiywJZ2Z…`、`0xDCFa6f…`（Arbitrum）、`Ah5Rs916…`、`0xd2c1c2A…`（Base / Ethereum）
    * 获救资产转移地址：`fgR5PJF…`
  * **洗钱流转平台与跨链桥**：`Binance`、`HTX`、`KuCoin`、`Letsexchange`、`ChangeNOW`、`Changelly`、`Relay.link`、`1inch`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚假空投与官方公告伪装引流

* **行为序列与强迫交互**：
  1. 攻击者将恶意钓鱼链接伪装为空投申领、奖励领取、链上任务、早期白名单资格或仿冒项目官方公告进行传播。
  2. 受害者访问看似无害的钓鱼前端并连接持有大额资产（超 500 万美元级别）的 Solana 主钱包 `9w2e3kpt5XUQXLdGb51nRWZoh4JFs6FL7TdEYsvKq6Wb`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者将恶意链接伪装为 Solana 生态项目的空投（airdrops）、奖励（rewards）、交互任务（quests）、早期白名单资格（early whitelist access）或假冒官方公告（fake official announcements），诱导受害者点击并连接钱包。

#### 阶段 2：构造零余额变动交易并利用账户模型认知盲区

* **行为序列与强迫交互**：
  1. 钓鱼前端向受害者钱包发起签名请求，交易内部并非传统代币授权（approval）或即时转账，而是包含修改账户底层归属权的 `assign` 指令，目标是将受害者账户的 `Owner` 由默认的系统程序（`11111111111111111111111111111111`）更改为攻击者控制地址 `GKJBELftW5Rjg24wP88NRaKGsEBtrPLgMiv3DhbJwbzQ`。
  2. 攻击者精准利用了两个反直觉机制来绕过防线：第一，钱包在签名前通常会模拟交易执行并展示资产余额变动，而该笔变更 `Owner` 的交易不会产生任何可见的代币余额减少；第二，习惯传统以太坊（Ethereum）EOA 模型的用户普遍认为“私钥即永久拥有账户所有权”，并未意识到 Solana 账户的 `Owner` 字段可被指令修改。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钱包交易模拟预览界面未显示任何资产余额减少（no visible balance changes），表面上不涉及资金转出，令受害者误判该签名无资金损失风险。

#### 阶段 3：诱导点击批准完成底层 Owner 权限移交

* **行为序列与强迫交互**：
  1. 受害者在确认界面看到余额无变动后放松警惕，点击签署并批准了该笔包含 `assign` 指令的交易。
  2. 交易上链后，钱包账户 `9w2e3kpt5XUQXLdGb51nRWZoh4JFs6FL7TdEYsvKq6Wb` 的核心 `Owner` 权限被静默替换为 `GKJBELftW5Rjg24wP88NRaKGsEBtrPLgMiv3DhbJwbzQ`，性质等同于 TRON 生态中的“恶意多签（malicious multisig）”接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：权限锁死、资产洗劫与多层跨链洗钱

* **行为序列与强迫交互**：
  1. 受害者当日发现钱包出现异常授权记录且无法撤销权限；尝试从受控账户向自己名下其他地址发起转账以验证控制权时，所有交易均告失败——资产虽仍“可见（visible）”，但受害者已彻底丧失转账、撤销授权及操作 DeFi 资产的控制权。
  2. 攻击者随即转走账户内可动用资产，造成超 300 万美元损失，并通过两条主链路清洗赃款：
     * **Flow 1（`BaBcXDgbPgn85XtEQK7TZV8kZuFpT4iWVAs4QJoyNSmd`，约 238 万美元）**：将 `PAYAI`、`CASH`、`CARDS`、`JitoSOL`、`POLYFACTS`、`PUMP`、`PYUSD`、`CAP` 兑换为 `SOL`（其中 `PUMP` 先转至 `7E4eNkK…` 再兑换），随后分 6 路经数十个中继地址（`YDrMfsB…` 717.5 SOL、`7E4eNkK…` 7,556.89+2,218 SOL、`FyB2jD…` 2,161.88+5,050.93 SOL、`6qdtH5D…` 2,053 SOL、`5rJdvkp…` 20 SOL、`2xFzAda…` 2,142 SOL）分散充入 `Binance`、`Letsexchange`、`HTX`、`KuCoin`、`ChangeNOW`、`Changelly` 等平台。
     * **Flow 2（`7pSj1RxHf77G3XeisvnNAtbyx5AFjYPcChswWhZe9bM8`，约 79 万美元）**：将 `JitoSOL`、`PUMP`、`POLYFACTS` 等兑换为 `SOL` 后，5,742 SOL 转入此前曾接收其他钓鱼赃款（2,772.8 SOL）的地址 `FiywJZ2Z…`，再使用 `Relay.link` 将 8,579.92 SOL 跨链兑换为 ETH 至 Arbitrum 地址 `0xDCFa6f…`，并经 `1inch` 反复跨链回换为 SOL；剩余 215.89 SOL 转至 `Ah5Rs916…` 换为 29,875 USDC，再拆分为 5,000（4 笔）与 19,875.38 DAI 经 `Relay.link` 跨链至 Base 与 Ethereum 地址 `0xd2c1c2A…`（其中两笔 5,000 USDC 交易被退回）。
  3. 受害者另有约 200 万美元锁仓在 DeFi 协议中的资产（含约 217 万 `PYUSD` 与 4,548 `USDC`）因协议限制未被立即转走，最终在相关 DeFi 协议与多方协助下通过地址 `fgR5PJF…` 成功抢救追回。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Solana 三类账户的 Owner 修改机制（SlowMist 技术剖析与实测）**：
  * **普通钱包账户（Normal Accounts）**：创建时默认 `Owner` 为系统程序 `11111111111111111111111111111111`。外部命令或脚本无法直接修改其 `Owner`，但程序在交易中可通过 `assign` 指令（经 Solana CLI 或 `@solana/web3.js` 调用）将账户 `Owner` 更改为指定的 `new_owner`。一旦签名批准，原私钥持有者即失去发起转账与撤销权限的能力。
  * **程序派生地址（PDA Accounts）**：通常由派生它的智能合约作为 `Owner`（例如持币 Token Account 的 `Owner` 为代币程序 `TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA`）。慢雾实测验证 PDA 的 `Owner` 仅在账户数据为空时可通过 `assign` 修改；若尝试修改已初始化 PDA 的 `Owner`，运行时将报错：`"instruction illegally modified the program id of an account."`；若在最终 `assign` 前写入数据，则报错：`"instruction modified data of an account it does not own."`。此外，PDA 的签名权基于种子与程序 ID 派生（seeds + program ID），不依赖 `Owner` 字段。
  * **代币账户（Token Accounts）**：由代币程序自身逻辑控制所有权，常在钓鱼攻击中配合 `SetAuthority` 指令被批量篡改控制权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist: Beware of Solana Phishing Attacks Altering Wallet Owner Permissions](https://slowmist.medium.com/beware-of-solana-phishing-attacks-wallet-owner-permissions-may-be-altered-708bbb30518e)
