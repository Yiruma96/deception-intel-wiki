# [事件] EIP-7702升级后CrimeEnjoyor恶意批量委托授权自动清扫钱包

* **攻击类型**：金融欺诈 · Web3 账户抽象（EIP-7702 `0x04` 授权委托）钓鱼与恶意清扫器（Sweeper）劫持（包含针对恶意委托合约安装与利用既有合法 Delegator 合约实施批量代币授权钓鱼两种路径）
* **活跃时间与地区**：2025 年 5 月以太坊 Pectra 升级引入 EIP-7702 后迅速爆发（已知 2025 年 5 月 24 日即出现典型盗币事件，2025 年 5 月至 11 月累计日委托量多次出现单日超 300 万次脉冲峰值、累计委托总量突破 8000 万次规模） · 全球以太坊及主流 EVM 兼容多链生态 · 据 Wintermute 早期监测，逾 97% 的 EIP-7702 授权操作指向代码相同的恶意清扫合约；arXiv 实证研究采集逾 15 万笔 EIP-7702 授权与执行交易（覆盖 26,000+ 独立受害者地址及数百个委托合约），显示以 `CrimeEnjoyor`、`CrimeMulticall`、`Porwarder` 等为代表的犯罪关联家族占据近半数授权份额（单一头部委托合约被授权超 120 万次），最高单一受害者损失超 3,300 ETH，其余头部受害者多损失 600–700 ETH（长尾 30–150 ETH），单个恶意委托合约累计造成 300–400+ ETH 盗损，顶部两个 NFT 合集各被盗超 1,000 件 NFT；SlowMist 亦披露 2025 年 5 月 24 日 Inferno Drainer 借 EIP-7702 机制单案盗取 146,551 美元
* **涉事软件与样本**：
  * **恶意委托合约家族与团伙**：`CrimeEnjoyor` 及其变体、`CrimeMulticall`、`Porwarder`（恶意清扫器 / 批量执行委托合约模板）；已知参与利用 EIP-7702 实施批量授权钓鱼的黑产团伙包括 `Inferno Drainer`
  * **被滥用的既有合法委托合约**：MetaMask EIP-7702 Delegator（合约地址 `0x63c0c19a282a1B52b07dD5a65b58948A07DAE32B`，在 2025 年 5 月 24 日案中被 Inferno Drainer 利用执行批量代币授权钓鱼）
  * **链上实证关联地址与交易**：ERC-4337 × EIP-7702 复合触发实证交易 `0x4a8fe7ee...c14c3`（发起方 `0xcFf…64EDb3`，目标已委托 EOA `0xC4a248BE...D1Bd9`，调用 EntryPoint 0.6.0 `handleOps` MethodID `0x74fa4121`）
  * **协议与钱包机制载体**：EIP-7702 `0x04` Set Code Transaction（`authorization_list` 签名元组）、以太坊 EOA 账户代码槽位（写入 `0xef0100 || target` 委托指示符）及钱包签名确认弹窗

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：预置恶意清扫模板与批量授权基础设施

* **行为序列与强迫交互**：
  1. 2025 年 5 月 Pectra 升级落地后，攻击团伙预先在多条 EVM 链上批量部署极简字节码的恶意委托模板合约（如 `CrimeEnjoyor`、`CrimeMulticall`、`Porwarder` 等家族），并在其 `fallback()` 入口内置无需结构化 calldata 的资产清扫逻辑（涵盖 ETH 低级转发、ERC-20 `transfer`/`transferFrom`、ERC-721 `transferFrom` 及 AMM 兑换变现）。
  2. 为规避钱包地址黑名单并提升信任度，另一类变体（如 Inferno Drainer 于 2025 年 5 月 24 日实施的盗币事件）并不直接要求受害者将 EOA 切换至显性钓鱼合约，而是直接利用受害者数日前已绑定的合法 MetaMask EIP-7702 Delegator（`0x63c0c19a282a1B52b07dD5a65b58948A07DAE32B`）作为既定执行底座。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段（基础设施预部署阶段）直接面向受害者的诱导话术。

