---
title: "[sample] APT_Lazarus_BeaverTail_ICO_MaliciousCRXExtension_1c905fa3（朝鲜Lazarus BeaverTail实样Shared with you ICO.zip.crx：479KB伪装ICO共享包的恶意Chrome扩展定向窃取Web3钱包与凭据）"
category: APT攻击
platform: Cross-Platform
family: Lazarus-BeaverTail
sha256: 1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25
archive_sha256: fdb1dc4a336bef559ea431bacdf1a7a42faf31bbf6d7cca9a2eb16fe88e27359
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1c905fa3a108f4c9\\1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["malicious_npm_supply_chain_project", "nodejs_infostealer_loader", "web3_fake_recruitment_lure"]
coercion_mechanisms: ["fake_web3_developer_interview_lure", "shared_project_archive_trust"]
evasion_techniques: ["base64_xor_string_obfuscation", "benign_react_scaffold_blending"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] APT_Lazarus_BeaverTail_ICO_MaliciousCRXExtension_1c905fa3（朝鲜Lazarus BeaverTail实样Shared with you ICO.zip.crx：479KB伪装ICO共享包的恶意Chrome扩展定向窃取Web3钱包与凭据）

> **一句话画像**：朝鲜 **Lazarus（Contagious Interview）** 标志性多端窃密行动 **`BeaverTail`** 实样 **`Shared with you ICO.zip.crx`**（479.4 KB）：跳出传统桌面可执行文件，采用跨平台 **Chrome 恶意扩展包（`.crx`）** 并通过 `.zip.crx` 双后缀伪装成共享 ICO 区块链项目资料包，诱骗 Web3 开发者在浏览器开发者模式加载后直接窃取 MetaMask/Phantom 钱包扩展存储、浏览器 Cookie 与明文密码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `CrossPlatform/CRX` / `Lazarus-BeaverTail` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Shared with you ICO.zip.crx` / `2023-12-22` / `479,409` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `BeaverTail, Lazarus, zip` |
| 本地解包实体路径 | [1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1c905fa3a108f4c9/1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1c905fa3a108f4c9\1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip`) |
| 本地加密归档包（密码 `infected`） | [1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip`) |
| 挂载主事件档案 | [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **本库首份真实落盘朝鲜 APT 恶意浏览器扩展 `.crx` 实样**：补充了跨平台浏览器扩展这一脱离 OS 原生可执行格式的窃密攻击面——同一份 `.crx` 无需重编译即可同时攻陷 macOS 与 Windows 受害者。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`malicious_chrome_crx_extension, web3_developer_interview_supply_chain`
  - 诱导/胁迫机制：`shared_with_you_ico_project_lure, browser_extension_sideload_install_coercion`
  - 规避与对抗特征：`double_extension_zip_crx_chrome_extension, cross_platform_browser_extension_evades_os_av`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：审计所有非 Chrome Web Store 官方商店来源的 `.crx` 及解压扩展目录，重点拦阻同时申请 `<all_urls>`/`cookies`/`webRequest` 并访问主流钱包扩展数据的未签名扩展。
  - **HSDR（高敏行为识别）**：拦截浏览器侧载非商店扩展后向未知节点回传 Cookie 与钱包 Vault。
  - **page-tagger / 3B-Agent**：在假面试/合作对话引导开启浏览器开发者模式加载 `.crx` 时立即触发高危社交工程阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 恶意载荷是 src/config.js 中可解 base64+XOR 混淆的明文 Node.js 脚本，SG 静态层可提取其混淆后编码的字符串与 require 调用链，因此保留 SG；不过该样本并不是原报告所称的 CRX 扩展二进制，SG 的静态检测目标需要改为禁用 npm 供应链脚本。
- **落盘二进制精确校验**：`SHA-256 = 1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1c905fa3a108f4c9/1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25.zip)

**实证复核摘要**：本地实测样本为 479,409 字节 ZIP（SHA-256 `1c905fa3...`），解包 32 个成员为完整 React CRA 工程，与原报告所称 `.crx` Chrome 恶意扩展不符。恶意性集中于 6,504 字节的 `src/config.js`：该文件以 base64 加单字节 XOR 双重混淆字符串，并调用 `os`、`path` 等 Node 内置模块，符合假 Web3 招聘或项目诱导开发者本地运行 npm 工程的静默窃密加载器形态。其余文件（含 `public/index.html`）均为无恶意外链的干净脚手架，不存在假密码框或网页钓鱼 UI。由于尚未完成全量反混淆与动态验证，原报告所述钱包扩展、Cookie 与明文密码窃取目前无法由现有字节证据坐实，子赛道应从恶意 CRX 扩展重分类为 npm 供应链静默窃密投递。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 为 `1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25`，magic `504b0304`（PK ZIP），体积 479,409 字节，解包共 32 个成员，构成 `package.json` + `public/` + `src/` 的标准 React CRA 工程。
- `src/config.js`（6,504 字节，SHA-256 `40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797`）以 `Buffer.from(...,"base64")` 叠加单字节 XOR 解混淆字符串，并调用 `require("os")`/`require("path")` 等 Node 内置模块，符合面向开发者本地运行环境的混淆窃密加载器。
- `public/index.html`（1,696 字节）为干净的 CRA 模板，仅引用 `hxxps://developers[.]google[.]com/web/fundamentals/web-app-manifest/` 官方文档注释，未发现钓鱼框或恶意外链；恶意逻辑被隔离在 `src/config.js` 中。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告将样本定性为恶意 `.crx` Chrome 扩展（`.zip.crx` 双后缀、浏览器开发者模式侧载）；实测 magic 为 `504b0304` 的普通 ZIP，解包 32 个成员为完整 React CRA 工程（package.json、public/、src/），无 CRX3 `Cr24` 头，也无扩展 manifest（`public/manifest.json` 实为 PWA manifest）。
- 原报告称窃取 MetaMask/Phantom 钱包扩展存储、浏览器 Cookie 与明文密码；ground_truth 仅证实 `src/config.js` 含 base64+XOR 混淆的 Node 代码与 `require` 链，未见任何钱包路径、Cookie 数据库或凭据文件的字符串证据。
- 原报告将 `page-tagger` 列为可解层，但 `public/index.html` 为无外链的干净 CRA 引导页（仅 “NFT Platform on Sui” 描述），不含假密码弹窗、登录框等诱骗 UI，页面标签层实际无攻击面可用。
- `archive_sha256`、首次捕获日期 `2023-12-22`、MalwareBazaar 标签等元数据无法由本地字节复核，只有 479,409 字节体积与落盘 SHA-256 与实测一致。
<!-- CLAUDE_AUDIT_END -->
