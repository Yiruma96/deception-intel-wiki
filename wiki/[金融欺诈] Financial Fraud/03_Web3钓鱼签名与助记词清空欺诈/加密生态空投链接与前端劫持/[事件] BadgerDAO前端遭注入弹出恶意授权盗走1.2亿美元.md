# [事件] BadgerDAO前端遭注入弹出恶意授权盗走1.2亿美元

* **攻击类型**：金融欺诈 · Web3 前端供应链注入与钱包授权交互欺骗（Cloudflare API 密钥失窃导致官网前端注入恶意 JavaScript，利用 `approve` 与 `increaseAllowance` 诱导签署无限额 ERC-20 授权）
* **活跃时间与地区**：2021 年 11 月某时静默植入恶意脚本；2021 年 11 月 20 日获取首笔恶意授权；2021 年 12 月 1 日 19:57 捕获关键大户授权，约 6 小时后于 2021 年 12 月 2 日集中转走资产 · 全球以太坊 DeFi 用户 · 累计约 500 个钱包误签无限额授权，被盗约 1.2 亿美元（USD 120,000,000+）ERC-20 代币；其中单名疑似关联 Celsius 的受害钱包损失约 5,000 万美元（USD 50,000,000，另有媒体报道为 USD 54,000,000）
* **涉事软件与样本**：
  * **受攻破协议与前端**：`BadgerDAO`（`badger.com` 官方 Web3 应用前端，依赖 Cloudflare 自定义路由）
  * **涉事钱包与网关**：`MetaMask` 浏览器扩展钱包及 `WalletConnect` 等 Web3 桥接网关
  * **涉事合约方法**：ERC-20 `approve`、`increaseAllowance`、`transferFrom`
  * **披露链上交易与关联地址**：
    * 早期使用 `approve` 的链上授权交易：`0x9a900fbe6136a44bbfd43de9c18947977990acee5fb41e7d9a76562aed960a51`
    * 后期改用 `increaseAllowance` 的链上授权交易：`0x5e4c7966b0eaddaf63f1c89fc1c4c84812905ea79c6bee9d2ada2d2e5afe1f34`
    * Zengo 报告中标注的受害资金提取关联档案地址：`0x53461e4fddcc1385f1256ae24ce3505be664f249`
    * Zengo 恶意脚本分析复现仓库：`https://github.com/Zengo-X/badger_dao_script_analysis`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Cloudflare 凭据失窃与官网前端自定义路由投毒

* **行为序列与强迫交互**：
  1. 攻击者并未攻击 BadgerDAO 的底层以太坊智能合约或发起闪电贷漏洞利用，而是获取了 BadgerDAO Cloudflare 账户的泄露/被盗 API 密钥。
  2. 根据 BadgerDAO 事后复盘与 Halborn 分析，攻击者利用 Cloudflare 权限向协议官网的自定义路由（custom routes）中静默注入恶意 JavaScript 脚本（部署于 2021 年 11 月）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：正常 DeFi 交互上下文中劫持并插入无限额授权交易

* **行为序列与强迫交互**：
  1. 受害者访问真实官方域名下的 BadgerDAO 应用页面，尝试执行正常的 DeFi 存取款交互（如存入代币以获取收益）。
  2. 由于 Web3 行业普遍存在为节省 Gas 费用而请求“无限额代币授权（unbounded token request）”的惯例，用户习惯于在可信 DApp 页面操作时批准较高额度授权。
  3. 当用户在页面触发交易时，被注入的恶意脚本介入流程，构造额外交易请求并经由 WalletConnect 或浏览器钱包扩展推送至用户端，而授权对象（Spender）被暗中替换为攻击者控制的地址，而非 BadgerDAO 智能合约。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（恶意前端交易构造伪装）】**
> * 恶意注入脚本在受害者于真实 BadgerDAO 界面发起正常交互时，向钱包推送额外的无限额 ERC-20 代币支出授权请求，伪装成当前协议操作流程中的必要步骤。

