# [事件] Telegram小应用TON交易伪造+5000 USDT备注弹窗误导转账钓鱼

* **攻击类型**：金融欺诈 · TON 生态区块链交易备注钓鱼（Comment Phishing）、手续费收割攻击（Fee Scavenging Attacks）、首尾地址投毒（Front-and-Back Address Phishing）及匿名号码 NFT 盗号
* **活跃时间与地区**：2024 年（慢雾 SlowMist 团队技术安全专题披露） · 全球 / Telegram 与 TON（The Open Network）生态
* **涉事软件与样本**：目标链与核心协议：**TON（The Open Network）** 主网、**Jetton** 标准代币（由 `Jetton-minter` 与 `Jetton-wallet` 双合约构成）、`wallet-v4-code.fc` 钱包合约；关联生态应用与资产载体：Telegram 生态钱包（旧档案记录原报告配图示例涉及 **Tonkeeper** 交易确认弹窗）及 **Anonymous Telegram Number NFT**；示例公开测试/说明地址与公钥：原始公钥 `E39ECDA0A7B0C60A7107EC43967829DBE8BC356A49B9DFC6186B3EAC74B5477D`、增强公钥 `Pubjns2gp7DGCnEH7EOWeCnb6Lw1akm538YYaz6sdLVHfRB2`、原始地址 `0:b4c1b2ede12aa76f4a44353944258bcc8f99e9c7c474711a152c78b43218e296`、用户友好型可回弹（Bounceable）主网地址 `EQC0wbLt4Sqnb0pENTlEJYvMj5npx8R0cRoVLHi0MhjilkPX`；高额诱饵手续费量级：**1 TON**

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用 TON 生态机制投放诱饵资产或投毒交易记录

* **行为序列与强迫交互**：
  1. **备注钓鱼与高价值空投引流**：攻击者依托 Telegram 与 TON 的深度集成特性，向用户钱包批量空投看似带有高额奖励通知的交易，或在 Telegram 内置小应用/空投引导页中发起待签交易。同时针对 **Anonymous Telegram Number NFT** 持有者（若未开启两步验证）发起钓鱼诱导。
  2. **手续费收割攻击（Fee Scavenging）前戏**：受害者钱包突然收到看似垃圾空投的各类 NFT 或 Jetton 代币；当用户点开详情查看时，这些代币在界面上显示出相当可观的账面价值，诱使用户尝试转移、领取或交互。
  3. **首尾相似地址投毒（Front-and-Back Address Phishing）**：攻击者全网扫描并生成与目标用户地址**开头和结尾数位字符完全相同**的仿冒合约账户；每当受害者正常发起一笔转账后，攻击者立刻用该仿冒账户紧随其后打入一笔极小额交易，从而在受害者的钱包交易历史中留下以假乱真的记录。
  4. **假充值攻击（Fake Deposit）铺垫**：攻击者发行与合法 Jetton 代币元数据（metadata）完全一致的假代币（Fake Tokens），或向不存在的钱包合约发送设置 `Bounceable` 标志的消息以制造“回弹退币”假象。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体诱骗话术原句（主要通过空投代币账面估值、高仿历史转账记录及 Telegram 钓鱼入口制造信任假象）。

#### 阶段 2：唤起钱包签名弹窗或引导历史地址回转

* **行为序列与强迫交互**：
  1. 在 **Comment Phishing（备注钓鱼）** 场景中，攻击者利用 TON 原生支持在转账交易中附加文本备注（`Comment`）的特性（该字段原本主要用于用户向中心化交易所充值时填写个人 User ID）。当 Telegram 内置网页/小应用或外部空投链接唤起钱包确认弹窗时（旧档案记录报告原图示例为唤起 **Tonkeeper** 确认窗），攻击者在待确认交易的 `Comment` 字段中刻意写入欺诈性提示文本，将其伪装成“系统入账/空投发放通知”。
  2. 在 **Fee Scavenging** 场景中，当受害者尝试对收到的“高价值空投代币”执行转账或领取操作并唤起钱包签名页时，钱包界面依据恶意代币合约的构造，估算出高达 **1 TON** 的异常高额交易手续费（钱包由于 TON 异步执行机制通常会预估并附带额外代币作为手续费）。
  3. 在 **Address Phishing** 场景中，当受害者日后需要向该对象回款或重复转账时，习惯性地直接从钱包交易历史中复制近期地址，由于首尾字符完全一致而忽略中间段差异，误将攻击者仿冒地址填入收款栏。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 慢雾（SlowMist）报告明确指出攻击者在 TON 转账 `Comment` 字段中写入欺诈性信息误导用户（`"They write fraudulent information in the comments to deceive users and steal their assets"`，中文直译：“他们在备注中写入欺诈性信息以欺骗用户并窃取其资产”）；另据旧档案对报告原图示例的记录，该弹窗在交易备注栏展示类似“Receive +5,000 USDT”（领取/入账 +5,000 USDT）的虚假提示，以此掩盖交易实际方向为向外转出资产或支付高额费用的事实。

#### 阶段 3：用户误信备注或高估值空投而签署恶意交易

