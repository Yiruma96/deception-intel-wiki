# [事件] 伪造Web3社群人机验证页图文诱导拖拽恶意Bookmarklet书签窃取钱包会话

* **攻击类型**：密码框诱导（Web3 虚假“人机验证”UI 诱骗 + 拖拽添加恶意 `javascript:` Bookmarklet 书签 + 同源上下文读取 LocalStorage/IndexedDB 嵌入式钱包凭据与尝试接管 TOTP MFA）
* **活跃时间与地区**：2026 年 9 月 – 2026 年 10 月（黑客地址 `D783Jqup...hZ6` 自 9 月 17 日起活跃，慢雾于 2026 年 10 月 8 日披露分析；同手法亦曾针对 Discord/NFT 项目社群）· 全球范围（针对 Web3 嵌入式钱包交易平台 `Fomo` (`fomo.family`) 用户；受害人未连接钱包、未签署任何链上授权、未输入助记词或私钥即损失约 **48,000 美元**资产，其中 **45,106.85 USDC** 分 3 笔被转入黑客地址；黑客地址后续向 Privacy Cash Pool 转移总计 **1,568.33 SOL**）
* **涉事软件与样本**：
  * **受波及与仿冒平台**：Web3 交易终端 `Fomo`（`fomo.family`，集成 Privy 嵌入式钱包与 Google 登录）；钓鱼仿冒站 `voltage[.]family`（`/app` 虚假验证页、`/app/live` 仿冒交易终端）
  * **数据回传 C2（Cloudflare Worker）**：`noisy-heart-5856[.]zmfkc29[.]workers[.]dev`
  * **链上洗钱关联地址与平台**：Solana 主收款地址 `D783JqupQ2FYhkxUfGEd1gaFEoAJDXRX1NEb4aVH2hZ6`、中间拆分子地址 `HGSe...Ucim` / `3XyKap...gXVj` / `2th9...`、以太坊地址 `0x77bd56dfef9530ba61962a420e34a0dbd55de51c`、比特币地址 `bc1q6j54xfvlgqjw6mq2ja3pym3qrezp8k39aeftxh`；涉足 Jupiter Aggregator、Relay.link、deBridge、Privacy Cash Pool 及博彩平台 Stake、Winna
  * **钓鱼样本 SHA-256**：`index.html`（`24df225d70e399fa30a2d0761e8645e339d99a0f751af6f9e5e00ab555e2fa07`）、`fomo-track.js`（`6d771096e442b36b0719a4e07b19c62a5a985005e8a07ab5d50dd6ca59c4ad06`）、`VerifyRoute`（`d5576bb50cb299d0c48657ed0cfd3f03b4c2313db8b37abcee57f779d70f7f18`）、`LiveTerminal`（`193b305baf9548a6dded341f3dd613a811e4604c7dfa4447219664f6c43818f8`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（代币详情页外链跳转钓鱼首页）

* **行为序列与强迫交互**：
  1. 受害用户通过 Google 登录 `Fomo` 网页端交易平台（账号未开启双因素认证），在浏览 `MOONLET` 代币详情页时，点击页面代币名称旁或右侧项目介绍区展示的 `"Website"`（项目官网）外链入口。
  2. 外链将用户跳转至攻击者控制的 `voltage.family`；该站首页被伪装成高速 Web3 交易产品宣传页，设置 `"OPEN APP"` 与 `"LEARN MORE"` 按钮诱导访客进入 `/app` 子页面。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼站点首页伪装产品宣传文案（voltage.family）】**
> * `"TRADING MADE FAST"`（极速交易）
> * `"LEARN MORE"`（了解更多） / `"OPEN APP"`（打开应用）

![阶段 1 实景（报告原图）：仿冒 Web3 交易产品首页（voltage.family），以“TRADING MADE FAST”与“OPEN APP”按钮伪装正常交易平台引导用户进入验证流程](../../../assets/report_screenshots/p2_cred/slowmist-medium-com-374b2bbe7e_30baddd8.png)

#### 阶段 2：虚假“人机验证”与图文诱导拖拽书签

* **行为序列与强迫交互**：
  1. 用户进入 `voltage.family/app` 后，页面展示 9 个随机动物图标，声称正在进行“人机验证（human verification）”，要求用户找出其中的“四足动物（four-legged animal）”。
  2. 页面通过动画与步骤指引，诱导用户将该动物图标**拖拽至浏览器顶部书签栏**，并提示随后连点三下该书签完成核验。事实上，无论用户选择哪一个图标，前端脚本 `fomo-track.js` 均已将所有 `a.mini-bookmark` 链接覆写为同一段 `javascript:` 恶意书签代码，生成的书签名称为 `Triple click to verify`。
  3. 验证引导后，站点还会跳转至 `voltage.family/app/live` 呈现模拟交易终端（提示行情为模拟数据、点击 `Connect Wallet` 仅弹出提示框）以维持整体可信度。
* **真实诱骗原话 / 界面文案**：

> **【虚假人机验证与拖拽书签提示文案】**
> * 验证书签名称：`"Triple click to verify"`（连点三下以验证）
> * 交易页按钮文案：`"Connect Wallet"`（连接钱包）
>
> **【原文转述话术（电压/验证页交互指引）】**
> * 页面提示用户完成 `"human verification"`（人机验证），要求从 9 个图标中找出 `"four-legged animal"`（四足动物），将其拖放至浏览器书签栏并连续点击三次该书签。

#### 阶段 3：切回已登录页面点击书签触发同源脚本执行