![阶段 1 实景（报告原图）：2025年5月至11月EIP-7702日委托量脉冲式激增与累计委托总量趋势图](../../../assets/report_screenshots/p3_ff/arxiv-org-79d0f501c4_60101fe7.png)

#### 阶段 2：伪装常规会话/验证诱导签署不透明授权元组

* **行为序列与强迫交互**：
  1. 攻击者构建与链上当前 `nonce` 匹配的 EIP-7702 授权元组 `(chainId, target, nonce)`；在恶意委托场景中，攻击者常将 `target` 选定为外观与普通钱包模块无异的复用合约地址，并将 `chainId` 设为 `0`（跨链通用授权模式），使同一份钓鱼签名可在多条 L1/L2 EVM 链上独立重放生效。
  2. 钓鱼站点向受害者发起签名请求，将底层的 EIP-7702 授权元组（或针对 MetaMask Delegator 的批量授权操作）包装为常规 DApp 登录、会话确认或无害的验证/批准操作；由于钱包界面通常仅渲染外层交易字段而未解析隐藏在 `authorization_list` 中的目标合约代码行为，受害者在无法评估实质语义的情况下完成签名。
  3. 针对私钥已泄露的场景，攻击者则直接以脚本同步链上 `nonce` 批量生成合法委托签名，将大量地址自动化绑定至“Sweeper”清扫合约（即 Wintermute 所观测到逾 97% 授权指向同源清扫逻辑的现象）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * arXiv 研究论文与 SlowMist 年报披露，攻击者在钓鱼交互中向受害者呈现伪装为「常规会话消息（routine session message）」「应用登录（application login）」或「无害批准 / 验证消息（harmless approval or a verification message）」的签名请求，向钱包界面隐藏 `authorization_list` 内的恶意委托目标与持久控制权变更语义，诱导用户签字授权。

#### 阶段 3：`0x04` 交易预处理写入委托指针与持久控制权接管

* **行为序列与强迫交互**：
  1. 攻击者将窃取的授权元组嵌入 EIP-7702 Type `0x04`（`AuthTx`）交易的 `authorization_list` 中广播上链；外层调用甚至可以是一个空调用或注定回滚（revert）的交易，但根据 EIP-7702 协议规则，客户端在交易执行前的预处理阶段即已完成授权列表校验，并将委托指示符永久写入受害者 EOA 的代码槽位：`code(V) = 0xef0100 || target`（外层执行失败亦不回滚该写入）。
  2. 在 Inferno Drainer 2025 年 5 月 24 日实案中，攻击者则借助受害者地址上已生效的 MetaMask EIP-7702 Delegator（`0x63c0c19a282a1B52b07dD5a65b58948A07DAE32B`），将多个高危代币授权操作打包至单次批量执行流程中，借此绕过部分仅检查单笔常规授权的反钓鱼工具拦截，单案直接盗走 146,551 美元代币资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面文本（链上写入与批量授权打包在签字后由节点预处理及交易提交阶段自动完成）。

![阶段 3 实景（报告原图）：EIP-7702钓鱼签名生成、0x04交易写入0xef0100||target委托指针及三类触发路径全流程示意图](../../../assets/report_screenshots/p3_ff/arxiv-org-79d0f501c4_2841a4ea.png)

#### 阶段 4：多路径触发委托执行与全资产自动化清扫

