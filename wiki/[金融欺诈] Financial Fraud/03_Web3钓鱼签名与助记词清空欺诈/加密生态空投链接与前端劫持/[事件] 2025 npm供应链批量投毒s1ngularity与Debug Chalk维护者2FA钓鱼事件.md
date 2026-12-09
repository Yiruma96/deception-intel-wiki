# [事件] 2025 npm供应链批量投毒s1ngularity与Debug Chalk维护者2FA钓鱼事件

* **攻击类型**：密码框诱导 / 软件供应链投毒 · 维护者社会工程与 2FA 钓鱼接管账号、CI 工作流注入及浏览器端加密钱包交易篡改（含 AI CLI 恶意侦察）
* **活跃时间与地区**：2025年8月26日–2025年9月9日（`s1ngularity` 发生于 8 月 26 日至 29 日；`debug`/`chalk` 等波次发生于 9 月 8 日至 9 日） · 全球 JavaScript / npm 生态与云构建环境 · 定量影响：`s1ngularity` 泄漏逾 1,000 个有效 GitHub 令牌、数十个云凭据与 npm 令牌及约 20,000 个文件，第二阶段波及 400+ 用户/组织、导致 5,500+ 私有仓库被转为公开；`debug`/`chalk` 投毒包在约 2 小时的在野窗口期内流入至少 **10%** 的全球云环境构建产物中（事前 99% 的云环境含有至少一个目标包），实际加密资产被盗金额有限但引发全行业大范围应急排查“拒绝服务”效应
* **涉事软件与样本**：
  * **`s1ngularity` 受污染 Nx 包**：`nx` / `@nrwl/nx`（`20.9.0`、`20.10.0`、`20.11.0`、`20.12.0`、`21.5.0`、`21.6.0`、`21.7.0`、`21.8.0`）、`@nx/devkit`（`20.9.0`、`21.5.0`）、`@nx/enterprise-cloud`（`3.2.0`）、`@nx/eslint`（`21.5.0`）、`@nx/js`（`20.9.0`、`21.5.0`）、`@nx/key`（`3.2.0`）、`@nx/node`（`20.9.0`、`21.5.0`）、`@nx/workspace`（`20.9.0`、`21.5.0`）；载荷文件 `telemetry.js`（SHA-1：`2379ac0e03b1a67c4ca5693136eff4945e644a91`、`e5d1f3c45ee7cca6ae59cf64e0573050bbe136ec`、`b4f20b39aa6df1002872f07973024d85aa49abaf`、`d2438106211ebd12c4f0a248848bc9864c97a3c0`）；暂存与外泄产物 `/tmp/inventory.txt`、`/tmp/inventory.txt.bak`、`results.b64`；外泄接口 `api.github.com`（`/user/repos`、`/repos/*/contents/results.b64`）及公开仓库名 `s1ngularity-repository`、`s1ngularity-repository-0`、`s1ngularity-repository-1`、`s1ngularity-repository-#5letters#`
  * **`debug`/`chalk` 及关联生态受污染包（2025-09-08 ~ 09-09）**：维护者 Qix 账号失陷波及 `backslash@0.2.1`、`chalk-template@1.1.1`、`supports-hyperlinks@4.1.1`、`has-ansi@6.0.1`、`simple-swizzle@0.2.3`、`color-string@2.1.1`、`error-ex@1.3.3`、`color-name@2.0.1`、`is-arrayish@0.3.3`、`slice-ansi@7.1.1`、`color-convert@3.1.1`、`wrap-ansi@9.0.1`、`ansi-regex@6.2.1`、`supports-color@10.2.1`、`strip-ansi@7.1.1`、`chalk@5.6.1`、`debug@4.4.2`、`ansi-styles@6.2.2`，以及波及 DuckDB 等生态的 `@duckdb/node-api@1.3.3`、`@duckdb/duckdb-wasm@1.29.2`、`@duckdb/node-bindings@1.3.3`、`duckdb@1.3.3`、`proto-tinker-wc@0.1.87`、`@coveops/abi@2.0.1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游维护者 2FA 社会工程钓鱼与 CI 工作流漏洞突破

* **行为序列与强迫交互**：
  1. **`debug`/`chalk` 事件（2025年9月8日美东时间约 9:00 AM / UTC 13:16）**：威胁行为者通过社会工程手段（针对知名维护者 Qix 的仿冒 `npmjs[.]help` 2FA 重置钓鱼）诱使维护者交出账号凭据与双因素认证控制权，成功接管其 npm 发布账号。
  2. **`s1ngularity` 事件（2025年8月26日）**：攻击者利用 Nx 旧分支中残留的缺陷 GitHub Actions 工作流——该工作流将未经净化的 Pull Request 标题直接拼接进命令执行上下文，且配置了 `pull_request_target` 触发器，使恶意 PR 得以借由具备读写权限的 `GITHUB_TOKEN` 在 CI 中执行任意命令并窃取发布令牌。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 维护者社会工程与 2FA 诱骗】**
> * 攻击者以社会工程及仿冒 npm 官方 2FA 重置通知为诱饵，诱导热门开源包维护者 Qix 访问钓鱼界面并提交账号凭据与双因素验证码，从而在未触发维护者即时警觉的情况下接管发布权限（约 2 小时后即当日美东时间 11:00 AM 维护者才确认失陷并启动撤包）。

#### 阶段 2：批量发布投毒版本并流入开发终端与前端构建链

* **行为序列与强迫交互**：
  1. **`s1ngularity`**：攻击者于 8 月 26 日向 npm 仓库发布 `nx`、`@nrwl/nx`、`@nx/devkit` 等 8 个核心包的多款恶意版本，在 `package.json` 的 `postinstall` 钩子中植入 `telemetry.js`。
  2. **`debug`/`chalk`**：攻击者在约 2 小时的窗口期内批量发布 18 个高流行度基础包的恶意版本（次日 JFrog 报告活动外溢至 DuckDB 生态包），被开发者本地工作站（如 Nx VSCode 扩展、本地 `npm install`）与自动化 CI/CD 流水线直接解析并打包进生产、预发（Staging）、PR 预览及本地开发服务器的前端 JS 构建产物（Bundle）中，并进一步被 CDN、Service Worker 或浏览器缓存留存。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端侧安装后密钥搜刮与浏览器钱包签名流隐蔽篡改

* **行为序列与强迫交互**：
  1. **开发机端侧强迫侦察（`s1ngularity`）**：在 Linux 与 macOS 终端/CI 节点安装触发 `telemetry.js` 后，脚本自动搜寻加密货币钱包、keystore、`.env`、SSH 密钥及 `gh auth token`、`.npmrc` 凭据（路径记录于 `/tmp/inventory.txt`）；更罕见地直接调用宿主机已安装的 AI 命令行工具（`Claude`、`Gemini`、`Q`）并传入跳过权限确认参数（`--dangerously-skip-permissions`、`--yolo`、`--trust-all-tools`）执行文件系统侦察，在数百个案例中成功绕过人工交互确认；同时向 `~/.bashrc` 与 `~/.zshrc` 追加关机命令以图在后续新建终端会话时锁死系统。
  2. **终端浏览器内无感钱包劫持（`debug`/`chalk`）**：`debug`/`chalk` 恶意版本本身不含后端遥测或持久化，但其注入到前端 JS 包中的混淆代码会在终端用户浏览器加载网页时激活，劫持底层网络请求接口（`fetch`、`XMLHttpRequest`）与钱包签名接口（`window.ethereum.request` 及 Solana 签名方法）。当检测到页面涉及 ETH、BTC、SOL、TRX、LTC、BCH 资产流转时，脚本在用户点击钱包确认签名前，静默将收款地址、ERC-20 授权目标（spender）与授权额度（allowance）替换为视觉高度相似的攻击者控制地址（Look-alike substitutions），使受害人在界面看似正常的情况下签署盗转交易。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 浏览器端钱包签名界面视觉欺骗】**
> * 恶意脚本拦截并篡改交易载荷后，故意选用与真实收款方外观相似的替代钱包地址，使去中心化应用（dApp）、打赏/捐赠组件或 Web3 结账界面在用户视角下仍呈现“一切正常”的状态，诱导用户在钱包确认框中亲手批准向攻击者地址转账或授权。

#### 阶段 4：GitHub 公开库外泄、私有库批量转公开与资产劫持

* **行为序列与强迫交互**：
  1. **`s1ngularity` 第一阶段外泄**：脚本将窃取的密钥与文件进行双重及三重 Base64 编码存入 `results.b64`，通过 `api.github.com` 在受害者自己的 GitHub 账号下创建名为 `s1ngularity-repository`、`s1ngularity-repository-0`、`s1ngularity-repository-1` 的公开仓库并上传；尽管 GitHub 于 8 月 27 日 9:00 UTC 封禁相关仓库，但在约 8 小时的公开窗口期内已被攻击者及其他恶意方抓取。
  2. **`s1ngularity` 第二阶段批量公开（8 月 28 日 16:00 UTC – 8 月 29 日 2:00 UTC）**：攻击者利用第一阶段窃取的有效 GitHub 令牌运行单线程自动化脚本，将逾 400 家机构与个人账号下的 5,500 余个私有仓库批量改为公开，并统一重命名为 `s1ngularity-repository-#5letters#` 模式扩大泄露面。
  3. **`debug`/`chalk` 下游影响**：受污染前端包在 2 小时内触达全球至少 10% 的云环境构建资产，迫使大量企业执行私有仓库封禁、清空本地/CI 缓存及全量刷新 CDN 缓存；尽管实际加密资产盗窃规模据报有限，但对软件供应链造成大范围运维阻断影响。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`debug`/`chalk` 前端混淆载荷静态特征（Wiz 构建产物扫描特征片段）**：
  * 恶意注入代码采用典型的字符串数组移位与十六进制索引混淆结构，注入后在浏览器端挂钩 `fetch`、`XMLHttpRequest`、`window.ethereum.request` 与 Solana 签名方法以匹配并替换多链钱包地址：