* **行为序列与强迫交互**：
  1. 由于钱包确认界面中欺诈性的 `Comment` 备注文本极为醒目，而部分普通用户未能区分“用户可自定义的备注文本”与“真实链上资产流向”，受害者误以为点击确认即可获得备注中宣称的入账奖励（如大额 USDT），遂完成离线签名并广播交易。
  2. 在手续费收割变体中，受害者见到空投代币显示“价值不菲”，认为支付 **1 TON** 手续费仍有利可图，遂点击确认执行交易。
  3. 在 **Anonymous Telegram Number NFT** 钓鱼场景中，未启用两步验证（Two-Step Verification）的用户被诱骗签署或交出该 NFT。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段新增界面交互文案。

#### 阶段 4：链上资金转出、1 TON 手续费吞没或 Telegram 账号全面失陷

* **行为序列与强迫交互**：
  1. **备注钓鱼与地址投毒结果**：签名广播后，交易经由受害者的 TON 钱包合约校验签名并执行，将受害者钱包内的真实 TON 或 Jetton 资产不可逆地转入攻击者控制的地址，承诺的空投收益并不存在。
  2. **手续费收割结果**：在恶意构造的代币合约执行过程中，合约仅直接吞没（capture）受害者随消息预付的高额 **1 TON** 手续费，而根本不会发出实际的代币转移内部消息（因此也不会触发正常的剩余 Gas 退还）。
  3. **账号接管扩展**：若攻击者通过钓鱼窃取了绑定 Telegram 的 **Anonymous Telegram Number NFT**（且目标未开两步验证），黑客可直接获得目标 Telegram 账号的完整访问权限，进而利用该账号继续实施进一步资产窃取与社交工程诈骗。
  4. **假充值收割**：未能校验 `Jetton-minter` 合约地址的自动化系统或交易所/钱包用户，因元数据相同误将 Fake Token 记为有效入账，或在 `Bounceable` 回弹消息机制下被绕过校验。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **钱包合约校验与外部消息入口（`wallet-v4-code.fc`）**：
  TON 的每个用户账户本身即为一个智能合约（而非仅由公钥直接推导），所有用户发起的链上操作都必须由其部署的钱包合约验证签名后方可放行。慢雾报告披露的标准 `wallet-v4-code.fc` 外部消息处理源码如下：
  ```func
  () recv_external(slice in_msg) impure {
    var signature = in_msg~load_bits(512);
    var cs = in_msg;
    var (subwallet_id, valid_until, msg_seqno) = (cs~load_uint(32), cs~load_uint(32), cs~load_uint(32));
    throw_if(36, valid_until <= now());
    var ds = get_data().begin_parse();
    var (stored_seqno, stored_subwallet, public_key, plugins) = (ds~load_uint(32), ds~load_uint(32), ds~load_uint(256), ds~load_dict());
    ;;##The Initial Data
    ds.end_parse();
    throw_unless(33, msg_seqno == stored_seqno);
    throw_unless(34, subwallet_id == stored_subwallet);
    throw_unless(35, check_signature(slice_hash(in_msg), signature, public_key));
    //...
  }
  ```
  上述逻辑通过 `stored_seqno`、`stored_subwallet` 与 `public_key`（由 Ed25519 算法生成）强制绑定唯一状态与签名校验；因此一旦用户在客户端对伪造 `Comment` 或恶意合约调用完成 512-bit 签名，合约即无条件视其为合法指令执行。
* **地址编码与首尾投毒结构**：
  TON 地址编码包含 `workchainId`、核心 `account_id` 以及 `Bounceable` / `Non-bounceable` 标志与校验和。原始格式如 `0:b4c1b2ede12aa76f4a44353944258bcc8f99e9c7c474711a152c78b43218e296`，对应的用户友好型主网 Bounceable 地址为 `EQC0wbLt4Sqnb0pENTlEJYvMj5npx8R0cRoVLHi0MhjilkPX`（仅有首尾数字符编码包含标志位与校验信息，中间 `account_id` 对应主干）。攻击者利用普通用户核对地址时仅看首尾字符的习惯实施首尾碰撞投毒。
* **异步四合约架构与 Fee Scavenging / Fake Deposit 机制**：
  1. **Jetton 四合约并发调用**：Jetton 代币由 `Jetton-minter`（记录总供应量、管理员及钱包代码）与每用户独立的 `Jetton-wallet`（记录个人余额与 `owner_address`）组成。Alice 向 Bob 转账至少涉及四个合约的消息异步传递：Alice 钱包合约 → Alice 的 Jetton-wallet → Bob 的 Jetton-wallet → 通知 Bob 钱包合约，并将剩余 Gas 退回指定响应地址。
  2. **手续费预估放大漏洞（Fee Scavenging）**：由于 TON 跨分片异步调用无法提前确定精确 Gas 消耗，钱包默认按预估上限多转入代币作为手续费并在结束后退款；恶意合约故意推高手续费估算值（如诱发 **1 TON** 预估费）并在接收消息后截留全部费用而不向后续合约发送转账消息。
  3. **Fake Tokens 与 Bounce 误判**：`Jetton-minter` 可部署任意相同名称/符号元数据的假币合约；若接收方仅读元数据而不核验 Minter 合约地址，即会误判假充值；同时若向未部署合约的目标发送 `Bounceable` 消息，系统会自动将资金扣除手续费后弹回（Bounced Message）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist: Introduction to TON Security & Comment Phishing](https://slowmist.medium.com/introduction-to-ton-accounts-tokens-transactions-and-asset-security-899a58619fb2)
