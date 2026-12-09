# [事件] X假警报引流高仿Revoke.cash授权撤销网页反诱导签署盗币Drainer

* **攻击类型**：安全危机借势钓鱼与假授权撤销/迁移诱签 Drainer（Post-Exploit Panic Phishing / Fake Revoke & Migration Wallet Drainer）——利用 DeFi 协议发生重大被盗后的社区恐慌窗口，在 X 官方安全通告评论区伪装社区热心用户或官方账号，引流至数小时内上线的高仿授权撤销（Revoke）或资产迁移（Migrate）网页，诱导急于避险的用户连接钱包并反向签署清空资产的 Drainer 交易。
* **活跃时间与地区**：2026 年 4 月（4 月 1 日至 4 月 30 日集中追踪到 5 起独立事件借势活动）· 全球 Web3 用户（覆盖 Solana、EVM 多链、Ethereum、Base、Sui 生态）。
  * **披露定量指标**：2026 年 4 月为有记录以来加密货币盗窃最严重的月份，单月超过 20 起安全事件共被盗逾 **6.29 亿美元**，其中涉及的 5 起重大被盗事件包括：KelpDAO 被盗 **2.92 亿美元**、Drift Protocol 被盗约 **2.85 亿美元**、Wasabi Protocol 被盗约 **500 万美元**、Aftermath Finance 被盗约 **110 万美元**、ZetaChain 被盗约 **33.4 万美元**（5 条链 9 笔交易）；针对该 5 起事件，多组彼此独立、使用不同 Drainer 套件与基础设施的钓鱼团伙均在事件公开后数小时内同步上线了仿冒撤销/迁移钓鱼活动。
* **涉事软件与样本**：
  * **5 起借势事件与对应涉诈域名 / 社交账号**：
    1. **Drift Protocol 案（2026 年 4 月 1 日被盗约 $285M）**：仿冒域名 `revokes-drift[.]trade`；X 评论区涉诈蓝标账号 `tuba.sol (@tubasolana)`。
    2. **KelpDAO / KernelDAO 案（2026 年 4 月 18 日被盗 $292M）**：同日注册高仿域名 `revoke-kernelsdao[.]com`；6 分钟内出现 9 个被盗用/复用账号协同转发推流；X 双簧引流账号 `tuba.sol (@tubasolana)`、`zzzz (@emirakar1711)` 及仿冒 `"KelpDAO Official: Twitter | Linktree"` 跳转卡片。
    3. **ZetaChain 案（2026 年 4 月 27 日被盗约 $334K）**：仿冒域名 `revoke-zetachain[.]com`（直接回复在 Blockaid 官方社区安全预警帖下）。
    4. **Aftermath Finance 案（2026 年 4 月 29 日被盗约 $1.1M）**：仿冒路径 `aftermathfi[.]xyz/migrate`（假账号回复在 Aftermath 官方恢复帖下，其中一条刻意发帖感谢 Blockaid 快速响应以借用公信力）。
    5. **Wasabi Protocol 案（2026 年 4 月 30 日被盗约 $5M）**：仿冒路径 `exploit-wasabi[.]com/migrate`（高仿 Wasabi 官方 X 账号直接回复在真实公告评论区）。
  * **恶意组件与生态**：不同团伙运营的多套 JavaScript Drainer 套件与链上地址集群，依托零历史新注册域名绕过传统静态黑名单；支持实时扫描拦截的整合钱包包括 MetaMask、Coinbase、Rainbow、Ledger、Zerion（通过 Blockaid dApp Scanning 与 Address Scanning）。
  * **样本哈希**：无已挂载本地二进制样本。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：实时盯梢 DeFi 危机并在 X 事故公告回复区精准投毒（接触与引流）

* **行为序列与强迫交互**：
  1. 每当大型 DeFi 协议遭遇黑客攻击、安全团队公开提醒用户尽快“撤销授权（revoke approvals）”或“迁移资产（migrate assets）”时，多个互不隶属的 Drainer 团伙实时监控信息流，在事件公开后数小时内抢注将受灾协议名称与 `revoke`、`claim`、`migrate` 组合的高仿域名。
  2. 攻击者极少仅凭空等待用户搜索，而是直接涌入协议官方或安全机构（如 Blockaid）在 X 平台发布的事故通告评论区下方精准引流，混合采用“蓝标账号直接指路”“多账号自问自答双簧”与“高仿官方账号恐吓”三种话术模板：
     * **Drift Protocol 案（4 月 5 日更新帖下）**：在 `@DriftProtocol` 发布 `"Drift Protocol — Incident Background Update"`（浏览量达 640 万）的回复区中，认证蓝标账号 `tuba.sol (@tubasolana)` 直接留言引导用户访问 `revokes-drift.trade` 撤销授权。
     * **KelpDAO / KernelDAO 案（4 月 18 日—20 日）**：Drainer 团伙在社区恐慌最高峰的 6 分钟窗口内，操纵复用账号发起 9 次协同转发；4 月 20 日，账号 `tuba.sol (@tubasolana)` 先发帖询问是否需要撤销授权，账号 `zzzz (@emirakar1711)` 紧接着追问撤销入口，随后 `tuba.sol` 在回复中放出伪装成 `"KelpDAO Official: Twitter | Linktree"` 的钓鱼跳转卡片，指向 `revoke-kernelsdao[.]com`。
     * **ZetaChain 案（4 月 27 日）**：攻击者直接将 `revoke-zetachain[.]com` 链接回复在 Blockaid 官方发布的社区警报评论区，伪装成协助受害用户落实安全建议的入口。
     * **Aftermath Finance 案（4 月 29 日）**：假账号直接潜伏在 Aftermath 官方恢复通报回复区，其中一条还专门发文“感谢 Blockaid 的快速响应”以建立可信度，随后诱导用户前往 `aftermathfi[.]xyz/migrate`，并威胁不立即迁移将无法获得赔付。
     * **Wasabi Protocol 案（4 月 30 日）**：假冒 Wasabi 官方的 X 账号直接回复在真实事件通告下，借用官方帖文的背书效果向恐慌用户推送 `exploit-wasabi[.]com/migrate`。
