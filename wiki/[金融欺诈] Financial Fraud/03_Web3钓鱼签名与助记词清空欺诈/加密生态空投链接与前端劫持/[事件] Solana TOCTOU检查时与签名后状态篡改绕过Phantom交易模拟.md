# [事件] Solana TOCTOU检查时与签名后状态篡改绕过Phantom交易模拟

* **攻击类型**：金融欺诈 · Solana 链上交易时间差攻击（TOCTOU, Time-of-Check to Time-of-Use）绕过钱包交易模拟预览与资产清扫（Wallet Drainer）
* **活跃时间与地区**：2024 年 9 月由 Blockaid 公开披露（真实链上案例发生于 Solana 区块 `247363970` 至 `247363977`） · 全球范围（Solana 生态钱包及 dApp 交互用户） · Blockaid 披露的 Vanish Drainer 真实受害案例单笔被盗约 3,000 美元等值代币（状态篡改交易与资产清扫交易仅间隔 7 个区块 / 数秒）
* **涉事软件与样本**：
  * **恶意家族与设施**：Vanish Drainer 及其控制的恶意 dApp 前端与链上 Solana 恶意程序（无可见源码引用或 Anchor IDL）
  * **靶向客户端机制**：依赖链前交易模拟（Transaction Simulation）向用户展示资产变动预览的 Solana 钱包与 dApp（含常见客户端钱包模拟界面，如预览显示入账 SOL 与 GUMMY 代币）
  * **链上关键状态与区块指纹**：
    * 触发恶意分支的状态账户（Token Account Mint 地址）：`CPMbUt3SSoeoCJGCzhqmy7ZoaHWqd8AQPTvYiNeSxatt`
    * 攻击者链上状态篡改交易所在区块：`247363970`
    * 受害者已签名交易实际执行并盗刷的区块：`247363977`（7 个区块后）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：部署带隐藏状态分支的恶意程序并诱导接入恶意 dApp

* **行为序列与强迫交互**：
  1. 攻击者（如 Vanish Drainer 运营者）在 Solana 链上部署恶意程序（Program），特意不提供源码引用或 Anchor IDL，以规避静态可读性审查。
  2. 该程序内部预设了“良性流程”与“恶意清扫流程”双分支，其切换开关取决于特定链上状态是否成立——在 Vanish Drainer 实案中，程序通过检测 Mint 地址为 `CPMbUt3SSoeoCJGCzhqmy7ZoaHWqd8AQPTvYiNeSxatt` 的代币账户是否存在来决定是否触发恶意逻辑。部署初期该条件处于未激活状态。
  3. 攻击者搭建并控制恶意 dApp 前端，诱导 Solana 钱包用户连接钱包并触发交易签名流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：检查时（Time of Check）呈现完全良性的钱包模拟预览诱骗签名

* **行为序列与强迫交互**：
  1. 当用户在恶意 dApp 上发起交易时，钱包或平台在用户签名前自动运行交易模拟（Transaction Simulation），依据当前链上状态预览交易执行结果。
  2. 由于此时恶意状态条件尚未被触发（`CPMbUt3SSoeoCJGCzhqmy7ZoaHWqd8AQPTvYiNeSxatt` 对应代币账户尚未创建/激活），恶意程序按良性路径运行，钱包模拟界面向受害者展示完全安全且看似有利的纯入账预览（例如攻击者客服聊天群中晒出的模拟绕过效果截图显示用户将收到 `+31.56056 SOL` 与 `+31.5626 GUMMY`）。
  3. 受害者基于模拟预览给出的“纯收益/安全结果”产生虚假安全感，并在钱包弹窗中点击确认，将签名后的交易交回由攻击者控制的 dApp。
* **真实诱骗原话 / 界面文案**：

> **【钱包模拟预览界面欺骗文案（来自报告披露的攻击者客服聊天截图）】**
> * `"Solana +31.56056 SOL"`（模拟预览显示用户账户将净入账 31.56056 SOL）
> * `"GUMMY +31.5626 GUMMY"`（模拟预览显示用户账户将净入账 31.5626 GUMMY）
>
> **【攻击者内部客服炫耀原话】**
> * `"Bypass available in such form aswell"`（“这种形式的模拟绕过同样可用”）

![阶段 2 实景（报告原图）：攻击者客服群披露的钱包模拟欺骗效果截图，显示纯入账 +31.56056 SOL 与 +31.5626 GUMMY 及绕过说明](../../../assets/report_screenshots/p3_ff/blockaid-io-a39359c4b8_fcbe9c47.png)

#### 阶段 3：签名后抢跑篡改链上状态并执行清扫（Time of Use）

* **行为序列与强迫交互**：
  1. 由于 dApp 由攻击者控制，受害者完成签名后交易并不会立刻由用户端广播，而是先停留在攻击者后端手中。
  2. 攻击者基础设施立即向链上发送一笔专门的“状态设置交易”（State-setting Transaction），在链上激活前述隐藏条件（在 Vanish Drainer 实案中，该状态设置交易执行于区块 `247363970`），将恶意程序切换至恶意分支。
  3. 紧接着，攻击者广播受害者先前已签名的交易并使其在区块 `247363977` 上链执行——距离状态设置交易仅隔 7 个区块（数秒之内）。
  4. 由于 Solana 运行时模型规定用户签署交易即授予所有参与程序无限制修改交易内可写账户（Writable Accounts）的权限，此时以被篡改状态运行的恶意程序直接转走受害者钱包内约 3,000 美元等值的代币资产，而受害者在签名前完全无法预见且在数秒上链后已无法撤回。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Blockaid 绘制的 Solana TOCTOU 攻击完整时序图，展示检查时（模拟安全并签名）与使用时（攻击者修改链上程序状态后广播执行清扫）的时间差利用](../../../assets/report_screenshots/p3_ff/blockaid-io-a39359c4b8_d32abb20.png)

---

### 真实样本静态逆向与代码对抗特征

* **Solana 可写账户权限架构与 TOCTOU 状态开关机制**：
  * **无限制可写账户修改权限**：在 Solana 运行时架构下，一旦用户对某笔交易签名，即默认授权交易中涉及的所有程序对其包含的可写账户（Writable Accounts）进行无限制修改，使任意被纳入交易的恶意程序均有机会在执行期划转用户的 SOL 或 SPL 代币。
  * **隐蔽状态开关与去 IDL 对抗**：Vanish Drainer 恶意程序不公布源码引用且缺失 Anchor IDL，增大静态反编译识别难度；其内部以 Mint 为 `CPMbUt3SSoeoCJGCzhqmy7ZoaHWqd8AQPTvYiNeSxatt` 的代币账户是否存在作为条件分支开关，在区块 `247363970`（状态激活）与区块 `247363977`（执行盗刷）的 7 区块窗口内完成状态翻转。
  * **现有防线局限**：虽然 Lighthouse Protocol 可尝试向交易注入断言指令（Assertion Instruction）校验终态是否与模拟一致，但受限于 Solana 交易体积上限（Transaction Size Limits），在部分复杂交易中难以通用嵌入，且无法独立覆盖不依赖模拟绕过的直接钱包盗刷手法。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Blockaid: Dissecting TOCTOU Attacks on Solana Simulation](https://blockaid.io/blog/dissecting-toctou-attacks-how-wallet-drainers-exploit-solanas-transaction-timing)
