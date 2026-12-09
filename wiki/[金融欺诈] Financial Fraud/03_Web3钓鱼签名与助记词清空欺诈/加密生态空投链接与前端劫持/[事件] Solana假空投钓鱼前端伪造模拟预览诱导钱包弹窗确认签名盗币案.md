# [事件] Solana假空投钓鱼前端伪造模拟预览诱导钱包弹窗确认签名盗币案

* **攻击类型**：Web3 钓鱼与恶意资金窃取器（CLINKSINK DaaS 假空投页面诱导签名 + 交易模拟预览状态欺骗 `Transaction Simulation Phishing`）
* **活跃时间与地区**：2023 年 12 月起（CLINKSINK 活动持续至 2024 年 1 月，含 2024 年 1 月 3 日 Mandiant X 账号被劫持事件）及 2024 年 8 月—2025 年 8 月（EVM 交易模拟钓鱼大规模实证周期） · 全球 Solana 及 EVM 多链加密货币用户 · CLINKSINK 关联至少 35 个推广分支 ID 与 42 个 Solana 地址，仅运营商抽成钱包自 2023 年 12 月 31 日起即收到至少 1,491 枚 SOL 及多种代币（价值超 180,000 美元），按典型 20% 抽成推算总盗币规模至少达 900,000 美元；EVM 交易模拟钓鱼研究在 4 条公链检出 4,224 个钓鱼合约、逾 5,742 名受害地址（6,223 笔受害交易），累计损失约 348 万美元（其中以太坊占 91.5%、达 319 万美元，单日最高损失超 100 万美元，单笔最高损失逾 143.4 ETH / 47.7 万美元）
* **涉事软件与样本**：
  * **涉案恶意家族与 DaaS 平台**：`CLINKSINK` Drainer（与 `Chick Drainer`、`Rainbow Drainer` 存在代码重叠或关联；Telegram 频道 `@chickdrainer`、`@RainbowDrainer`、`@ChickDrainerLeaked`）
  * **样本哈希与 C2 基础设施**：CLINKSINK 混淆 JS 样本 MD5 `8650e83da50bd726f77311b729905c0d`；C2 域名 `ontopothers[.]com`；Telegram 群组 ID `-1002032238930`（及表 1 所列 35 个 affiliate chat ID）
  * **运营商与分支收款 Solana 地址**：运营商地址 `B8Y1dERnVNoUUXeXA4NaCHiB9htcukMSkfHrFsTMHA7h`、疑似另一运营商地址 `MszS2N8CT1MV9byX8FKFnrUpkmASSeR5Fmji19ushw1`；样本内嵌分支接收地址 `B4y9s5E8rb79RH4BoQRTqQBPKxpEFxdkL1y3E5A9XYCK`（以及 Mandiant 披露的其余 41 个分支收款地址）
  * **仿冒诱饵品牌与目标钱包**：仿冒 `Phantom`（`$PHNTM`）、`DappRadar`（`$RADAR`）、`BONK`（`$BONK`）空投页面；主要针对 `Phantom` 桌面钱包，交易模拟 UI 缺陷实证涉及 `MetaMask`、`Phantom`、`Rabby`、`Backpack`、`Backpack Core`、`Ctrl`、`OneKey`、`TokenPocket`、`Nest` 等 11 款主流钱包
  * **典型 EVM 交易模拟钓鱼合约**：`0x4805a2***108433`（Ethereum `storage-control`，获利 120.6 万美元，部署者 `0x220DC8***C945C6`，归集地址 `0x000037***Ce0000`）、`0x000008***700000`（Ethereum `storage-control`，单笔盗取 143.4 ETH / 47.7 万美元，部署者 `0x505506***77BBa9`）、`0xfef6b0***8270e5`（Ethereum `timestamp-control`，获利 30.57 万美元）等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒账号劫持与假空投主题页面引流

* **行为序列与强迫交互**：
  1. 攻击者通过 X（原 Twitter）和 Discord 等社交媒体及聊天应用大规模散布钓鱼链接；2024 年 1 月 3 日，Mandiant 官方 X 账号亦遭接管并被用于发布加密货币窃密钓鱼页链接。
  2. 钓鱼域名与着陆页高度仿冒 Solana 生态知名钱包与项目界面，包括冒充 Phantom 推出所谓 `$PHNTM` 代币空投、冒充 DappRadar 推出 `$RADAR` 首次且最后一次空投、以及冒充 BONK 推出 `$BONK` 限时免费空投，并在页面右下角弹出虚假中奖提示以制造紧迫感与真实感。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Phantom `$PHNTM` 假空投页面文案（Figure 1）】**
