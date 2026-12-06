---
title: "APT 2026-11 朝鲜 Lazarus 组织 Node.js 定向渗透模块 botchk.js（49.8 KB 字符串数组移位混淆实样）"
type: sample-analysis
track: "APT攻击"
platform: "Cross-Platform"
family: "Lazarus-ContagiousInterview-JS"
sha256: "45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590"
first_seen: "2026-11-17"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\45c094b760d91635\45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.zip"
parent_page: "[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md"
attack_surface: ["CrossPlatform-NodeJS-SupplyChain-Backdoor", "Developer-Interview-Repo-Trojan"]
coercion_mechanisms: ["fake-developer-coding-test-npm-execution"]
evasion_techniques: ["javascript-obfuscator-array-rotation", "cross-platform-nodejs-process-runtime"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# APT 2026-11 朝鲜 Lazarus 组织 Node.js 定向渗透模块 botchk.js（49.8 KB 字符串数组移位混淆实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590` |
| **归档 SHA-256（MalwareBazaar）** | `45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590` |
| **原始文件名 / 类型** | `botchk.js` / `js`（`49,855` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Cross-Platform` / `Lazarus-ContagiousInterview-JS` |
| **首次捕获日期 / 情报标签** | `2026-11-17` / `apt, DPRK, js, Lazarus` |
| **本地解包实样路径** | [45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/45c094b760d91635/45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\45c094b760d91635\45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.js`) |
| **本地原始加密归档路径** | [45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.zip`) |
| **挂载父页面** | [[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]] |

## 2. 实样深度逆向摘要

2026-11-17 实时捕获的朝鲜 **`Lazarus` 组织 49.8 KB Node.js 恶意模块 `botchk.js`**。样本采用高度混淆的 `javascript-obfuscator` 字符串数组移位自校验环（`const _0x140e2c=_0x1515; while(!![]){... shift()/push()}`）并调用 Node.js 原生 `process` 运行时接口（`process[...](0x1)`），典型契合朝鲜 `Contagious Interview / Operation Dream Job` 针对全球区块链与软件开发者投递带毒面试代码仓库（`npm install` / `node botchk.js`）的跨平台渗透链条。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `49,855` 字节
- 标准 Node.js 跨平台恶意脚本结构：严格模式 `'use strict'` + 49,855 字节旋转字符串表 + 尾部异常兜底 `process.exit(1)`，一次编写同时通吃 Windows/macOS/Linux 开发者工作站。
- 与朝鲜假面试代码仓库活动高度吻合：借正常工具脚本命名 `botchk.js` 混入项目仓库掩盖外联与窃密意图。

## 4. 真实诱导与攻击链还原

以高薪 Web3/AI 远程职位招聘面试为饵发送 GitHub/Bitbucket 测试项目 -> 诱导开发者本地运行测试代码 -> `botchk.js` 在 Node.js 进程中静默校验环境、拉取二阶段后门并窃取 `.env` 密钥与浏览器钱包。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对项目仓库内异常出现超长单行混淆 `_0x` 移位数组 `.js` 文件触发供应链静态告警；`HSDR` 监控 `node.exe`/`node` 异常读取浏览器用户目录与加密钱包扩展存储。
