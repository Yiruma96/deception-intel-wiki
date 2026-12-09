# [事件] Lottie Player npm令牌失窃供应链投毒注入加密钱包抽干弹窗

* **攻击类型**：开源供应链投毒（npm 维护者发布令牌失窃）+ 未锁定版本第三方 CDN 自动同步注入 + 伪造 Web3 钱包连接与签名盗币弹窗（Crypto Drainer）
* **活跃时间与地区**：2024 年 10 月 30 日（20:12 GMT 至 21:57 GMT 发布恶意版本） · 全球使用 Lottie Player 的 Web 及移动站点 · `@lottiefiles/lottie-player` 累计使用量超 400 万次、周下载量达 94,000 次；波及著名去中心化交易平台 1inch（1inch dApp）；Scam Sniffer 监测显示至少 1 名用户在钓鱼攻击中损失 10 枚比特币（价值 $723,436）
* **涉事软件与样本**：遭投毒开源组件：`@lottiefiles/lottie-player`（LottieFiles 平台轻量级动画库）；失窃令牌维护者账号：`Aidosmf`；受影响投毒版本：`2.0.5`、`2.0.6`、`2.0.7`（安全参考版本：`2.0.4`；官方紧急修复版本：`2.0.8`）；已确认投毒 CDN 分发地址：`https://unpkg.com/@lottiefiles/lottie-player@latest/dist/lottie-player[.]js`（后续已修复）与 `https://cdn.jsdelivr.net/npm/@lottiefiles/lottie-player@2.0.5/dist/lottie-player.min[.]js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：窃取开源库维护者 npm 发布令牌

* **行为序列与强迫交互**：
  1. 恶意攻击者通过未授权途径获取了流行前端动画库 `@lottiefiles/lottie-player` 维护者之一（账号名 `Aidosmf`）所拥有的 npm 发布令牌（token），从而绕过正常代码仓库合并流程直接获得包发布权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：短窗口发布 3 个投毒版本并借助第三方 CDN 向全球站点扩散

* **行为序列与强迫交互**：
  1. 2024 年 10 月 30 日 20:12 GMT 至 21:57 GMT 之间，攻击者利用失窃令牌在 npm 上连续发布了 `@lottiefiles/lottie-player` 的 `2.0.5`、`2.0.6` 与 `2.0.7` 三个含钱包抽干代码的恶意版本。
  2. 大量正常网站与高流量平台（包括知名交易平台 1inch dApp）通过第三方 CDN（如 `unpkg.com`）以未锁定版本号（`@latest`）的方式动态引入 `lottie-player.js`，使得这些网站自动同步拉取并向所有访客下发被投毒的最新版本；另有一批通过 `cdn.jsdelivr.net` 显式锁定引用 `@2.0.5` 版本的网站同样直接加载了恶意脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：正常网站访问期间弹出伪造 Web3 钱包连接与签名弹窗

* **行为序列与强迫交互**：
  1. 当终端访客浏览任何加载了受影响版本（`2.0.5`、`2.0.6` 或 `2.0.7`）的正常网站或 1inch dApp 时，注入动画库中的恶意代码会直接在合法站点页面上生成并弹出一个 Web3 加密钱包连接提示弹窗（Web3 wallet connection prompt），诱导用户连接加密钱包并批准恶意的钱包连接与交易签名请求（malicious wallet connect and signature request）。
  2. 该异常行为最初由一名开发者在 GitHub Issue 中曝光——其报告称在网站集成 `lottie-player` 时意外观察到非预期的 Web3 钱包连接弹窗。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Upon visiting a website utilizing an affected version of the library, the injected code prompted the user to connect to their crypto wallets in an attempt to drain their assets.`（当访问使用受影响版本库的网站时，注入的代码会提示用户连接其加密钱包，企图抽干其资产。）
> * `...1inch dApp users may have encountered a malicious wallet connect and signature request.`（……1inch dApp 用户可能遭遇了恶意的钱包连接与签名请求。）

#### 阶段 4：签名授权后钱包资产被盗与显式引用版本的持续暴露

* **行为序列与强迫交互**：
  1. 访客在信任当前合法网站的前提下响应弹窗完成钱包连接与恶意签名确认，钱包内资产随即被转移；根据 Scam Sniffer 监测报告，至少一名受害者在一笔被检测到的钓鱼交易中损失了 10 枚比特币（约合 $723,436）。
  2. 事发后，npm 与主流 CDN 提供商下架了恶意版本，LottieFiles 发布了干净版本 `2.0.8` 使未锁版本的 `@latest` 站点自动恢复安全；但所有在代码中显式写死引用 `2.0.5`、`2.0.6` 或 `2.0.7` 版本的网站在人工升级至 `2.0.8` 或回退至 `2.0.4` 前，仍持续面临用户端被弹出盗币窗口的风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Wiz Blog: Supply Chain Attack Targets JavaScript's Lottie-Player](https://www.wiz.io/blog/lottie-player-supply-chain-attack)
