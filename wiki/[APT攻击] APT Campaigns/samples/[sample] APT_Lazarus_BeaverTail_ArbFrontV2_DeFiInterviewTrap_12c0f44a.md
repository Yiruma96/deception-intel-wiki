---
title: "[sample] APT_Lazarus_BeaverTail_ArbFrontV2_DeFiInterviewTrap_12c0f44a（朝鲜Lazarus BeaverTail DeFi前端面试陷阱arb_front_v2.zip：8.50MB含钱包窃密模块诱骗Web3工程师npm运行即失陷）"
category: APT攻击
platform: Cross-Platform
family: Lazarus-BeaverTail
sha256: 12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee
archive_sha256: e155ace18aec61c0633d1fce4ed4a5e6c6a86ec7522e7e8b1e69fc663cbc5936
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\12c0f44a931b9d0d\\12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["web3_developer_recruitment_lure", "fake_defi_frontend_repository"]
coercion_mechanisms: ["fake_recruiter_coding_interview_lure"]
evasion_techniques: ["legitimate_looking_react_defi_project", "multi_file_archive_noise"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_Lazarus_BeaverTail_ArbFrontV2_DeFiInterviewTrap_12c0f44a（朝鲜Lazarus BeaverTail DeFi前端面试陷阱arb_front_v2.zip：8.50MB含钱包窃密模块诱骗Web3工程师npm运行即失陷）

> **一句话画像**：朝鲜 **Lazarus（Contagious Interview）** 经典研发面试供应链陷阱实样 **`arb_front_v2.zip`**（8.50 MB，静态直接命中 **`wallet`** 钱包窃密目标）：高度仿造 Arbitrum DeFi 前端项目代码库，通过 LinkedIn 假招聘官以“30 分钟前端代码审查/调试面试题”诱骗 Mac/Windows 全栈与 Web3 工程师解压并执行 `npm install` / `npm start`，在启动本地预览瞬间静默运行内嵌 **`BeaverTail`** 窃取浏览器加密钱包、钥匙串与环境变量密钥。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `CrossPlatform/Archive` / `Lazarus-BeaverTail` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `arb_front_v2.zip` / `2023-12-22` / `8,501,489` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `BeaverTail, Lazarus, zip` |
| 本地解包实体路径 | [12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12c0f44a931b9d0d/12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\12c0f44a931b9d0d\12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip`) |
| 本地加密归档包（密码 `infected`） | [12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip`) |
| 挂载主事件档案 | [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **与 Wave 34 `Shared with you ICO.zip.crx`（`1c905fa3`）并列构成朝鲜 `BeaverTail` 双形态铁证**：一手以恶意 `.crx` 浏览器扩展投毒，一手以 8.5 MB 逼真前端代码库（`arb_front_v2.zip`）在研发终端 `npm` 运行阶段静默窃密。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web3_developer_interview_repo_supply_chain, nodejs_npm_preinstall_credential_stealer`
  - 诱导/胁迫机制：`fictitious_arbitrum_defi_frontend_coding_assessment_lure`
  - 规避与对抗特征：`8_50mb_legitimate_looking_frontend_repo_zip, embedded_wallet_extension_stealer_in_js_codebase`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在开发者打开陌生面试代码包前静态审计 `package.json` 钩子与高度混淆的远程 `eval`/钱包路径枚举模块。
  - **HSDR（高敏行为识别）**：实时阻断 `node`/`npm` 本地开发服务进程跨目录读取 Chrome/Brave 钱包扩展存储、macOS Keychain 与 `.ssh`/`.env` 以外的凭据资产。
  - **3B-Agent**：在招聘/外包私信发来未知代码压缩包要求立即本地运行时弹出供应链隔离沙箱建议。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 已核源码中的 wallet 等字符串均为正常 DeFi 钱包 UI 文案，未检出已证实的恶意代码或外链，SG 静态门控缺乏可验证信号，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12c0f44a931b9d0d/12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip)

**实证复核摘要**：实测确认该 ZIP（8,501,489 字节、337 个成员）是一个外观完整的 React/DeFi 前端工程，已核的 2 个顶层源码文件仅为普通界面代码，wallet 相关字符串属于正常的连接钱包与提现 UI 文案，未检出 C2 外链或可执行载荷。原报告『npm 运行即失陷』『静态直接命中钱包窃密』的表述超出当前取证范围——仅抽检 2/337 个文件，package.json 的 preinstall/postinstall 执行链未能证实。结合 MalwareBazaar MacLocal 来源及该家族针对 Web3 工程师的假面试招募手法，保留为 APT 攻击链样本具有合理性，但须改写证据口径，并将静态深度诚实界定为元数据加行为边界。

**本地磁盘实测证据锚点**：
- 磁盘实样为 ZIP（magic `504b0304`），8,501,489 字节，SHA-256 `12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee`，解包 337 个成员，顶层目录 `arb_front_v2_done (1)/`，含 `package.json`、`.env`、`public/`、`src/actions/` 等完整 React 工程结构。
- 已核大文件均为 React 源码文本（如 `src/components/Manage/index.js`，17,215 字节，magic `696d706f`），非 Mach-O/PE，未检出 URL 或证书，未见窃密逻辑。
- 该文件命中的仅为正常 DeFi 钱包 UI 文案（如 `Connnect Your Wallet`、`wallet-confirm`、`Enter the amount to withdraw your wallet[.]`），仅能证明其外观为仿真 Web3 前端，而非已证实的钱包窃密模块。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称『静态直接命中 wallet 钱包窃密目标』，但实测 wallet 字符串均为 DeFi 前端正常 UI 文案（连接钱包、填写地址、确认提现等），未见钱包插件窃密代码或外链。
- 原 MD frontmatter 的 archive_sha256=e155ace18aec… 与实测 SHA-256 12c0f44a… 不一致；本地磁盘仅有单个 ZIP，不存在可解释该差异的二次封装层。
- 自动初筛标记 E2-UNEXTRACTED-ZIP 属实：337 个成员仅抽检 2 个顶层 payload，package.json 及其 scripts 未读取，『npm install/npm start 触发窃密』的执行链在字节层未获证实。
- 『首次捕获 2023-12-22』与 MalwareBazaar 标签 BeaverTail/Lazarus/zip 属外部情报，无法由本地字节独立验证。
<!-- CLAUDE_AUDIT_END -->
