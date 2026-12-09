# [事件] Ledger连接组件遭劫持在知名DApp前端弹出伪造钱包签名框盗币案

* **攻击类型**：开源供应链投毒（前员工 NPMJS 账号会话令牌/API Key 钓鱼绕过 2FA）+ CDN 运行时动态注入 + 伪造 DApp 钱包连接弹窗与资产抽干（Angel Drainer MaaS 盲签欺诈）
* **活跃时间与地区**：2023 年 12 月 14 日（09:49 CET 投毒发布，约 14:18 CET 官方部署修复，约 5 小时后全球 CDN 缓存完成刷新；主动盗刷窗口估计在 2 小时以内） · 全球 EVM 生态 Web3 用户 · 依赖组件 `connect-kit-loader` 覆盖超过 20,454 个 GitHub 仓库（波及 Revoke.cash 等知名 DApp）；数小时内即盗走超过 60 万美元加密货币，被盗资产按 85%（攻击者）/ 15%（Angel Drainer）链上分账
* **涉事软件与样本**：受投毒开源包：`@ledgerhq/connect-kit`（受影响恶意版本 `1.1.5`、`1.1.6`、`1.1.7`；安全基线与修复版本 `1.1.4`、`1.1.8`）；关联运行时加载组件：`connect-kit-loader`；二次加载恶意 npm 包（供 `1.1.5` 与 `1.1.6` 下载）：`2e6d5f64604be31`；受波及合法站点：Revoke.cash 等采用 `connect-kit-loader` 的 EVM DApp；恶意家族与漏洞编号：Angel Drainer（MaaS）、`sonatype-2023-4890`；恶意配置文件路径：`connect-kit-1.1.7/package/dist/umd/index.js`；恶意基础设施：`wc_projectId = "0761e7d1b5103f901dbdb7fd033df5b9"`（恶意 WalletConnect 项目实例）、`infura_key = "9aa3d95b3bc440fa88ea12eaa4456161"`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前员工 NPMJS 账号遭会话令牌钓鱼绕过 2FA

* **行为序列与强迫交互**：
  1. 2023 年 12 月 14 日上午，攻击者针对 Ledger 一名已离职前员工发起精细化网络钓鱼攻击（sophisticated phishing attack）。
  2. Ledger 在员工离职时虽已自动撤销其对 GitHub、SSO 服务及所有内外部核心系统的权限，但依赖人工离职清单核销的外部工具 NPMJS 账号权限当时未被移除。
  3. 攻击者未仅针对账号密码，而是直接窃取该前员工的会话令牌（session token）并利用关联 API Key 绕过账号已启用的双因素认证（2FA），成功取得 `@ledgerhq/connect-kit` 在 npmjs.com 上的发布控制权（全程未侵入 Ledger 内网、代码仓库或任何 DApp 服务器）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段钓鱼诱饵的具体话术或邮件内容。

#### 阶段 2：向 npmjs 推送投毒版本并借助 CDN 动态加载扩散

* **行为序列与强迫交互**：
  1. 2023 年 12 月 14 日 09:49 AM、10:44 AM 与 11:37 AM（CET），攻击者先后在 npmjs 发布 `@ledgerhq/connect-kit` 的 `1.1.5`、`1.1.6` 与 `1.1.7` 三个被篡改版本。
  2. `1.1.5` 与 `1.1.6` 版本较为隐蔽，自身未直接内嵌完整抽干逻辑，而是动态下载第二个恶意 npm 包 `2e6d5f64604be31`；`1.1.7` 版本则直接在 `package/dist/umd/index.js` 中内嵌完整的 Angel Drainer 配置与混淆恶意脚本。
  3. 由于众多 EVM DApp（如 Revoke.cash）集成了 `connect-kit-loader`（在 GitHub 上被超过 20,454 个仓库依赖），该加载器会在网页运行时直接从 npmjs CDN 拉取 `@ledgerhq/connect-kit` 最新版本，导致大量真实 DApp 在开发者毫无察觉、未发布新版本的情况下自动向终端访客下发恶意前端脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向终端用户的诱骗文案。

![阶段 2 实景（报告原图）：@ledgerhq/connect-kit 1.1.7 index.js 中植入的抽干配置参数与混淆恶意代码截图](../../../assets/report_screenshots/p3_ff/www-sonatype-com-1747527eb5_6dc24996.png)

#### 阶段 3：合法 DApp 前端叠加伪造钱包连接模态框与交易诱导

* **行为序列与强迫交互**：
  1. 当访客打开集成了受影响组件的合法 DApp（如 Revoke.cash）时，被劫持的脚本在原本正常的网页交互模态框上方强行叠加弹出伪造的「Connect Wallet」连接弹窗（DOM 元素 `drPopup`），完整复刻 WalletConnect、Brave Wallet、Browser Wallet、MetaMask、Trust Wallet、Ledger Live、Safe、Coinbase 等主流钱包入口。
  2. 受害者基于对正规 DApp 域名的信任点击进入连接流程后，恶意脚本通过攻击者控制的恶意 WalletConnect 实例（`0761e7d1b5103f901dbdb7fd033df5b9`）接管会话，先后展示「Loading...」与「Verifying...」状态伪装正常交互，随后弹出「Please approve」提示，并针对用户钱包内不同资产类型定制恶意交易请求：
     - 针对 **ERC20 代币与 NFT**：诱导受害者在钱包中签署 `approval` 与 `permit` 授权消息；
     - 针对 **原生代币（Native tokens）**：诱导受害者签署伪装为 `claim`（领取）的恶意交易（该 `claim` 方法实为直接清扫资金）或普通转账交易。
* **真实诱骗原话 / 界面文案**：

