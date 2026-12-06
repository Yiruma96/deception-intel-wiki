---
title: "[sample] ClickFix_macOS_2026Mar_Oauth3API_ShToDMG_636fa90a（2026-03-21 macOS ClickFix Shell转DMG实样Oauth3API.dmg：221KB借Web3 OAuth API认证诱骗终端命令拉取并挂载恶意镜像）"
category: ClickFix
platform: macOS/DMG
family: ClickFix-macOS-DMG
sha256: 636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761
archive_sha256: 85f229c5f471cc38bc07689383e9436d5ecd772bdb7e2aaef591e4042dfd98eb
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\636fa90aebab9853\636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - clickfix_macos_terminal_to_dmg_chain
  - web3_oauth_api_developer_lure
coercion_mechanisms:
  - fake_oauth3_api_verification_terminal_paste_lure
evasion_techniques:
  - clickfix_sh_curl_hdiutil_silent_dmg_mount
  - 221kb_minimal_unsigned_oauth3api_dmg
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] 假验证页识别macOS诱导终端粘贴命令投递MacSync与AMOS.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] ClickFix_macOS_2026Mar_Oauth3API_ShToDMG_636fa90a（2026-03-21 macOS ClickFix Shell转DMG实样Oauth3API.dmg：221KB借Web3 OAuth API认证诱骗终端命令拉取并挂载恶意镜像）

> **一句话画像**：**2026-03-21** 捕获的 **macOS 端 `ClickFix-sh-dmg` 链路实样 `Oauth3API.dmg`**（221.3 KB 无公证 DMG）：结合了网页端 ClickFix 剪贴板终端粘贴与传统 DMG 载体——先借假 Web3 `Oauth3API` 验证页诱骗 Mac 开发者在 Terminal 粘贴 Shell 命令静默下载、剥离 `com.apple.quarantine` 并经 `hdiutil` 挂载该 221 KB 镜像，彻底绕开浏览器下载触发的 Gatekeeper 拦截弹窗。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `macOS/DMG` / `ClickFix-macOS-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Oauth3API.dmg` / `2026-03-21` / `221,285` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `ClickFix-sh-dmg, dmg` |
| 本地解包实体路径 | [636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/636fa90aebab9853/636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\636fa90aebab9853\636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.dmg`) |
| 本地加密归档包（密码 `infected`） | [636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.zip`) |
| 挂载主事件档案 | [[[事件] 假验证页识别macOS诱导终端粘贴命令投递MacSync与AMOS]] |

## 2. 实际攻击手法与静态逆向实证

- **`ClickFix-sh-dmg` 跨机制融合实证**：此前 ClickFix 多直接下载明文 AppleScript 或 Mach-O，2026 年春季演进出“终端粘贴 Shell 命令静默拉取并 `hdiutil attach` 挂载无隔离属性 DMG”的新复合形态，将本库 `ClickFix` 实测样本正式扩展至 **8 份**（覆盖 Windows/Web/macOS 全端）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`clickfix_macos_terminal_to_dmg_chain, web3_oauth_api_developer_lure`
  - 诱导/胁迫机制：`fake_oauth3_api_verification_terminal_paste_lure`
  - 规避与对抗特征：`clickfix_sh_curl_hdiutil_silent_dmg_mount, 221kb_minimal_unsigned_oauth3api_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无公证、体积仅 221 KB 的 `Oauth3API.dmg` 镜像并纳入 `clickfix-detector` 跨平台规则集。
  - **HSDR（高敏行为识别）**：实时阻断由 Terminal 手动粘贴执行的 `curl + xattr -c + hdiutil attach` 静默挂载运行链。
  - **page-tagger / 3B-Agent**：在假 `Oauth3API` 验证网页引导复制终端命令瞬间前置截断。