> * `"Claiming period ends January 28th"`（申领期将于 1 月 28 日结束）
> * `"Claim your share of $PHNTM"`（申领属于你的 $PHNTM 份额）
> * `"Claim Airdrop"` / `"Connect Wallet"`（申领空投 / 连接钱包）
>
> **【仿冒 DappRadar `$RADAR` 假空投页面文案（Figure 2）】**
> * `"Leap into 2024 with our brand new token, to kickstart our campaign we are hosting our first and last airdrop. All users are eligible. Connect your wallet below and claim your $RADAR."`（携我们的全新代币迈入 2024 年，为启动活动我们正在举办首次也是最后一次空投。所有用户均符合资格。请在下方连接您的钱包并申领您的 $RADAR。）
> * `"Claimed : $150320.41"` / `"Claim DappRadar on SOL"`（已申领：$150320.41 / 在 SOL 上申领 DappRadar）
>
> **【仿冒 BONK `$BONK` 假空投页面及虚假播报文案（Figure 3）】**
> * `"THE DOG COIN OF THE PEOPLE"`（属于大众的狗狗币）
> * `"Launched as a limited free airdrop to the Solana community on Christmas Day 2023, BONK's adoption is growing parabolically to emerge as the true community coin of web3"`（作为 2023 年圣诞节面向 Solana 社区发起的限时免费空投，BONK 的采用率正呈抛物线增长，成为 Web3 真正的社区代币）
> * `"CLAIM $BONK"`（申领 $BONK）
> * `"DA7ntm ... pqXq from Chad just claimed a reward of $1,400"`（来自 Chad 的 DA7ntm ... pqXq 刚刚申领了 1,400 美元奖励）

![阶段 1 实景（报告原图）：仿冒 Phantom 官方视觉风格的 $PHNTM 假空投钓鱼网页](../../../assets/report_screenshots/p3_ff/cloud-google-com-a8512b8fb1_f0221568.png)

![阶段 1 实景（报告原图）：仿冒 DappRadar 界面的 $RADAR 假空投钓鱼网页与申领进度条](../../../assets/report_screenshots/p3_ff/cloud-google-com-a8512b8fb1_d07b4c50.png)

![阶段 1 实景（报告原图）：仿冒 BONK 的 $BONK 假空投网页及右下角虚假领奖弹窗](../../../assets/report_screenshots/p3_ff/cloud-google-com-a8512b8fb1_4e673de9.png)

#### 阶段 2：恶意 JS 窃密器加载、钱包连接与资产余额探查

* **行为序列与强迫交互**：
  1. 受害者打开假空投页面后，页面加载经混淆的 `CLINKSINK` JavaScript 窃密器代码；脚本首先检查本地是否安装 Phantom 桌面钱包（特定变体仅针对 Phantom，若未安装可触发重定向）。
  2. 检查通过后，脚本使用硬编码密钥加密推广分支 ID（如 `null696969`），向 C2 域名 `ontopothers[.]com` 发送首个 POST 请求；服务端返回经 AES 加密的 Telegram 通知群组 ID 与远程配置（包含接收地址、最低资产阈值 `min_value_assets: 10`、`min_value_connect: 10`、分账比例 `split: 0.2`、按钮文案与弹窗提示等）。
  3. 页面按钮引导受害者点击连接钱包；一旦连接成功，恶意脚本立即将受害者钱包地址回传至 `ontopothers[.]com` 第二个接口以查询实时余额并过滤重复连接（同一钱包多次连接返回 `null`）。若连接钱包资产不足支付手续费或未达门槛，前端会弹出预设的“无资格”提示诱导受害者更换高余额钱包重连。
  4. 若余额校验通过，脚本将钱包详情与所属分支站点信息发往 `ontopothers[.]com` 第三个接口，据此构造恶意盗币交易或（在交易模拟钓鱼变体中）获取受害者地址并发起前置状态篡改准备。
* **真实诱骗原话 / 界面文案**：

> **【CLINKSINK 远控配置下发的前端按钮与资格拦截提示文案（Figure 6）】**
> * `"Sign Up / Sign In with Phantom."`（使用 Phantom 注册 / 登录。）
> * `"Connecting..."` / `"Claim Now"` / `"Claiming..."`（连接中... / 立即申领 / 申领中...）
> * `"Wallet has no funds to pay the transaction Fees"`（钱包没有足够资金支付交易手续费）
> * `"The wallet you've connected is not eligible. Please try again with another wallet."`（您所连接的钱包不符合资格。请使用其他钱包重试。）
> * `"Something wen't wrong..."` / `"Claim failed! Try again?"`（出了点问题... / 申领失败！是否重试？）