> **【伪造前端连接模态框与诱导签名提示文案（摘自实景弹窗与 `index.js` 配置）】**
> * `"Connect Wallet"`（“连接钱包”——叠加于原 DApp 模态框上方的伪造钱包选择弹窗标题）
> * `"Loading..."`（“加载中……”——`textInitialConnected` 初始连接状态文案）
> * `"Verifying..."`（“验证中……”——`textProgress` 校验进度提示文案）
> * `"Please approve"`（“请批准”——`success` 字段诱导用户点击钱包确认弹窗的文案）
> * `"Try again"`（“请重试”——`failed` 字段在异常或拒绝时催促重试的文案）
> * `"Something unexpected happened, try again later"`（“发生意外情况，请稍后重试”——`notEligible` 与 `addressChanged` 异常兜底提示）
> * `"claim"`（“领取”——诱导原生代币持有者签名的伪装交易方法名）
>
> **【原文转述话术】**
> * `Once the users click through this modal, the malware begins draining funds from the connected wallets.`（一旦用户点击通过该模态框，恶意软件便开始从已连接的钱包中抽干资金。）

![阶段 3 实景（报告原图）：Revoke.cash 前端被劫持后在原弹窗上方叠加弹出的伪造 Connect Wallet 连接模态框](../../../assets/report_screenshots/p3_ff/www-sonatype-com-1747527eb5_60eb14d9.png)

#### 阶段 4：盲签放行后链上清扫资产与 MaaS 自动分账

* **行为序列与强迫交互**：
  1. 受害者在硬件钱包或软件钱包端未核对真实交易对象与方法（盲签）并点击确认后，Angel Drainer 基础设施按需在 EVM 链上部署智能合约并执行事先构造的资产清扫交易，将受害者地址内的 ERC20、NFT 及原生代币直接转移至攻击者钱包。
  2. 在恶意文件存续的数小时内（活跃盗刷窗口不足 2 小时），攻击者已盗走超过 60 万美元加密货币；链上交易记录显示被盗资产按 **85% 归漏洞利用者、15% 归 Angel Drainer** 进行恶意软件即服务（MaaS）自动分账。
  3. 13:45 CET Blockaid 发现异常并告警，Ledger 于 14:18 CET 接到警报并在 40 分钟内推送干净版本 `1.1.8`，同时联动 WalletConnect 禁用恶意项目实例，并于 14:55 CET 协同 Tether 冻结攻击者地址内的 USDT。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **恶意包版本演进与差异化投毒**：
  * `@ledgerhq/connect-kit` 版本 `1.1.5` 与 `1.1.6` 采用两段式加载，从 npm 拉取独立恶意包 `2e6d5f64604be31`；
  * `@ledgerhq/connect-kit` 版本 `1.1.7` 直接在 `package/dist/umd/index.js` 中内嵌完整的 Angel Drainer 配置与载荷代码。
* **`connect-kit-1.1.7/package/dist/umd/index.js` 明文配置与混淆入口（摘自报告实景截图）**：
  ```javascript
  let notEligible = "Something unexpected happened, try again later";
  let swal_notEligibleTitle = "Error";
  let addressChanged = "Something unexpected happened, try again later";
  let swal_addressChangedTitle = "Error";
  let popupElementID = "drPopup";
  let popupCloseButtonID = "popupClose";
  let popupCode = "";
  let messageElement = "messageButton";
  let textInitialConnected = "Loading...";
  let textProgress = "Verifying...";
  let success = "Please approve";
  let failed = "Try again";
  let logIpData = true;
  let logEmptyWallets = false;
  let logDrainingStrategy = true;
  let repeatHighest = true;
  let retry_changenetwork = 3;
  let eth_enabled = true;
  let bsc_enabled = true;
  let arb_enabled = true;
  let polygon_enabled = true;
  let avalanche_enabled = true;
  let optimism_enabled = true;
  let ftm_enabled = true;
  let celo_enabled = true;
  let cronos_enabled = true;
  let base_enabled = true;
  let autoconnect = true;
  let useSweetAlert = true;
  let popupEnabled = true;
  let useDefaultPopup = true;
  let canClosePopup = true;
  let buttonMessagesEnabled = false;
  let twoStep = false;
  let twoStepButtonElement = "startButton";
  let connectElement = "cursor-pointer";
  let infura_key = "9aa3d95b3bc440fa88ea12eaa4456161";
  let wc_projectId = "0761e7d1b5103f901dbdb7fd033df5b9";
  let cfgversion = 680;
  let researchers = [];
  let experimental = {"disable-w3m-featured":true};
  'use strict';(function(t,n){const Mk={t:0xd06,n:0xe41,K:0x18b,u:0x792,k:0x1dec,Y:0x2026,a:0x1b74,S:0x1eb4,U:0x66d,D:'\x41\x6d\x4a\x53',l:0x...
  ```
* **多链覆盖与反排查配置**：上述配置默认开启 Ethereum、BSC、Arbitrum、Polygon、Avalanche、Optimism、Fantom、Celo、Cronos、Base 十条 EVM 链资产抽干，启用 IP 日志（`logIpData = true`）与抽干策略记录（`logDrainingStrategy = true`），跳过空钱包（`logEmptyWallets = false`），并通过 SweetAlert 与自定义覆盖层 `drPopup` 在视觉上压盖原 DApp 的钱包连接窗口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Decrypting the Ledger connect-kit Compromise: A Deep Dive Into the Crypto Drainer Attack - Sonatype](https://www.sonatype.com/blog/decrypting-the-ledger-connect-kit-compromise-a-deep-dive-into-the-crypto-drainer-attack)
  * [Security Incident Report - Ledger](https://www.ledger.com/blog/security-incident-report)
