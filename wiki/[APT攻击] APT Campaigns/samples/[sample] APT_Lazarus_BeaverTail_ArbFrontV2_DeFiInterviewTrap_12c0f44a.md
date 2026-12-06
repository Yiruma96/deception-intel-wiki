---
title: "[sample] APT_Lazarus_BeaverTail_ArbFrontV2_DeFiInterviewTrap_12c0f44a（朝鲜Lazarus BeaverTail DeFi前端面试陷阱arb_front_v2.zip：8.50MB含钱包窃密模块诱骗Web3工程师npm运行即失陷）"
category: APT攻击
platform: CrossPlatform/Archive
family: Lazarus-BeaverTail
sha256: 12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee
archive_sha256: e155ace18aec61c0633d1fce4ed4a5e6c6a86ec7522e7e8b1e69fc663cbc5936
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\12c0f44a931b9d0d\12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - web3_developer_interview_repo_supply_chain
  - nodejs_npm_preinstall_credential_stealer
coercion_mechanisms:
  - fictitious_arbitrum_defi_frontend_coding_assessment_lure
evasion_techniques:
  - 8_50mb_legitimate_looking_frontend_repo_zip
  - embedded_wallet_extension_stealer_in_js_codebase
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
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