* **行为序列与强迫交互**：
  1. 用户按引导返回已通过 Google 登录、处于活跃会话状态的 `fomo.family` 网页标签页（因前序页面引导其点击书签完成核验），在目标域名上下文中点击书签栏上的 `Triple click to verify`。
  2. 由于该书签协议为 `javascript:`（Bookmarklet），浏览器直接在当前 `fomo.family` 页面同源上下文内运行压缩后超 8,000 字符的恶意脚本；脚本先校验 `location.hostname.includes("fomo.family")`，确认命中后启动本地数据采集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面弹窗文案。

#### 阶段 4：嵌入式钱包凭据窃取、资产转移与跨链洗钱

* **行为序列与强迫交互**：
  1. **同源存储与凭据全量搜刮**：脚本遍历 `localStorage`、`sessionStorage` 与 `indexedDB`，定向提取 Privy 嵌入式钱包访问令牌（`privy:token`）、刷新令牌（`privy:refresh_token`）、MFA 状态及钱包恢复/密钥相关缓存数据，并将采集载荷编码外传至 Cloudflare Worker（`noisy-heart-5856.zmfkc29.workers.dev`），随后 `302` 重定向回 `voltage.family` 掩盖外传痕迹。
  2. **条件分支尝试绑定 TOTP MFA**：脚本携带窃取的 Bearer 令牌查询 Privy `/api/v1/users/me`；若目标账户已绑定 MFA，则创建隐形 `4×4` 像素（透明度 `0.01`）iframe 加载 Privy 嵌入式钱包页，通过 `postMessage` 触发 `privy:mfa:init-enrollment` 获取 TOTP 密钥并本地计算 6 位动态码尝试接管 MFA（本案受害者因未启用 2FA，直接凭窃取的 Privy 令牌与本地数据即可危及嵌入式钱包控制权）。
  3. **盗转 USDC 与多链混币洗钱**：受害者账户内约 48,000 美元资产被转出，其中 **45,106.85 USDC** 分三笔转入 Solana 地址 `D783JqupQ2FYhkxUfGEd1gaFEoAJDXRX1NEb4aVH2hZ6`。慢雾 MistTrack 追踪显示该地址通过 Jupiter Aggregator 频繁进行 USDC↔SOL 兑换，经多层级地址拆分，借助 Relay.link 跨链兑换为 ETH 与 BTC，并向 **Privacy Cash Pool** 转入 **1,568.33 SOL** 主力洗钱，另有资金流向 Stake、Winna 博彩平台。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **投毒与持久化绑定机制（`fomo-track.js`）**：
  * 头部注释记录了攻击者内部链路设计：`tracker -> Cloudflare Worker -> panel -> Telegram`，并复用旧版验证页中继。
  * 脚本读取页面内嵌 `BMCODE` 并替换访客标识，在 DOM 变动、定时器触发、`mousedown` 与 `drag` 事件中持续重设所有 `a.mini-bookmark` 元素的 `href` 属性，确保页面任何图标被拖拽均落地同一恶意 Bookmarklet。
* **同源上下文存储遍历与令牌解析（压缩超 8,000 字符 Bookmarklet）**：
  * **域名宽松校验**：外层以 `location.hostname.includes("fomo.family")` 判断执行上下文（子串匹配而非严格域名校验）。
  * **本地存储采集（`v()`）**：遍历 `localStorage` 与 `sessionStorage` 键名（及前 300 字符值）匹配关键词 `privy`、`wallet`、`share`、`secret`、`seed`、`mnemon`、`turnkey`、`dynamic`、`fomo`、`mfa`（上限 4,000 字符存入 `o`）；随后调用 `indexedDB.databases()` 枚举各对象存储并执行 `getAll()`（设置 4 秒超时防止阻塞）。
  * **令牌提取（`y()`）**：优先抽取 `privy:token` 与 `privy:refresh_token`，若缺失则排除 `id_token` / `identity` 后宽泛匹配令牌字段及 `eyJ` 开头的 JWT 片段。
* **Privy 嵌入式钱包 MFA 探测与外传协议**：
  * 请求 `https://auth.privy.io/api/v1/users/me` 读取 `mfa_methods`（或 `mfaMethods`），遇 `401` 时向 `/sessions` 提交 `refresh_token` 换取新 `token` 重试；仅当 `mfa_methods` 非空时创建 `4×4` px 透明 iframe 与 100ms 轮询（最长 8 秒就绪、6 秒单次等待）发起 `privy:mfa:init-enrollment`，提取 `secret` / `totptSecret` 并用 30 秒步长 HMAC-SHA1 动态截断生成 6 位 TOTP。
  * 最终将 `ls`、`idb`、`mfa` 三部分结果 base64url 编码（超 11,000 字符时逐级裁减 `idb` 仅保留 `privy`/`share`/`wallet`/`key`/`secret`，仍超限则仅留 `privy:token`/`privy:refresh_token`/`mfa-session-storage`，设 20 秒兜底发送计时器），通过 `fetch`（携带 `initsecret`）及 `location.href` 跳转将参数 `t`（access token）、`r`（refresh token）、`vid`、`site`、`Is`、`initsecret`、`totp` 回传至 `noisy-heart-5856.zmfkc29.workers.dev`（该节点 `POST /visit` 返回 `204`，其余路径及携参请求返回 `302` 跳回 `voltage.family`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist: Malicious Bookmark Phishing Attack Targeting Web3 Users](https://slowmist.medium.com/threat-intelligence-analysis-of-a-malicious-bookmark-phishing-attack-targeting-fomo-users-0985bff1ed36)
