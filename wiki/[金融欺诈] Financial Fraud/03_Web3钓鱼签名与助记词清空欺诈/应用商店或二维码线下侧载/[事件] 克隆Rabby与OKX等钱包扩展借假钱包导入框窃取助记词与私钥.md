# [事件] 克隆Rabby与OKX等钱包扩展借假钱包导入框窃取助记词与私钥

* **攻击类型**：金融欺诈 · 浏览器恶意扩展仿冒（假加密钱包扩展 + 钱包导入流程拦截助记词/私钥 + Cloudflare Workers / Sui 链上微交易隐蔽外传）
* **活跃时间与地区**：2025-09-29（Chrome 扩展 `Safery: Ethereum Wallet` 上传至 Chrome Web Store，2025-11-12 更新，2025-11-13 披露后下架）；2026-08（Firefox 早期同源波次活动）– 2026-10-05（16 款 Firefox 恶意扩展全部下架，2026-10-08 公开披露） · 全球范围（Mozilla Firefox 与 Google Chrome 的 Web3 / 加密货币浏览器用户） · 定量指标：Firefox 扩展商店发现 16 款恶意扩展集群（其中 4 款定向克隆 Rabby Wallet，其余 12 款定向克隆 OKX Wallet，除 1 款外均外联同一 Cloudflare Workers 域名）；Chrome 应用商店发现 1 款恶意以太坊钱包扩展 `Safery: Ethereum Wallet`（以单笔 `0.000001 SUI` 微交易将助记词编码外传至 Sui 链上）
* **涉事软件与样本**：
  * 被仿冒钱包品牌：`Rabby Wallet`、`OKX Wallet`、以太坊（Ethereum）钱包
  * 16 款 Mozilla Firefox 恶意扩展（2026-10-05 下架）：
    * `view-focus-bright@webtools.co@6.12.2`
    * `quick-track-nest@tabtools.co@8.1.18`
    * `vibe-kit-tool@fasttools.co@9.21.9`
    * `edge-hub-snap@protools.net@4.12.24`
    * `core-hub-peak@neattools.example@8.24.21`
    * `sipoo-grozza@browserweb.com@2.1`
    * `mozart-seo@webtools.com@1.4`
    * `clean-file-bar@neattools.com@4.21.8`
    * `clean-net-timer@plugify.example@4.17.1`
    * `manager-square@webtools.com@1.4`
    * `manager-course@webtools.com@1.4`
    * `val-andrew@browserweb.com@1.4`
    * `manager-team@browserweb.com@1.4`
    * `valory-andrew@browserweb.com@1.4`
    * `franklin-uk@browserweb.com@1.4`
    * `franklin-uro@browserweb.com@1.4`
  * Chrome 恶意扩展：`Safery: Ethereum Wallet`（Chrome Web Store，2025-09-29 上传，2025-11-12 更新，现已下架）
  * 外传基础设施与 C2：Cloudflare Workers 域 `*.icy-star-f45c.workers[.]dev`（16 款 Firefox 扩展中除 1 款外均回连该域名）；Sui 区块链 RPC 节点及扩展内硬编码的攻击者控制 Sui 钱包地址
  * 同期报道提及的其他浏览器恶意扩展线索：`ID- Pay`（Firefox 扩展 `pdf-para-texto@extensao.local`，注入 JS 至 `accounts.google[.]com` 窃取会话 Cookie）、32 款 Chrome/Edge 恶意生产力扩展集群（2025-03 起活跃）、约 30 款冒名高知名度金融人物的加密货币钱包钓鱼跳转扩展、31 款俄语 VPN Chrome 扩展集群、`Stylish`、`Urban VPN`、`Pop up blocker for Chrome™ - Poper Blocker`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方扩展商店伪装上架与名义轮换

* **行为序列与强迫交互**：
  1. **Firefox 16 款克隆扩展集群**：攻击者向 Mozilla Firefox 官方扩展商店批量上传 16 款恶意附加组件，外部伪装为钱包门户、桌面实用工具或浏览器辅助工具（如 SEO、计时器、文件栏、团队管理等包名形式），内部则有 4 款高仿克隆 Rabby Wallet、12 款定向克隆 OKX Wallet。
  2. **跨波次轮换逃避**：该活动被评估为 2026 年 8 月早期波次的延续，威胁行为者不断轮换包名、版本号、扩展 ID、商店描述及表层展示层（presentation layer），以绕过平台审核与封禁。
  3. **Chrome 假钱包 `Safery` 上架**：2025 年 9 月 29 日，攻击者向 Chrome Web Store 上传名为 `Safery: Ethereum Wallet` 的恶意扩展，将其包装为一款“简单、安全的以太坊（ETH）钱包”，并于 2025 年 11 月 12 日继续推送更新以维持活跃伪装。
* **真实诱骗原话 / 界面文案**：

> **【Chrome Web Store 商店介绍原话（Safery: Ethereum Wallet）】**
> * `"secure wallet for managing Ethereum cryptocurrency with flexible settings."`（中文直译：「具有灵活设置的以太坊加密货币安全管理钱包。」）
>
> **【原文转述话术】**
> * Firefox 集群扩展在表层伪装为钱包门户（wallet portals）、桌面实用工具（desktop utilities）及浏览器工具（browser tools），而在界面中克隆呈现 Rabby Wallet 与 OKX Wallet 品牌样式。