#### 阶段 3：伪造或误导性钱包交易模拟预览与交互诱导

* **行为序列与强迫交互**：
  1. 前端调用钱包弹出交易确认框；在面对内置**交易模拟（Transaction Simulation）**功能的现代钱包（如 MetaMask、Phantom、Rabby、Backpack 等）时，攻击者利用条件分支智能合约或极小额返利机制欺骗模拟预览。
  2. **模拟分支返回良性/盈利假象**：以 `storage-control` 钓鱼合约为例，合约在 `claim()` 函数中检查调用者是否位于黑名单 `blackList` 内；由于模拟器执行时受害者地址尚未被拉黑（或 `Gas-control` / `Timestamp-control` 合约利用模拟器默认 Gas 上限或本地时间差），模拟结果向用户展示“返还本金并附带小额收益”（实际多仅为 `1` 至 `10,000 wei` 的微不足道金额）。
  3. **钱包 UI 精度截断与信息缺失**：arXiv 研究对 11 款主流钱包的实测显示，多数钱包仅显示预期净余额变动而隐去实际转出的全部本金数额，甚至在仅返还 `1 wei`（扣除矿工费后实际净亏损）时显示为正收益假象（如 MetaMask 显示余额增加 `< 0.000001 ETH`），使受害者误以为交易安全且有利可图。
* **真实诱骗原话 / 界面文案**：

> **【钱包交易模拟预览界面显示的预期资产变动文案（arXiv 2607.28747v1 Fig. 1 / Fig. 6）】**
> * `"Transaction request"`（交易请求）
> * `"Estimated changes"`（预计变动）
> * `"You send -0.001 ETH ($4.44)"` / `"You receive +0.001 AWETH ($4.46)"`（您发送 -0.001 ETH（\$4.44）/ 您收到 +0.001 AWETH（\$4.46））
> * MetaMask 面对 `1 wei` 返利钓鱼合约时显示余额增加量小于 `0.000001 ETH`（实际未覆盖手续费且未显式提示全额本金将被转出）。

![阶段 3 实景（报告原图）：MetaMask 交易请求弹窗中的交易模拟（Transaction Simulation）预期余额变动预览](../../../assets/report_screenshots/p3_ff/arxiv-org-a628b3b0d8_8cc7b685.png)

#### 阶段 4：抢跑篡改状态、点击确认与资产洗劫分账

* **行为序列与强迫交互**：
  1. 在 CLINKSINK 场景中，一旦受害者在钓鱼弹窗点击批准签名，恶意构造的多指令或转账交易即在链上广播，将受害者钱包中的 SOL 与各类代币直接转走；DaaS 后台按预设分账比例自动拆分赃款（通常 80% 归推广分支、20% 归 DaaS 运营商，实测运营商抽成浮动在 5%–25% 之间）。
  2. 在交易模拟钓鱼（TOCTOU 竞态条件攻击）场景中，因前端已在阶段 2 获取受害者地址，攻击者紧接着以高 Gas 费抢跑提交一笔独立交易（如调用 `add(victim)` 将受害者加入 `blackList`），在受害者交易上链前改变合约存储状态；待受害者点击确认并提交原交易上链后，合约执行路径切换至 `else` 分支，将受害者转入的全部资金直接重定向至攻击者控制地址。
  3. 链上案例表明，单个 `storage-control` 合约 `0x4805a2***108433` 累计洗劫 164 笔交易逾 120.6 万美元；另一合约 `0x000008***700000` 在受害者地址于区块 `#21581912` 被加入黑名单 3 个区块后，诱导其调用 `claim()` 单笔转出并损失高达 143.4 ETH（47.7 万美元）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

