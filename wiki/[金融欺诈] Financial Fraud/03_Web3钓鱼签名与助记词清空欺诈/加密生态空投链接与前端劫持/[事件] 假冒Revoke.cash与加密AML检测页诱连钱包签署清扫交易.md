# [事件] 假冒Revoke.cash与加密AML检测页诱连钱包签署清扫交易

* **攻击类型**：金融欺诈 / 借安全事件恐慌仿冒授权撤销与风控检测页诱导钱包恶意签名盗币
* **活跃时间与地区**：2026 年 4 月（1 日、18 日、27 日、29 日、30 日五起 DeFi 危机借势波次）及 2026 年 8 月（Malwarebytes 披露仿冒 AML 检测站活动） · 全球 Web3 链上用户 · 2026 年 4 月全行业逾 20 起安全事件累计被盗超 6.29 亿美元，触发 Drainer 团伙对五起高关注度事件（Drift Protocol 2.85 亿美元、KelpDAO 2.92 亿美元、ZetaChain 33.4 万美元、Aftermath Finance 110 万美元、Wasabi Protocol 500 万美元）的实时借势钓鱼
* **涉事软件与样本**：
  * **假冒撤销 / 迁移站点域名（Blockaid 披露）**：`revokes-drift[.]trade`（仿冒 Drift Protocol 撤销页面）、`revoke-kernelsdao[.]com`（仿冒 KelpDAO / KernelDAO 撤销页面）、`revoke-zetachain[.]com`（仿冒 ZetaChain 撤销页面）、`aftermathfi[.]xyz/migrate`（仿冒 Aftermath Finance 迁移页面）、`exploit-wasabi[.]com/migrate`（仿冒 Wasabi Protocol 迁移页面）
  * **假冒 AML 检测站点域名（Malwarebytes 披露）**：`amlbot-clear[.]com`、`audittrust[.]shop`、`bitget-aml[.]com`、`search-aml[.]net`、`swapstoken[.]app`（仿冒 `AMLBot` 或使用 `"AML Check"` 品牌名与高仿界面）
  * **社媒引流载体**：X（原 Twitter）虚假社区回复账号（如截图实证账号 `tuba.sol` / `@tubasolana`、9 个被接管/翻新账号在 6 分钟内协同转发、以及伪装感谢 Blockaid 快速响应或直接冒充协议官方账号的回复贴）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：实时监控安全事件公告并在社媒评论区投放钓鱼链接

* **行为序列与强迫交互**：
  1. **Drift Protocol 案例（2026 年 4 月 1 日）**：Solana 永续合约 DEX Drift Protocol 因安全委员会多签遭治理层攻击被盗约 2.85 亿美元。官方发布事件公告及安全团队呼吁用户撤销授权后数小时内，与 Drainer 关联的 X 账号（如 `@tubasolana`）迅速在合法安全帖及官方动态下方批量回复，推送 `revokes-drift[.]trade`。
  2. **KelpDAO 案例（2026 年 4 月 18 日）**：KelpDAO 的 rsETH 跨链桥因 LayerZero DVN 遭入侵被盗 2.92 亿美元。攻击者当日即注册 `revoke-kernelsdao[.]com`，利用 9 个翻新账号在 6 分钟时间窗口内集中协同转发，并在讨论撤销授权的提问帖（如用户追问 `"where??? where revoke????"`）下贴出假冒链接。
  3. **ZetaChain 案例（2026 年 4 月 27 日）**：ZetaChain 跨链漏洞导致 5 条链上 9 笔交易被盗约 33.4 万美元。安全团队提示在所有 EVM 链撤销授权后，`revoke-zetachain[.]com` 随即出现，钓鱼账号直接回复在 Blockaid 自身的社区安全警报帖下方引流。
  4. **Aftermath Finance（4 月 29 日）与 Wasabi Protocol（4 月 30 日）案例**：Aftermath Finance 被盗约 110 万美元、Wasabi Protocol 被盗约 500 万美元后，假账号直接在官方事件更新贴下回复（甚至先假意感谢 Blockaid 快速响应），分别引导用户访问 `aftermathfi[.]xyz/migrate` 与 `exploit-wasabi[.]com/migrate`。
  5. **假 AML 检测站引流（2026 年 8 月）**：攻击者通过广告、社媒帖子、私信或搜索结果推广高仿 `AMLBot` 或 `"AML Check"` 页面，诱导主动寻求钱包合规自查的谨慎用户访问。
* **真实诱骗原话 / 界面文案**：

> **【X 平台官方动态评论区诱骗回复（Drift Protocol 实景）】**
> * `"Use revokes-drift.trade to revoke your approvals!"`（“使用 revokes-drift.trade 撤销你的授权！”）
>
> **【原文转述话术（Aftermath Finance 与 Wasabi Protocol 案例）】**
> * Aftermath Finance 钓鱼账号在官方帖下声称存在第二个安全漏洞，威胁用户若不立即迁移资产将无法获得赔付（warned of a second vulnerability and threatened that users who did not migrate immediately would not be reimbursed）。
> * Wasabi Protocol 假冒官方账号在真实事件通告下回复，告知用户其资金正处于风险之中，敦促立即通过迁移页面转移仓位。

