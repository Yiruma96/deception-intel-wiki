# [事件] 欧美假冒Coinbase与Ledger泄露告警诱导导入预生成助记词盗币案

* **攻击类型**：密码框诱导 / 假冒交易所与硬件钱包客服诱导导入预生成助记词或泄露 Secret Recovery Phrase 盗币（Tailor-Made Social Engineering / Pre-Generated Seed Phrase & Pre-Seed Device Scam）
* **活跃时间与地区**：2024 年 12 月 – 2026 年 8 月（Coinbase 密集攻击高发于 2024 年 12 月至 2025 年 5 月，Coinbase 于 2025-05-15 官方披露、慢雾于 2025-05-21 发布剖析；Ledger 官方持续跟踪更新至 2026-08-28） · 主要针对美国等欧美地区及全球加密资产持有者 · 定量指标：链上侦探 ZachXBT 与慢雾披露 2024 年 12 月至 2025 年 1 月仅两个月 Coinbase 用户即被盗超 $6,500 万、2025 年 5 月 7 日前单周再被盗超 $4,500 万，估算此类社工诈骗每年从 Coinbase 用户窃取约 $3 亿（含未公开工单与报警的实际损失更高），部分 BTC 地址单次即劫获数百枚 BTC（单笔价值数百万美元）；Coinbase 披露海外外包内鬼窃取了不足月活交易用户 1% 的客户资料并索要 $2,000 万封口赎金（Coinbase 拒付并设立等额 $2,000 万悬赏基金）
* **涉事软件与样本**：伪装品牌与官方产品包括 Coinbase、Coinbase Wallet（自托管钱包）、Ledger（Ledger Wallet，原名 Ledger Live）、Coincover 及冒充美国/当地执法机构；攻击工具链（@NanoBaiter 披露）包括 FreePBX 与 Bitrix24（PBX 来电改号外呼系统）、Telegram 钓鱼群发机器人 `@spoofmailer_bot`、SMS 群发工具及 ChatGPT（用于切分泄露手机号与生成 TXT 名单）；暗网/Telegram 泄露数据包标签包括 `"5k COINBASE US2"`、`"100K_USA-gemini_sample"`；钓鱼载体包括冒充 Coinbase 短号 `53437`（引导回拨 `+1 ... 375`）、克隆 Coinbase 网页与重定向绕过邮件过滤的仿冒域名、假冒 Ledger Wallet 网站/应用、带假二维码的实体钓鱼信件（Physical Mail Phishing）、预填 24 词的恢复记录卡（Recovery Sheet Scam）与预置助记词硬件设备（Pre-Seed device Scam）、TON 网络带恶意备注链接的交易及恶意 NFT 空投；洗钱与跨链通道（慢雾 MistTrack 披露）包括 Uniswap、THORChain、Chainflip、Defiway Bridge（兑换为 DAI/USDT 后分散或流向中心化交易所）（无本地恶意安装包样本或 SHA-256 哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：收买外包内鬼与暗网采购 PII，多渠道精准触达告警

* **行为序列与强迫交互**：
  1. 犯罪团伙（ZachXBT 归因主要为 "Com" 社区低阶脚本攻击者与位于印度的有组织网络犯罪团伙）以现金贿赂海外外包客服代理，滥用客服支持系统权限窃取 Coinbase 不足 1% 月活跃交易用户的资料（含姓名、住址、电话、邮箱、掩码后四位 SSN、掩码银行账号及银行标识符、驾照/护照等政府证件照片、账户余额快照、交易历史及有限的企业内部培训文档与沟通记录；未涉及密码、私钥、2FA 码及冷热钱包访问权限）。
  2. 攻击者同时从 Telegram 群组或暗网市场购买诸如 `"5k COINBASE US2"`、`"100K_USA-gemini_sample"` 等数据样本，利用 ChatGPT 处理泄露数据、切分手机号码并生成 TXT 文本。
  3. 借助 FreePBX、Bitrix24 伪造官方来电号码发起定向语音外呼，配合 `@spoofmailer_bot` 发送伪造官方邮件及短信群发工具投递短号预警短信（如发件号 `53437`），报出受害者真实个人信息以建立“官方身份”可信度。在针对 Ledger 用户的连环电话变体中，假冒警察甚至使用真实警局电话号码来电，谎称受害者身份被盗且有人正试图通过 Ledger Recover 入侵账户，随后由假冒 Coincover 或 Ledger 员工接手跟进。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Coinbase 提现确认短信（发件号 53437，报告实图原话）】**
> * `"A withdrawal request on your Coinbase account requires your confirmation. If you did NOT request this, contact us immediately at +1 [masked] 375"`（您的 Coinbase 账户发起了一笔提现请求，需要您的确认。如果您并未发起此请求，请立即致电 +1 [已打码] 375 联系我们。）
>
> **【常用短信与邮件告警诱骗短语（@NanoBaiter 与慢雾披露）】**
> * `"withdrawal request received"`（已收到提现请求）
> * `"password changed"`（密码已更改）
> * `"unusual login detected"`（检测到异常登录）
> * `"unauthorized access"`（未授权访问）
> * `"suspicious withdrawals"`（可疑提现操作）
>
> **【原文转述话术（Ledger 冒充警方与 Coincover 连环外呼）】**
> * 假冒警官使用真实警局电话号码致电受害者，声称其身份已被窃取且有人正试图通过 Ledger Recover 访问其账户，随后告知会有一名 Coincover 员工跟进联系；紧接着假冒 Coincover 代理来电，宣称正在帮助保护其账户并指示立即将资金转移。

![阶段 1 实景（报告原图）：冒充 Coinbase 官方短号 53437 发送的虚假提现确认短信截图](../../../assets/report_screenshots/p2_cred/slowmist-medium-com-6cf9ead8bd_768fcaa4.png)