* **行为序列与强迫交互**：
  1. 受害者 EOA 的控制权一旦被替换为 `CrimeEnjoyor` 等恶意委托合约逻辑，资产清扫与签名时刻在时间上彻底解耦，并通过三条独立路径随时触发 `fallback()` 清扫流程：
     - **用户驱动触发（User-driven）**：受害者日后在任意正常 DApp 或钱包内发起自转或常规交互时，EVM 直接按委托代码路由进入恶意 `fallback()`。
     - **攻击者主动触发（Attacker-driven）**：即便受害者处于完全离线状态，攻击者也可直接向受害者 EOA 地址发起外部调用，单方面启动资产清扫。
     - **协议回调或 ERC-4337 间接触发（Ambient / Bundler）**：协议清算、代币回调或第三方打包器（Bundler）向 EntryPoint 提交 `handleOps`（如链上实测交易 `0x4a8fe7ee...c14c3`）时，同样可无需受害者新签名而激活其已委托代码。
  2. 恶意委托合约以受害者自身作为 `msg.sender` 继承全部存储、余额与既有多协议授权关系，在同一区块内批量转移 ETH（仅留少量 gas 余额）、ERC-20 代币与大量 ERC-721 NFT（单笔 `multicall` 即可清空整个地址的 NFT 持仓），且后续任何新转入受害者地址的 ETH 亦会被 Sweeper 自动转走。
  3. 若受害者此前签署的是 `chainId = 0` 的通用元组，攻击者还可在受害者从未交互过的其他 EVM 主网、Rollup 或 L2 网络上构造全新 `AuthTx` 重放同一签名，跨链同步接管并清扫全部同名地址资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱骗话术（资产清扫与跨链重放在链上全自动静默触发，无需受害者再次参与界面交互）。

![阶段 4 实景（报告原图）：论文受控实验验证委托后单次触发即自动转空几乎全部9999.99 ETH与2000枚代币的执行回执](../../../assets/report_screenshots/p3_ff/arxiv-org-79d0f501c4_8d3e08f1.png)

---

### 真实样本静态逆向与代码对抗特征

* **EIP-7702 授权元组与节点写码机制（摘自 arXiv `2512.12174v1` 形式化分析）**：
  * `0x04` 交易携带的授权列表 `auth_list = [a_1, ..., a_k]` 中，单条元组定义为 `a_i = (cid_i, addr_i, v_i, y_i, r_i, s_i)`，待签名摘要格式为：
    ```text
    msg(cid, addr, v) = keccak(MAGIC || RLP([cid, addr, v]))
    ```
  * 交易预处理阶段，节点校验签名与账户 `nonce` 后将委托目标写死至账户代码槽位（23 字节前缀标记）：
    ```text
    code(auth) <- 0xef0100 || addr    (若 addr == 0x0 则重置为 empty_code_hash)
    ```
* **恶意 Sweeper 委托合约入口与清扫对抗特征（`CrimeEnjoyor` 类模板共性机制）**：
  * 合约将核心盗币逻辑直接置于无参数约束的 `fallback()` 函数中，不依赖特定函数选择器即可被任意外部调用或协议回调唤醒；
  * 触发后依次调用代币 `balanceOf`、ERC-20 `transfer`/`transferFrom`、ERC-721 `transferFrom` 及低级 `call(gas())` 转发 ETH，并通过低级调用吞掉异常以防单个代币失败导致整笔批量清扫回滚。
* **跨链重放与 ERC-4337 复合调用特征**：
  * `cid = 0`（chain-agnostic）元组可绕过链 ID 校验在多条 EVM 链独立生效，且因各链 EOA `nonce` 相互独立，同一份授权签名可在多链并行复用；
  * 链上实证交易 `0x4a8fe7ee...c14c3` 显示攻击者或第三方可通过 EntryPoint 0.6.0 接口 `handleOps(bytes userOps, uint256 r, uint256 vs)`（MethodID `0x74fa4121`）向已被写入 `0xef0100` 标记的 EOA（`0xC4a248BE...D1Bd9`）投递载荷，使标准 ERC-4337 Bundler 成为非自愿的恶意代码触发中继。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist: 2025 Blockchain Security and AML Annual Report (PDF)](https://www.slowmist.com/report/2025-Blockchain-Security-and-AML-Annual-Report(EN).pdf)
  * [arXiv: EIP-7702 Phishing Attack Analysis](https://arxiv.org/html/2512.12174v1)
* [Scam Sniffer 2025: EIP-7702 Exploitation Cases](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million)