* **真实诱骗原话 / 界面文案**：

> **【Drift Protocol 案 X 评论区诱导原话（`tuba.sol @tubasolana`）】**
> * `"Use 🔗 revokes-drift.trade to revoke your approvals!"`（“使用 revokes-drift.trade 撤销你的授权！”）
>
> **【KelpDAO 案 X 评论区双簧引流原话（`@tubasolana` 与 `@emirakar1711`）】**
> * `"we need to revoke yeh?"`（“我们需要撤销授权对吧？”）
> * `"where??? where revoke????"`（“哪里？？？在哪里撤销？？？？”）
> * `"KelpDAO Official: Twitter | Linktree"`（仿冒官方 Linktree 跳转卡片标题）
>
> **【原文转述话术（Aftermath Finance & Wasabi Protocol 案）】**
> * （Aftermath Finance 案）假账号在官方恢复帖下警告存在“第二个漏洞”，威胁称不立即通过 `aftermathfi[.]xyz/migrate` 迁移资产的用户将不会获得赔付。
> * （Wasabi Protocol 案）假冒 Wasabi 的账号向用户宣称其资金正面临风险，敦促立即通过 `exploit-wasabi[.]com/migrate` 迁移仓位。

![阶段 1 实景（报告原图）：X 平台 @DriftProtocol 官方事故更新帖下方出现蓝标账号引导访问 revokes-drift.trade 的钓鱼回复](../../../assets/report_screenshots/p3_ff/blockaid-io-8359e1c392_06d6a318.png)

#### 阶段 2：零历史高仿撤销/迁移网页承接恐慌流量（诱导进入）

* **行为序列与强迫交互**：
  1. 试图遵循“安全最佳实践”快速避险的用户点击 X 评论区链接后，进入视觉上与目标协议官网或 `Revoke.cash` 高度一致的高仿网页。例如 `https://revoke-kernelsdao.com` 网页完整复刻了 `KernelDAO` 的标志、顶部导航栏（`Products`、`Governance`、`Blogs`、`Ecosystem`、`More`）及右上角 `Launch App` 按钮。
  2. 由于这些域名均在数小时前新近注册且毫无历史举报记录，依赖静态黑名单的传统安全工具在攻击爆发窗口期无法拦截，网页继续以“保障用户资产安全、配合漏洞调查需暂时撤销合约授权”的温和官方口吻促使受害人点击主操作按钮。
* **真实诱骗原话 / 界面文案**：

> **【高仿 KernelDAO 假撤销授权网页界面文案（`https://revoke-kernelsdao.com`）】**
> * `"With user security being our first concern, we recommend all users to temporarily revoke approvals to our contract until we further investigate the recent compromise."`（“用户安全是我们首要关切，在进一步调查近期安全事件期间，我们建议所有用户暂时撤销对我们合约的授权。”）
> * `"Revoke Approvals →"`（页面中心橙色诱导按钮：“撤销授权 →”）
> * `"Launch App"`（右上角导航栏按钮：“启动应用”）

![阶段 2 实景（报告原图）：KelpDAO 事故帖 X 评论区双簧引流（左）与高仿 KernelDAO 官方撤销授权界面 revoke-kernelsdao.com（右）](../../../assets/report_screenshots/p3_ff/blockaid-io-8359e1c392_572fc43b.png)

#### 阶段 3：连接钱包后后台加载 Drainer 套件弹出恶意转移签名（端内强迫交互与反签诱导）

* **行为序列与强迫交互**：
  1. 受害人按照高仿网页指引连接自己的 Web3 钱包，并怀着“撤销危险合约授权”或“安全迁移仓位”的预期点击 `"Revoke Approvals →"` 按钮。
  2. 网页内嵌的 JavaScript Drainer 套件并未发起真实的权限撤销或安全迁移操作，而是暗中构造出将受害人代币授权或资产所有权转移给 Drainer 地址集群的恶意交易请求，并在钱包插件或移动端唤起签名确认弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段钱包签名弹窗内部具体的文本提示内容（前端页面仍以“撤销授权/资产迁移”引导用户确认签名）。

#### 阶段 4：受害人误签交出权限与全钱包资产被清空（窃密与收割）

* **行为序列与强迫交互**：
  1. 受害人在危机紧迫感与高仿官方叙事的双重麻痹下完成签名确认，相当于亲手签署交易将钱包内资产与权限全部交予 Drainer 团伙控制，导致钱包资金被迅速扫空。
  2. 事后 Blockaid 通过连续分析 DNS 记录、证书透明度（Certificate Transparency）日志与网页实时代码爬虫（dApp Scanning），并结合链上地址历史、集群关联与代币授权行为模式（Address Scanning），在 Drift、KelpDAO 与 ZetaChain 仿冒站点上线数分钟至数小时内将其标记，在接入防护的钱包中于连接或签名前弹出实时风险警告并拦截交易。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Blockaid: Fake Revoke Sites & Twitter Phishing Exploits](https://blockaid.io/blog/how-wallet-drainers-use-fake-revoke-sites-and-twitter-phishing-to-exploit-victims)
