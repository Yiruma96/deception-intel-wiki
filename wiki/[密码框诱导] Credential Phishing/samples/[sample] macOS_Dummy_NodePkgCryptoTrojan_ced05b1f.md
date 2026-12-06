---
title: "[sample] macOS_Dummy_NodePkgCryptoTrojan_ced05b1f（OSX.Dummy 35.4MB Node.js/pkg封装加密社区木马：终端诱跑+代理劫持+钱包凭据窃密）"
category: 密码框诱导
platform: macOS
family: OSX.Dummy
sha256: ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953
archive_sha256: bab793de85b0c5791884df869903ac2ec40ed00909defcdd0041e9935711fa07
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ced05b1f429ade70\script"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Dummy.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_terminal_curl_pipe_lure
  - macos_node_pkg_bundled_trojan
coercion_mechanisms:
  - crypto_slack_telegram_admin_script_lure
evasion_techniques:
  - 35mb_nodejs_pkg_binary_bloat
  - launchd_persistence_and_proxy_hijack
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_Dummy_NodePkgCryptoTrojan_ced05b1f（OSX.Dummy 35.4MB Node.js/pkg封装加密社区木马：终端诱跑+代理劫持+钱包凭据窃密）

> **一句话画像**：Patrick Wardle 披露的 `OSX.Dummy` 实测二进制（`script`，35.4 MB x86_64）：攻击者在加密货币社群冒充管理员诱导 Mac 用户在终端执行脚本绕过 Gatekeeper，投放打包完整 Node.js 运行时的巨型载荷实现钱包凭据窃密、代理篡改与 LaunchDaemon 驻留。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953` |
| 归档包 SHA-256 | `bab793de85b0c5791884df869903ac2ec40ed00909defcdd0041e9935711fa07` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.Dummy` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Dummy/script` / `35,423,119` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `browser_or_wallet_theft, dns_or_proxy_hijack, launchd_persist` |
| 本地解包实体路径 | [script](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ced05b1f429ade70/script) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ced05b1f429ade70\script`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Dummy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Dummy.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Dummy.zip`) |
| 挂载主事件档案 | [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |

## 2. 实际攻击手法与静态逆向实证

- **35 MB Node.js 膨胀伪装实证**：内嵌完整 Node.js 模块树（如 `node-inpath`），无开发者签名，命中 `browser_or_wallet_theft`、`dns_or_proxy_hijack`、`launchd_persist`，是当今“终端粘贴运行 + 巨型运行时打包”手法的早期经典原型。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_terminal_curl_pipe_lure, macos_node_pkg_bundled_trojan`
  - 诱导/胁迫机制：`crypto_slack_telegram_admin_script_lure`
  - 规避与对抗特征：`35mb_nodejs_pkg_binary_bloat, launchd_persistence_and_proxy_hijack`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