![阶段 1 实景（报告原图）：Drift Protocol 官方事故更新帖下方出现 @tubasolana 诱导访问 revokes-drift.trade 撤销授权的钓鱼回复](../../../assets/report_screenshots/p3_ff/blockaid-io-8359e1c392_06d6a318.png)

#### 阶段 2：伪造官方撤销/迁移页面与假 AML 扫描进度界面

* **行为序列与强迫交互**：
  1. **危机借势仿冒页**：受害者点击社媒回复链接后，进入与涉事协议或撤销工具外观高度一致的新注册域名（如 `revoke-kernelsdao[.]com` 顶部伪造 `KernelDAO` 导航栏与 `"Launch App"` 按钮，中间放置橙色 `"Revoke Approvals ->"` 操作按钮）。因域名刚注册且无历史记录，传统静态黑名单在黄金恐慌窗口期尚未来得及拦截。
  2. **假 AML 检测站扫描动画**：受害者进入高仿 `AMLBot` 或 `"AML Check"` 站点后，页面引导用户选择币种并点击 `"Check Wallet"`，随后展示逼真的扫描进度条，依次滚动状态文字制造后台深度风控核验假象。
* **真实诱骗原话 / 界面文案**：

> **【假冒撤销站点界面文案（revoke-kernelsdao[.]com 实景）】**
> * `"With user security being our first concern, we recommend all users to temporarily revoke approvals to our contract until we further investigate the recent compromise."`（“将用户安全置于首位，我们建议所有用户暂时撤销对我们合约的授权，直至我们进一步调查近期安全事件。”）
> * 按钮文案：`"Revoke Approvals →"`（“撤销授权 →”）
>
> **【假冒 AML 检测站按钮与扫描进度提示】**
> * 操作按钮：`"Check Wallet"`（“检查钱包”） / `"Retry"`（“重试”）
> * 进度提示：`"Checking wallet history…"`（“正在检查钱包历史记录……”）
> * 进度提示：`"Verifying compliance…"`（“正在验证合规性……”）

![阶段 2 实景（报告原图）：左侧为 X 平台借 KelpDAO 事故诱导点击的回复链，右侧为高仿 KernelDAO 界面并显示撤销授权按钮的 revoke-kernelsdao.com 钓鱼页](../../../assets/report_screenshots/p3_ff/blockaid-io-8359e1c392_572fc43b.png)

#### 阶段 3：以撤销授权、紧急迁移或补缴验证费为名诱导连接钱包并签名

* **行为序列与强迫交互**：
  1. 正规的基础 AML 钱包查询仅需输入公开钱包地址，无需连接钱包或签署任何交易；但假冒 AML 检测站与假撤销/迁移站点均强制要求用户连接浏览器或移动端钱包。
  2. 一旦连接钱包，站点获取受害者的公开地址及链上资产持仓详情，随即针对该地址持有的高价值代币量身构造恶意授权或转账清扫交易，并推送至钱包端等待用户签名确认。
  3. 在部分假 AML 检测站版本中，扫描到中途会故意弹出虚假错误提示，声称钱包需少量充值以“支付验证费用（cover the fee）”才能完成检测；用户点击 `"Retry"` 后，页面再次播放相同动画，最终无论是否完成真实检查均输出虚假的 `"Clean, Low Risk"` 结果并提供报告下载以稳住受害者。
* **真实诱骗原话 / 界面文案**：

> **【假冒 AML 检测站虚假报错与核验结果文案】**
> * 原文转述：扫描中途弹出虚假错误，声称钱包需小额充值以 `"cover the fee"`（“支付手续费/验证费”）方可完成检查。
> * 伪造结论：`"Clean, Low Risk"`（“干净，低风险”）

#### 阶段 4：误签清扫交易与钱包资产瞬时洗劫

* **行为序列与强迫交互**：
  1. 受害者本意是遵循安全建议撤销风险授权、紧急迁移资产或自查钱包合规性，却在钱包弹窗中签署了攻击者构造的恶意授权或资金转移交易。
  2. 交易上链确认后，恶意合约或 Drainer 控制地址立即转走受害者钱包内的代币与资产；由于区块链交易不可逆，损失即时发生。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How Wallet Drainers Use Fake Revoke Sites and Twitter Phishing to Exploit Victims - Blockaid](https://blockaid.io/blog/how-wallet-drainers-use-fake-revoke-sites-and-twitter-phishing-to-exploit-victims)
  * [Scammers are using fake crypto AML checkers to drain your wallet - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/08/scammers-are-using-fake-crypto-aml-checkers-to-drain-your-wallet)
