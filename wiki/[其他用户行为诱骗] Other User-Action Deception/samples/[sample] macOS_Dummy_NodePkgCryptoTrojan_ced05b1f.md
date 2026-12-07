---
title: "[sample] macOS_Dummy_NodePkgCryptoTrojan_ced05b1f（OSX.Dummy 35.4MB Node.js/pkg封装加密社区木马：终端诱跑+代理劫持+钱包凭据窃密）"
category: 密码框诱导
platform: macOS
family: OSX.Dummy
sha256: ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953
archive_sha256: bab793de85b0c5791884df869903ac2ec40ed00909defcdd0041e9935711fa07
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ced05b1f429ade70\\script"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Dummy.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["unsigned_x86_64_macho", "35mb_binary_bloat_payload"]
coercion_mechanisms: ["unverified_terminal_execution_lure"]
evasion_techniques: ["no_extractable_certificates", "no_plaintext_behavior_strings", "oversized_35mb_payload"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地字节中 bin_beh 与 bin_certs 均为空，35,423,119 字节的 64 位 x86_64 Mach-O 无任何可落地静态规则的明文行为串，故剔除 SG 层。
- **落盘二进制精确校验**：`SHA-256 = ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ced05b1f429ade70/script)

**实证复核摘要**：本地实体为 35,423,119 字节、magic `cffaedfe` 的无证书 x86_64 Mach-O，哈希与报告一致，但 `bin_beh` 为空，静态提取未获得任何明文行为串，钱包窃密、代理劫持、LaunchDaemon 持久化与内嵌 Node.js 模块树均无法在本地字节层复核。样本位于「密码框诱导」目录，却无假密码框、网页登录框或银行覆盖层等 UI 证据，按现有证据只能界定为无界面后台窃密木马载荷，建议改归 `silent_infostealer_dropper` 子赛道。静态分析边界为不透明二进制，现阶段只能依赖 HSDR 与 3B-Agent 行为层。

**本地磁盘实测证据锚点**：
- 本地实体 `script` 实测 SHA-256 为 `ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953`，大小 35,423,119 字节，与 MD 完全一致。
- 文件头 magic `cffaedfe07000001` 可确认为 64 位 x86_64 Mach-O；`bin_certs` 为空，未提取到任何签名证书。
- `bin_beh` 为空数组，本地静态提取未获得任何明文行为字符串（无 URL、无路径、无模块名），静态行为边界为不透明二进制。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称的静态高敏命中（browser_or_wallet_theft、dns_or_proxy_hijack、launchd_persist）及内嵌 Node.js 模块树，在 ground_truth 中无任何对应字符串（bin_beh 为空），全部无法复核。
- MD 将 SG 列为可命中层，但本地无明文特征可支撑静态规则，属对不透明二进制的能力高估。
- MD 将样本归入「密码框诱导」，但 ground_truth 无任何假密码框、网页登录框或银行覆盖层证据，赛道定义与样本形态不符。
- MD 标题称 Node.js/pkg 封装，ground_truth 只能确认 64 位 Mach-O 与体积，封装结构与运行时类型未获验证。
<!-- CLAUDE_AUDIT_END -->
