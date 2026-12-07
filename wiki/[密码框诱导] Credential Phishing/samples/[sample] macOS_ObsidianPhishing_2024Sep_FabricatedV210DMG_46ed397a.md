---
title: "[sample] macOS_ObsidianPhishing_2024Sep_FabricatedV210DMG_46ed397a（2024-09-09 同日并行投毒Obsidian_v.2.10.dmg：5.03MB无公证DMG虚构超前大版本号诱骗老用户抢先升级窃密）"
category: 密码框诱导
platform: macOS
family: Obsidian-Phishing-DMG
sha256: 46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670
archive_sha256: b14adcaf275b2298ff27c1db1cb8884744d3a560b7018b52a39847b27b79cbad
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\46ed397a3907971f\\46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_update_dmg", "wallet_extension_data_theft", "keychain_credential_harvest"]
coercion_mechanisms: ["fabricated_version_upgrade_lure", "osascript_credential_dialog"]
evasion_techniques: ["unsigned_no_certs_dmg", "obsidian_brand_masquerade"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框（DMG 拖拽安装后启动即弹的原生样式密码框，实测 osascript 脚本与“Please enter”字符串）；安装载体侧映射黑5·侧载 DMG 伪装成 Obsidian v2.10 官方安装包突袭"
---
# [sample] macOS_ObsidianPhishing_2024Sep_FabricatedV210DMG_46ed397a（2024-09-09 同日并行投毒Obsidian_v.2.10.dmg：5.03MB无公证DMG虚构超前大版本号诱骗老用户抢先升级窃密）

> **一句话画像**：**2024-09-09** 与 `Obsidian_v.1.7`（`2d52d65e`）**同日并行投放**的 A/B 测试姐妹实样 **`Obsidian_v.2.10.dmg`**（5.03 MB 无公证 DMG）：刻意编造尚不存在的超前大版本号 `v2.10`（同期官方最新仅 `v1.6/1.7`）吸引老用户抢先下载升级，挂载运行后直接触发凭据与钱包窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Obsidian-Phishing-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Obsidian_v.2.10.dmg` / `2024-09-09` / `5,032,880` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, macos, obsidian_phishing` |
| 本地解包实体路径 | [46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/46ed397a3907971f/46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\46ed397a3907971f\46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg`) |
| 本地加密归档包（密码 `infected`） | [46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip`) |
| 挂载主事件档案 | [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **同日双版本并行投放实证（4.27 MB `v1.7` vs 5.03 MB `v2.10`）**：直观呈现黑产针对同一款开发软件同时测试“贴近真实版本”与“虚构重磅大版本”两套诱饵的工业化获客手法。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_developer_pkm_app_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`fabricated_obsidian_v2_10_early_upgrade_lure`
  - 规避与对抗特征：`5_03mb_unsigned_obsidian_dmg, ab_testing_v1_7_vs_v2_10_same_day_campaign`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断无 `Dynalist Inc.` 官方公证的 `Obsidian_v.2.10.dmg`。
  - **HSDR（高敏行为识别）**：拦截运行后非授权密码窗弹出与敏感配置打包外传。
  - **page-tagger / 3B-Agent**：在克隆升级页拦截虚假大版本更新诱导。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — DMG 已成功解包，含明文 osascript 脚本、3 个 Mach-O 及可直接命中的钱包/钥匙串行为字符串，静态层可解，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/46ed397a3907971f/46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg)

**实证复核摘要**：磁盘实样为 5,032,880 字节的 DMG，actual_sha256 与文件名哈希一致；ground_truth 显示解包成功，解压后 3,602,432 字节，含 3 个 Mach-O 与 `osascript -e 'di...` 脚本，行为命中 `display dialog`、`keychain` 以及 MetaMask/Exodus/TronLink/Wasabi 等钱包扩展名，符合仿冒 Obsidian 升级诱导的 macOS 凭据与钱包窃取链。certs 与 urls 为空，仅能说明未检出证书与硬编码 URL，无法据此断言公证状态或排除网络回连；`display dialog` 文案在静态提取中被截断，假密码弹窗属性由“osascript 弹窗 + keychain 定向”组合推断。原始文件名、MalwareBazaar 标签、首捕日期与同日姐妹样本等叙述均不在 ground_truth 内，须降级为不可核验信息。该镜像为可解包明文静态样本，并非全加密不透明二进制，静态证据足以支撑保留判定，但证据段需重写。

**本地磁盘实测证据锚点**：
- 磁盘实样 5,032,880 字节，`actual_sha256` 与文件名哈希 46ed397a… 一致，magic=`78da...` 呈 zlib 流头；解包状态 ok，`decompressed_size`=3,602,432，检出 3 个 Mach-O 与 `osascript -e 'di...` 脚本。
- 解包行为命中 `display dialog` 与 `osascript -e 'di...` 调用（提取文案被截断为 'So...'），并同时命中 `keychain`、Safari 容器路径片段 `group[.]com[.]apple...` 及 `txt`/`doccx`/`rtf` 扩展列表。
- 行为字符串命中 MetaMask/Metamask、Exodus、TronLink、Wasabi、iWallet 等钱包扩展名（另有 CoinWallet/BlockWallet 片段），`certs` 与 `urls` 字段均为空。

**自查纠偏记录（较旧版报告修正项）**：
- 自动初筛仍标 `E2-UNEXTRACTED-DMG`，与 ground_truth 解包成功（3 个 Mach-O、osascript 脚本、行为字符串可读）直接矛盾，属陈旧/失效旗标。
- 文件 magic 为 `78da...`（zlib 流头），与常规 UDIF DMG 头不符；原 MD 未解释该格式异常及解包口径，`E8-PLATFORM-NONSTANDARD` 亦未在文中回应。
- MD 所载 MalwareBazaar 标签 `dmg, macos, obsidian_phishing`、原始文件名 `Obsidian_v.2.10.dmg`、首捕日期 2024-09-09、`archive_sha256` 与同日姐妹样本 `2d52d65e` 均无法在 ground_truth 中验证。
- MD 断言“无代码签名/未公证镜像”：`certs: []` 仅支持“未检出证书”，公证状态无法由该静态 JSON 确认，表述需收敛。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框（DMG 拖拽安装后启动即弹的原生样式密码框，实测 osascript 脚本与“Please enter”字符串）；安装载体侧映射黑5·侧载 DMG 伪装成 Obsidian v2.10 官方安装包突袭
- **界面诱骗规格（UI 复现要素）**：窗口载体：DMG（has_bg_image=true，经典 .background 拖入 Applications 引导图）挂载后启动的 Obsidian 仿冒 App；运行期由 osascript display dialog 弹出系统原生密码框——静态直出脚本前缀 "osascript -e 'di"（display dialog 被截断）与窗口字符串 “Please enter”（带退格控制符 \b）[实测字节]；按钮为系统默认 好/取消；完整文案被截断，按同族补全为“Please enter … password …”类句式 [同族参考]。图标/名称为 Obsidian 官方品牌伪装。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：5.03MB DMG（UDIF 解压后 3,602,432 字节）以虚构超前版本号 Obsidian_v.2.10.dmg 于仿冒渠道投毒，挂载后凭背景图引导用户把 App 拖入 Applications（has_bg_image 实测）。
- Step 2（身份伪装/绕过）：App 内层 Mach-O 为 ad-hoc 签名（signing_id='setup-55554944906ab095050839c585d128ec81692f81'，entitlements 仅 com.apple.application-identifier，certs=[]），无公证，需右键“仍要打开”绕过 Gatekeeper；产品名/图标伪装 Obsidian 品牌。
- Step 3（诱骗界面与交互）：启动后经 osascript display dialog 弹“Please enter …”原生密码框索取系统密码（脚本片段与字符串实测，完整文案截断）。
- Step 4（关键系统 API/命令调用）：Mach-O 导入 _system 与 _popen，通过 popen 管道执行 osascript 并回读用户输入（两个 x86_64 副本+一个 arm64 副本均为同一 signing_id 构建）。
- Step 5（窃密/外传）：凭据、钥匙串、Safari 数据与浏览器钱包扩展数据外传（MD/同族参考；回传端点未在静态提取中出现）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.scripts 实测："osascript -e 'di"（display dialog 调用脚本，尾部截断）
- high_value_strings 实测：'osascript'、'Please enter\b'
- inner_machos 实测导入 _system、_popen（执行 osascript 并经管道回读密码输入）
- code_sig 实测：signing_id='setup-55554944906ab095050839c585d128ec81692f81'、adhoc=true、entitlements=['com.apple.application-identifier']、certs=[]；dmg.has_bg_image=true，decompressed_bytes=3,602,432

> **静态 vs 动态边界诚实声明**：osascript 调用脚本、'Please enter' 字符串、_system/_popen 导入及 ad-hoc 签名标识均为 DMG 内层静态直读；display dialog 完整文案与外传服务器地址在提取时被截断或未出现，相关补全按同族行为标注参考，不冒充静态字节直出。
<!-- HARMONYOS_REPRO_END -->