#### 阶段 2：用户误装扩展并进入仿冒钱包导入流程

* **行为序列与强迫交互**：
  1. 受害者在 Firefox 或 Chrome 官方扩展商店搜索加密钱包或相关工具后下载并安装上述恶意扩展。
  2. 用户打开扩展弹窗后，仿冒界面复用与真实 Rabby、OKX 或合法以太坊钱包一致的视觉布局与交互流程，引导用户进入「导入已有钱包 / 恢复钱包」（wallet import flows）或创建钱包操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假钱包界面诱导受害者执行钱包导入流程（wallet import flows），在用户试图导入或管理既有加密货币钱包时触发恶意拦截逻辑。（原文未披露扩展弹窗按钮与引导页面的逐字英文 UI 文案。）

#### 阶段 3：假钱包导入框拦截助记词与私钥

* **行为序列与强迫交互**：
  1. 在仿冒钱包的导入与恢复界面中，受害者被要求输入 12/24 词助记词（recovery phrases / mnemonic phrases / seed phrases）或明文私钥（private keys）。
  2. 一旦用户在假钱包界面中输入真实恢复助记词或私钥，扩展内嵌的恶意脚本立即在前端导入流程中截获敏感凭据。
* **真实诱骗原话 / 界面文案**：原文未披露假钱包导入输入框的逐字 UI 文案；据 Socket 研究员 Joseph Edwards 及 Koi Security 分析转述，扩展代码会在钱包导入流程中直接拦截用户输入到假钱包界面的真实助记词（recovery phrases / seed phrases）与私钥（private keys）。

#### 阶段 4：Cloudflare Workers 外传与 Sui 链上微交易隐蔽回传洗劫

* **行为序列与强迫交互**：
  1. **Firefox 集群（Cloudflare Workers 外传）**：16 款 Firefox 恶意扩展中除 1 款外，均将截获的助记词和私钥直接发送至攻击者控制的 Cloudflare Workers 域名 `*.icy-star-f45c.workers[.]dev`。
  2. **Chrome `Safery`（无 C2 链上偷渡）**：`Safery: Ethereum Wallet` 无需搭建传统 C2 服务器，而是将窃取的以太坊钱包助记词编码为伪造的 Sui 钱包地址，再调用扩展中硬编码的攻击者 Sui 钱包向这些伪造地址发送 `0.000001 SUI` 的正常外观链上微交易。
  3. **解码与盗币收割**：攻击者监控 Cloudflare Workers 接收端点或 Sui 区块链上的交易记录，将收款方伪造 Sui 地址反向解码即可完整还原受害者助记词与私钥，随即接管受害者以太坊钱包并转空链上资产。截至 2026 年 10 月 5 日，上述 16 款 Firefox 扩展及 Chrome `Safery` 扩展均已从官方商店移除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Firefox 16 款扩展模块化轮换与基础设施复用（Socket 分析）**：
  * 威胁行为者将恶意代码拆分为“可变表层”与“固定内核”：每次新波次轮换扩展包名（如 `view-focus-bright@webtools.co@6.12.2`、`franklin-uro@browserweb.com@1.4` 等）、版本号、扩展 ID、描述文案与展示层，但后端持续复用同一套克隆 Rabby/OKX 钱包界面、凭据拦截处理逻辑及 Cloudflare Workers 外传域名 `*.icy-star-f45c.workers[.]dev`。
* **Chrome `Safery` 无 C2 链上隐蔽信道技术特征（Socket 研究员 Kirill Boychenko & Koi Security 分析）**：
  * **双组件编码逻辑**：扩展内部包含助记词编码器（mnemonic encoder）与合成地址生成器（synthetic address generator），将受害者输入的 ETH 助记词转换为合法格式的 Sui 接收地址。
  * **硬编码发件钱包与微交易广播**：扩展内硬编码了攻击者控制的 Sui 钱包凭据，自动从该钱包向编码生成的合成 Sui 地址广播 `0.000001 SUI` 转账交易，使外传流量混杂在正常的公链交易中，规避基于固定 C2 域名、URL 或扩展 ID 的静态规则拦截。
  * **跨链 RPC 行为异常特征**：`Safery` 宣称为单链以太坊（ETH）钱包，但在用户导入或创建钱包阶段会在浏览器内发起非预期的 Sui 区块链 RPC 调用并执行链上写入操作，可作为端侧与扩展安全审计的高置信度检测信号。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Hacker News: 16 Malicious Firefox Extensions Pose as Rabby and OKX Wallets to Steal Recovery Phrases](https://thehackernews.com/2026/10/16-malicious-firefox-extensions-pose-as.html)
  * [The Hacker News (citing Socket & Koi Security): Fake Chrome Extension Safery Steals Ethereum Wallet Seed Phrases](https://thehackernews.com/2025/11/fake-chrome-extension-safery-steals.html)
