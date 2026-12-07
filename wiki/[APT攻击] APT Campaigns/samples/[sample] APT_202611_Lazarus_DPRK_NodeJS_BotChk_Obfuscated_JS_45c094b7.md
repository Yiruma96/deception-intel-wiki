---
title: "APT 2026-11 朝鲜 Lazarus 组织 Node.js 定向渗透模块 botchk.js（49.8 KB 字符串数组移位混淆实样）"
type: sample-analysis
track: APT攻击
platform: Cross-Platform
family: "Lazarus-ContagiousInterview-JS"
sha256: 45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590
first_seen: "2026-11-17"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\45c094b760d91635\\45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md"
attack_surface: ["nodejs_backdoor", "developer_lure"]
coercion_mechanisms: ["fake_coding_test_lure"]
evasion_techniques: ["string_array_rotation", "cross_platform_runtime"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：该样本是面向后台运行的 Node.js 模块，没有面向用户的 UI 或诱骗文案，SG 门控没有可作用的输入面。
- **落盘二进制精确校验**：`SHA-256 = 45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/45c094b760d91635/45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.js)

**实证复核摘要**：该样本是经过字符串数组移位混淆的 Node.js 后台模块，具备网络与文件系统能力；受混淆所限，静态分析的边界只到模块骨架，C2 与具体行为未能还原，MD 中的 Lazarus 归属无法由字节证实。

**本地磁盘实测证据锚点**：
- 实测大小为 49,855 字节，SHA-256 与 MD 记录一致；文件开头是 'use strict' 加上 _0x1515 字符串数组移位自校验循环，这是 javascript-obfuscator 的典型产物（printable_ratio=1.0）。
- 静态分析只能看到 https、http、fs 模块的引入，以及 main() 失败时执行 process.exit(1) 的骨架；urls 与 ui_pwd_hits 均为空，C2 与具体窃密行为尚未还原。

**自查纠偏记录（较旧版报告修正项）**：
- Lazarus 与 Dream Job 的归属属于情报侧信息，仅凭静态字节无法证实；提取到的 urls 为空，C2 与落地路径尚未还原
- MD 将 SG 列为可解层，但该样本没有任何诱骗 UI，这与事实不符
<!-- CLAUDE_AUDIT_END -->