#### 阶段 2：制造账户入侵与强制迁移恐慌，诱导访问克隆页或安装指定钱包

* **行为序列与强迫交互**：
  1. 假冒客服在通话与跟进邮件/短信中向受害者发送伪造工单编号（fake ticket numbers）、“账户恢复说明（account recovery instructions）”以及所谓“恢复链接（recovery links）”，部分链接通过重定向技巧绕过常规邮件安全检测，导向高度仿冒的 Coinbase 克隆网站或仿冒域名。
  2. 攻击者以“账户已被入侵、必须立即转移资产至安全钱包”为由制造极度紧迫感，或群发钓鱼邮件捏造“Coinbase 因集体诉讼和解正将所有用户迁移至自托管钱包”，并设定 `"April 1"`（4 月 1 日）等虚假截止期限施压。
  3. 针对硬件钱包用户，Ledger 披露了多条平行引流分支：发送附带虚假二维码或链接的实体纸质信件（Physical Mail Phishing Scam）要求紧急验证账户；诱导下载假冒 Ledger Wallet（原 Ledger Live）应用或访问仿冒网站；向客户邮寄预填 24 词助记词的伪造恢复记录卡（Recovery Sheet Scam）或在二手设备盒中替换预填记录卡；或在用户充值 TON 后发送附带钓鱼网站链接的交易备注及未知空投 NFT 诱导扫码/点击。
* **真实诱骗原话 / 界面文案**：

> **【虚假官方迁移通告与安全引导短语】**
> * `"migrating all users to self-custody wallets"`（将所有用户迁移至自托管钱包，并催促在 `"April 1"` 前完成操作）
> * `"protect their funds"`（保护资金） / `"secure wallet"`（安全钱包） / `"official new wallet"`（官方新钱包） / `"security verification"`（安全验证） / `"account recovery instructions"`（账户恢复说明）
>
> **【原文转述话术（Ledger 实体信件与预置设备说辞）】**
> * 假冒 Ledger 的实体信件以紧迫语气声称收件人必须扫描随信附带的二维码或访问链接以“验证账户”或提交 24 词助记词；预置助记词设备诈骗（Pre-Seed device Scam）则在包装内附带已写好 24 词 Secret Recovery Phrase 的卡片，声称设备“已准备就绪可直接使用（ready to use）”。

#### 阶段 3：诱导导入“预生成助记词”或套取原有 24 词助记词，引导资产划转

* **行为序列与强迫交互**：
  1. 在针对 Coinbase 用户的典型四步手法中，假冒客服并不直接索要用户原有的私钥或密码，而是全程电话指导受害者下载并安装自托管钱包 Coinbase Wallet，引导其执行从托管型 Coinbase 账户向自托管钱包的资产迁移流程。
  2. 随后，攻击者直接向受害者提供一组**由攻击者预先生成并掌控私钥的助记词**，诱骗受害者将该组助记词作为“官方新安全钱包”导入 Coinbase Wallet。
  3. 在 Ledger 相关变体中，假冒网页、伪造 Ledger Wallet 客户端或实体信件/卡片则直接诱使受害者在表单中输入自己原有的 24 词 Secret Recovery Phrase，或者诱导用户直接启用随预置设备/伪造恢复卡附带的既定 24 词助记词。
  4. 受害者在恐慌情绪以及对“已掌握自己姓名、住址与余额的官方客服”的错误信任下，主动将交易所账户内的 BTC、ETH 等大额加密资产全额转入该“官方安全钱包”地址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字对话脚本（仅记载假客服直接提供预生成助记词并诱骗用户将其作为“官方新钱包”导入，或诱导其在假界面输入 24 词 Secret Recovery Phrase 并完成资产划转）。

#### 阶段 4：资产入袋瞬时清空与跨链混币洗钱

* **行为序列与强迫交互**：
  1. 由于受害者导入的是攻击者预先生成的助记词（或已泄露原有 24 词助记词），攻击者实质上完全掌控该钱包私钥；受害者转账一经上链确认，攻击者立即将地址内全部资产转走（慢雾 MistTrack 分析发现主要目标为 BTC 与 ETH，部分涉案 BTC 地址单笔即收到数百枚 BTC，价值数百万美元）。
  2. 攻击者随后展开高熟练度的跨链与去中心化洗钱：将 ETH 类资产通过 Uniswap 兑换为 DAI 或 USDT 稳定币，分散至多个新地址并部分转入中心化交易所；将 BTC 通过 THORChain、Chainflip 或 Defiway Bridge 跨链桥接至以太坊网络后再兑换为 DAI 或 USDT 以逃避追踪，部分持仓 DAI/USDT 地址长期保持休眠等待后续套现。
  3. 在部分案件中，攻击者还向 Coinbase 发起 $2,000 万勒索以图掩盖外包客服泄密事件，但遭 Coinbase 公开拒绝并转而设立 $2,000 万悬赏基金及配合美国司法部（DOJ）与国际执法机构追责。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为链上即时划转、跨链桥接洗钱及对平台方的勒索活动）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist 慢雾: Social Engineering Scams Target Coinbase Users (2025-05-21)](https://slowmist.medium.com/customer-support-in-the-dark-forest-social-engineering-scams-target-coinbase-users-53e29888c439)
  * [Coinbase Official Blog: Protecting Our Customers — Standing Up to Extortionists (2025-05-15)](https://www.coinbase.com/en-gb/blog/protecting-our-customers-standing-up-to-extortionists)
  * [Ledger Support: Scams Targeting Crypto Holders (2026-08-28)](https://support.ledger.com/article/scams-targeting-crypto-holders)