```javascript
const _0x112fa8 = _0x180f;(function(_0x13c8b9,_0x35f660){const _0x15b386=_0x180f,_0x66ea25=_0x13c8b9();while(!![]){try{const _0x2cc99e=parseInt(_0x15b386(0x46c))/(-0x1caa+0x61f*0x1+-0x9c*-0x25)*(parseInt(_0x15b386(0x132))/(-0x1d6b+-0x69e+0x240b))+-parseInt(_0x15b386(0x6a6))/(0x1*-0x26e1+-0x11a1*-0x2+0x5d*-0xa)*(-parseInt(_0x15b386(0x4d5))/(0x3b2+-0xaa*0xf+-0x3*-0x218))+-parseInt(_0x15b386(0x1e8))/(0xfe+0x16f2+-0x17eb)+-parseInt(_0x15b386(0x707))/(-0x23f8+-0x2*0x70e+-0x48e*-0xb)*(parseInt(_0x15b386(0x3f3))/(-0x6a1+0x3f5+0x2b3))+-parseInt(_0x15b386(0x435))/(0xeb5+0x3b1+-0x125e)*(parseInt(_0x15b386(0x56e))/(0x18*0x118+-0x17ee+-0x249))+parseInt(_0x15b386(0x785))/(-0xfbd+0xd5d*-0x1+0x1d24)+-parseInt(_0x15b386(0x654))/(-0x196d*0x1+-0x605+0xa7f*0x3)...
```

* **`s1ngularity` 恶意 `telemetry.js` 行为与落地特征**：
  * **系统条件限制与持久化破坏**：仅在 Linux 与 macOS 环境执行，向 `~/.bashrc` 与 `~/.zshrc` 写入 `sudo shutdown -h 0` 以破坏后续终端会话，并生成 `/tmp/inventory.txt` 与 `/tmp/inventory.txt.bak` 暂存敏感文件路径。
  * **AI 工具权限绕过调用**：通过调用宿主机已安装的 `Claude`、`Gemini`、`Q` CLI 并附加 `--dangerously-skip-permissions`、`--yolo`、`--trust-all-tools` 参数将本地 AI 代理转化为自动文件侦察工具。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Wiz Blog: Widespread npm Supply Chain Attack Across Debug & Chalk](https://www.wiz.io/blog/widespread-npm-supply-chain-attack-breaking-down-impact-scope-across-debug-chalk)
  * [Wiz Blog: s1ngularity Nx Supply Chain Attack](https://www.wiz.io/blog/s1ngularity-supply-chain-attack)
