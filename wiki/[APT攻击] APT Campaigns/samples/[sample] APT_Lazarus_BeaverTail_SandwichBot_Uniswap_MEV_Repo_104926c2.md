---
title: "朝鲜 Lazarus BeaverTail sandwich_bot（伪装 Uniswap MEV 夹子机器人代码库暗植跨平台窃密实样）"
type: sample_analysis
track: APT攻击
platform: Cross-Platform
family: "BeaverTail (Lazarus)"
sha256: 104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59
archive_sha256: "cefe3ecdaa56dcb38f86389413cbc788541d02687f917ebced8421110c725e73"
first_seen: "2023-12-22"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\104926c2c937b459\\sandwich_bot_1_.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59.zip"
attack_surface: ["High-Yield-MEV-Bot-Lure", "Node.js-Repo-Mimicry", "Wallet-Private-Key-Harvesting"]
coercion_mechanisms: ["uniswap-mev-profit-lure", "manual-wallet-private-key-entry"]
evasion_techniques: ["functional-mev-bot-decoy-code", "local-web-dashboard-masquerade"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
deception_subtype: web_credential_phishing
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 朝鲜 Lazarus BeaverTail sandwich_bot（伪装 Uniswap MEV 夹子机器人代码库暗植跨平台窃密实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59` |
| **原始交付文件名 / 归档** | `sandwich_bot (1).zip` |
| **归属家族 / 赛道** | `BeaverTail (Lazarus)` / **APT攻击**（`Cross-Platform`） |
| **首次捕获 / 归档日期** | `2023-12-22`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `81,178` 字节 |
| **本地落盘路径（永久留存）** | [sandwich_bot_1_.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/104926c2c937b459/sandwich_bot_1_.zip) |
| **本地归档路径** | [104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59.zip) |
| **父级事件档案** | [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |

## 2. 核心发现摘要

朝鲜 Lazarus 关联组织 **`BeaverTail`** 针对 Web3/DeFi 开发者的真实投毒项目归档 `sandwich_bot (1).zip`（79 KB，15 个文件）。整个工程包含 22.8 KB 主程序 `bot.js`、17.8 KB 前端 `public/bot.js`、真实 Uniswap Auto Router 合约 ABI（`0x68b3465833fb72a70ecdf485e0e4c7bd8665fc45`）与 `localhost:7000` Web 面板，而真正的跨平台（macOS/Linux/Windows）浏览器与加密钱包窃密载荷被悄然藏匿于 7,246 字节的 **`configurationR.js`** 中，随启动自动加载并每隔 10 分钟循环执行。

## 3. 逆向与静态结构实证

- 高保真业务代码掩护：`bot.js` 与 `configurationM.json` 完整封装 `ethers`、`express-ws`、`blocknative` 与 Uniswap V3 Router 多调用监控，项目启动打印 `Start Sandwich bot...` 并监听本地 7000 端口，极易通过开发者肉眼初审。
- 核心投毒模块定位：`configurationR.js`（7,246 B）采用 Lazarus `BeaverTail` 标志性 `slice(1)` + Base64 混淆解码与跨系统三分支路径映射（`"d"==u[0]` 对应 Darwin/macOS、`"l"==u[0]` 对应 Linux、`"w"==u[0]` 对应 Windows），通过 `setInterval(..., 6e5)` 周期性 5 次扫描窃取浏览器扩展钱包、Keychain/Login Data 并投递 InvisibleFerret 二阶段 Python 后门。
- 跨样本群聚对照：与 Wave 35 8.5 MB `arb_front_v2.zip`（`12c0f44a`）及同日 `config.js`（`40645f90`，解码 C2 `hxxp://144[.]172[.]74[.]48:1224`）完整拼合朝鲜 `Contagious Interview` / DeFi 投毒双赛道。

## 4. 完整诱导与攻击链还原

以高收益 Uniswap MEV 夹子机器人源码或 Web3 技术面试题发送 `sandwich_bot.zip` -> 开发者在 macOS/Windows 本地执行 `npm install && npm start` -> 表面正常拉起本地 7000 端口面板，后台 `configurationR.js` 立即静默扫描本机浏览器与加密钱包并周期回传。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Supply-Chain-Trojanized-NodeRepo`, `Developer-DeFi-Lure`, `Cross-OS-Browser-Wallet-Stealer`
- **诱导心理机制**：`high-yield-uniswap-mev-bot-lure`, `npm-start-execution-trap`
- **对抗逃逸特征**：`trojanized-config-module-injection`, `cross-os-platform-branching`, `10-minute-interval-persistence`, `slice1-base64-obfuscation`
- **分层落地判定**：`SG` 对 Node.js 开源/面试项目扫描 `configuration*.js`/`config.js` 中的 `slice(1)` Base64 解码 + 跨 OS 浏览器用户目录枚举（`"d"==u[0]`）特征；`HSDR` 在 `node` 进程启动后跨目录读取 Chrome/Brave 扩展钱包目录、macOS Keychain 或下载独立 Python 运行时即刻阻断（正常 MEV 机器人绝不访问浏览器本地密码库）；`3B-Agent` 综合工程行为越界判定供应链投毒。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — index.html 明文含 "Your Wallet Private Key" 密码表单字段与 "Sandwich Bot" 伪装标题，可被静态文本/规则签名直接命中，故保留 SG；该依据仅覆盖明面前端，不延伸至未取证的 configurationR.js。
- **落盘二进制精确校验**：`SHA-256 = 104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/104926c2c937b459/sandwich_bot_1_.zip)