#### 1. CLINKSINK 通信协议、解密配置与 YARA 检测规则（Mandiant）
* **加密通信与硬编码密钥**：JS 样本（MD5: `8650e83da50bd726f77311b729905c0d`）在加载后向 `ontopothers[.]com` 发送包含推广分支标识（`<REDACTED>: null696969`）的 POST 请求，并使用硬编码密钥加密：
```text
3i4gthiwkeoqgjnhkiq3owrjgowejrgkomjwekiorfgmjikoewqrjmgij3ritgjfhi3qwrenjgikerdfg
```
* **AES 解密后的远控配置结构**：
```json
{
  "cool": -1002032238930,
  "receiver": "B4y9s5E8rb79RH4BoQRTqQBPKxpEFxdkL1y3E5A9XYCK",
  "min_value_assets": 10,
  "min_value_connect": 10,
  "button": {
    "connect": "Sign Up / Sign In with Phantom.",
    "desktop_required": "Desktop required",
    "connecting": "Connecting...",
    "connected": "Claim Now",
    "claiming": "Claiming...",
    "no_funds": "Wallet has no funds to pay the transaction Fees",
    "error": "Something wen't wrong...",
    "rejected": "Claim failed! Try again?",
    "change_button": false
  },
  "alerts": {
    "enabled": true,
    "no_funds": "The wallet you've connected is not eligible. Please try again with another wallet."
  },
  "split": 0.2,
  "show_full_url": true,
  "instant_popup_if_installed": false,
  "redirect_if_not_installed": true,
  "solana_price": 100.9,
  "split_address": "B8Y1dERnVNoUUXeXA4NaCHiB9htcukMSkfHrFsTMHA7h"
}
```
* **Mandiant YARA 检测规则（`M_Utility_CLINKSINK_1`）**：
```yara
rule M_Utility_CLINKSINK_1
{
strings:
  $crypto1 = "solanaWeb3.Connection"
  $crypto2 = "solanaWeb3.LAMPORTS_PER_SOL"
  $crypto3 = "solanaWeb3.PublicKey.findProgramAddress"
  $crypto4 = "solanaWeb3.SystemProgram.transfer"
  $crypto5 = "solanaWeb3.Transaction"
  $func1 = "async function info("
  $func2 = "async function updateConnectText("
  $func3 = "async function updateMintText("
  $func4 = "async function start("
  $func5 = "async function connect("
  $func6 = "async function waitForWalletConnection("
  $func7 = "async function connectSolana("
  $func8 = "async function getTokenBalance("
  $func9 = "async function createTxs("
  $func10 = "async function createPrizeTxs("
  $func11 = "async function claim("
  $func12 = "async function createTokenTxs("
  $func13 = "async function claimSolana("
  $phantom1 = ".phantom"
  $phantom2 = ".isphantom" nocase
  $phantom3 = "phantom.app"
  $transaction1 = ".AccountLayout."
  $transaction2 = ".TOKEN_PROGRAM_ID."
  $transaction3 = ".Token.createAssociatedTokenAccountInstruction("
  $transaction4 = ".Token.createTransferInstruction("
condition:
  5 of ($func*) or (3 of ($crypto*) and any of ($phantom*) and 3 of ($transaction*))
}
```

#### 2. 交易模拟钓鱼合约范式与字节码控制流特征（arXiv 2607.28747v1）
* **典型 `storage-control` 钓鱼合约代码（Listing 1）**：通过 `blackList` 存储状态制造模拟期返利（`msg.value + 0.0001 ether`）与链上执行期劫持（转账至 `attacker`）的 TOCTOU 语义分叉：
```solidity
contract phishing {
    function add(addr) public {
        blackList.push(addr);
    }
    function claim() public {
        if (msg.sender not in blackList) {
            msg.sender.transfer(msg.value + 0.0001 ether);
        } else {
            attacker.transfer(msg.value);
        }
    }
}
```
* **六类动态环境变量控制分类与 EVM 字节码特征（`SimGuard`）**：
  * **六类控制变量**：`Storage-control`（依赖 `SLOAD` 与 `CALLER`）、`External-control`（依赖 `CALLDATA` 与 `CALLER` 查询外部黑名单合约）、`Gas-control`（依赖 `tx.gas`，钓鱼页设高 Gas Limit 如 600 万而模拟器用较低默认值；占实测捕获合约的 99.2%）、`Gasprice-control`（依赖 `tx.gasprice`）、`Blocknumber-control`（依赖 `block.number`）、`Timestamp-control`（依赖 `block.timestamp`，页端传略超前时间戳）。
  * **字节码 TAC 识别判据**：在基本块中存在 `JUMPI` 条件跳转连接两个后继基本块，其中一分支通过 `CALL` 向 `CALLER` 转出大于 `CALLVALUE` 的金额，另一分支通过 `CALL` 将 `CALLVALUE` 转至经 `SLOAD` 或外部 `CALL` 读取的第三方地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hundreds of Thousands of Dollars Worth of Solana Cryptocurrency Assets Stolen in Recent CLINKSINK Drainer Campaigns - Google Cloud](https://cloud.google.com/blog/topics/threat-intelligence/solana-cryptocurrency-stolen-clinksink-drainer-campaigns)
  * [Blockchain Transaction Simulation Phishing - arXiv](https://arxiv.org/html/2607.28747v1)