#### 阶段 3：利用钱包界面提示差异诱导盲签确认（`approve` 切换为 `increaseAllowance`）

* **行为序列与强迫交互**：
  1. 在攻击初期（如 2021 年 11 月 20 日获取首笔授权前后），恶意脚本构造的是标准的 `approve` 交易；MetaMask 在展示该类交易时会醒目渲染 `"Approve"` 字样并标明属于 ERC-20 代币交易，以强烈的风险视觉提示提醒用户谨慎核验。
  2. 为提升诱导成功率，攻击者随后主动修改前端注入脚本，将构造的交易方法从 `approve` 切换为功能等效但用户极少认知的 `increaseAllowance`。
  3. 根据 Zengo 在测试环境中对 MetaMask 的实测复现，当钱包展示 `increaseAllowance` 请求时，界面警示强度显著弱于 `Approve`，且**完全不提示这是一笔 ERC-20 代币相关授权交互**，使受害者误以为只是影响微小的普通交互动作而直接签名放行。
  4. 2021 年 12 月 1 日 19:57，一名持有约 5,000 万美元（另有报道称 5,400 万美元）ERC-20 代币的用户（据报道疑似与 Celsius 相关）通过 MetaMask 签署了该恶意授权；前后共有约 500 个钱包完成签署。
* **真实诱骗原话 / 界面文案**：

> **【钱包弹窗界面对比标签（Zengo 针对 MetaMask 实测披露）】**
> * 早期恶意授权弹窗显示：`"Approve"`（明确提示为 ERC-20 代币授权）
> * 后期恶意授权弹窗显示：`"increaseAllowance"`（弱化风险视觉提示，且界面未提示其涉及 ERC-20 代币支出权限）

#### 阶段 4：潜伏等待巨鲸上钩后调用 `transferFrom` 集中提空

* **行为序列与强迫交互**：
  1. 攻击者自 11 月 20 日起采取低噪潜伏策略，未立即划转早期小额授权账户资金，而是耐心等待高净值钱包签署授权。
  2. 在 12 月 1 日 19:57 拿到 5,000 万美元大户授权约 6 小时后（12 月 2 日），攻击者率先调用 `transferFrom` 将该受害者全部 5,000 万美元代币转入自身钱包。
  3. 紧接着在数分钟内，攻击者批量调用 `transferFrom` 抽干潜伏期累计捕获的其余约 500 个受害钱包资产，累计窃取逾 1.2 亿美元代币，直至 Badger 团队紧急行使管理权限冻结全部 `transferFrom` 调用才阻断后续失窃。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ERC-20 授权接口降噪对抗（Zengo 链上取证与脚本逆向）**：
  * **链上调用演进证据**：对比早期交易 `0x9a900fbe6136a44bbfd43de9c18947977990acee5fb41e7d9a76562aed960a51`（调用 `approve`）与后期交易 `0x5e4c7966b0eaddaf63f1c89fc1c4c84812905ea79c6bee9d2ada2d2e5afe1f34`（调用 `increaseAllowance`），两者在智能合约层面均授予攻击者几乎无限额的代币划转权限，但 `increaseAllowance` 成功绕过了 MetaMask 专门针对 `approve` 设计的强安全语义高亮与 ERC-20 风险提示。
  * **零合约漏洞的纯前端信任劫持**：协议智能合约本身未发生任何逻辑漏洞；攻击完全建立在用户对真实域名 `badger.com` 的信任及钱包对冷门函数签名展示不足的交互盲区之上（Zengo 已将完整脚本分析公开于 GitHub 仓库 `Zengo-X/badger_dao_script_analysis`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The BadgerDAO Hack: What really happened and why it matters - Zengo](https://zengo.com/the-badgerdao-hack-what-really-happened-and-why-it-matters)
  * [Explained: The BadgerDAO Hack (December 2021) - Halborn](https://www.halborn.com/blog/post/explained-the-badgerdao-hack-december-2021)