**实证复核摘要**：ground_truth 证实该 ZIP 为可解包的 Node.js 工程：index.html 以 "Sandwich Bot" 伪装 Uniswap MEV 夹子机器人配置面板，明文提供钱包地址与钱包私钥输入字段并引用 Vue CDN、Infura/BSC RPC 等外链；bot.js 则包含完整 ethers/express-ws/Blocknative 业务逻辑，构成典型高收益 MEV 机器人诱饵式钱包私钥钓鱼。原报告指认 configurationR.js 为 BeaverTail 跨平台窃密核心，但 ground_truth 未提供该文件的任何字节、哈希或字符串，slice(1)+Base64、Darwin/Linux/Windows 三分支与 10 分钟循环窃取 Keychain/Login Data 等细节均无法在本地字节层复核，家族归属亦缺乏静态直接证据。静态分析边界因此限定为：可确证的仅为明文网页私钥钓鱼表单与功能性业务掩护代码，configurationR[.]js 实际能力须补充解包取证后方可定论。

**本地磁盘实测证据锚点**：
- 解包 index.html（7,209 B，SHA-256 b3000f3f8f631e7a1d635e95290373d1d29e202ca7594d5b85a27f7d07b114ad）为标题 "Sandwich Bot" 的 Vue 页面，明文含 <label for="usr">Your Wallet Address:</label> 与 <label for="pwd">Your Wallet Private Key:</label> 及 v-model 钱包地址绑定，构成针对钱包私钥的网页钓鱼表单。
- index.html 引用 hxxps://cdn[.]jsdelivr[.]net/npm/vue@2/dist/vue[.]js、hxxps://stackpath[.]bootstrapcdn[.]com、hxxps://mainnet[.]infura[.]io/v3/9aa3d95b3bc440fa88ea12eaa4456161、hxxps://bsc-dataseed1[.]ninicoin[.]io 与 hxxps://etherscan[.]io/tx/，营造真实链上查询外观。
- bot.js（22,883 B）明文实现 ethers/express/express-ws/Blocknative 夹子机器人业务，含 wallet = new ethers[.]Wallet(data[.]address) 与 data[.]recipient = obj[.]walletAddr，并以 require("[.]/configurationR") 引入未取证的本地模块。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称工程含 15 个文件，ground_truth 解包实测仅 14 个成员，数量不符。
- 原 MD 将 7,246 B 的 configurationR.js 定为真正的窃密载荷，并描述 slice(1)+Base64、Darwin/Linux/Windows 三分支、setInterval(…,6e5) 周期扫描及 Keychain/Login Data 窃取；ground_truth 未给出该文件任何大小、哈希或内容字符串，全部细节不可复核（对应初筛 E2-UNEXTRACTED-ZIP）。
- 原 MD 称监听 localhost:7000 并引用 Uniswap Auto Router 合约 0x68b3465833fb72a70ecdf485e0e4c7bd8665fc45，ground_truth 的 bot.js 片段/urls 与 index.html 均未见该端口号与合约地址，无法印证。
<!-- CLAUDE_AUDIT_END -->
