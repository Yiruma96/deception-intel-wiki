---
title: "[sample] macOS_PoseidonStealer_2024Aug_LauncherDMG_325KB_82bda195（2024-08-24 PoseidonStealer 325KB极简Launcher.dmg实样：与Odyssey共享Launcher.dmg通用壳模板窃密）"
category: 密码框诱导
platform: macOS
family: Poseidon
sha256: 82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393
archive_sha256: 0a1c837c6dc8602080ce716ac6643997af37e18f2909084bb7c90a387a745b3b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\82bda195fd4b7dff\\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["unsigned_macos_launcher_dmg", "embedded_macho_payloads"]
coercion_mechanisms: ["right_click_bypass_lure_unverified"]
evasion_techniques: ["unsigned_unnonarized_dmg", "no_plaintext_strings_extracted", "minimal_325kb_footprint"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框（Launcher 壳拉起内层 payload 后弹框）+ Gatekeeper·DMG 侧载安装绕过（带自定义背景图的挂载向导诱导拖拽至 Applications，再引导右键/仍要打开）。主赛道按方案 A 归密码框诱导"
---
# [sample] macOS_PoseidonStealer_2024Aug_LauncherDMG_325KB_82bda195（2024-08-24 PoseidonStealer 325KB极简Launcher.dmg实样：与Odyssey共享Launcher.dmg通用壳模板窃密）

> **一句话画像**：**2024-08-24** 捕获的 **`PoseidonStealer`** 轻量实样 **`Launcher.dmg`**（324.8 KB 无公证 DMG）：与 Wave 34 捕获的 2025-10 `OdysseyStealer` `Launcher.dmg`（`70dfe7b8`，285 KB）呈现几乎相同的体积区间与完全一致的通用交付名，印证同源俄语系 macOS 窃密器生态跨家族、跨年度复用轻量化 `Launcher.dmg` 外壳。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Poseidon` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Launcher.dmg` / `2024-08-24` / `324,761` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, PoseidonStealer` |
| 本地解包实体路径 | [82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/82bda195fd4b7dff/82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\82bda195fd4b7dff\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg`) |
| 本地加密归档包（密码 `infected`） | [82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发]] |

## 2. 实际攻击手法与静态逆向实证

- **跨家族 300 KB 级 `Launcher.dmg` 共性实证**：支撑 `SG` 建立针对外部下载无公证 `< 500 KB` 通用名 DMG 的高召回、低误报统一拦截基线。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_launcher_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`generic_launcher_dmg_right_click_bypass_lure`
  - 规避与对抗特征：`325kb_minimal_unsigned_poseidon_dmg, cross_family_launcher_dmg_template_reuse`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无 Apple 公证且体积仅 325 KB 的外部下载 `Launcher.dmg`。
  - **HSDR（高敏行为识别）**：拦截运行期假密码框循环校验与钥匙串/浏览器/钱包外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 虽成功解包并得到 3 个 Mach-O，但解包产物中 URL、脚本、plist 与行为字符串全部为空，属不透明编译二进制，SG 静态层无可读明文可判，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/82bda195fd4b7dff/82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg)

**实证复核摘要**：本地字节确认这枚 324,761 字节、无签名/未公证的 macOS DMG 可正常解包，解压出 1,726,464 字节空间与 3 个 Mach-O 可执行体；但解包产物的 plist、脚本、证书、URL 与行为字符串全部为空。原 MD 的 PoseidonStealer 家族归因、keychain/凭据窃取与右键绕过诱导均无法在本地明文中复现，只能视为外部情报标签而非字节证据；该样本属不透明（或被剥离字符串）的编译二进制载体，静态分析止于容器结构与 Mach-O 计数。因此 SG 明文静态层不可判，仅保留 HSDR 与 3B-Agent 的行为边界评估，并按其“启动器/投递壳、无任何可验证密码框 UI 证据”的实测形态，将密码框诱导子赛道降级重分类为静默窃密投递。若后续字符串恢复确认存在 osascript 假密码弹窗，应复核回 `ui_fake_password_modal`。

**本地磁盘实测证据锚点**：
- 本地实样 `82bda195…23393.dmg` 落盘在案，324,761 字节，SHA-256 与 MD 声明一致；文件头 `78 da 63 60 18 05 43 18` 呈 zlib 流特征，与解包侧 zlib 压缩块类型 0x80000005 相吻合。
- DMG 解包成功：解压后有效空间 1,726,464 字节，解出 3 个 Mach-O；但 plists=[]、scripts=[]、certs=[]、urls=[]、beh_hits=[]，无任何明文 URL、证书或行为串。
- `certs` 为空，无签名/公证证据，与 MD “无代码签名、未公证镜像”的陈述一致；但家族级行为（假密码弹窗、keychain 窃取、外联回传）在本地字节中完全不可见。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称 PoseidonStealer 家族与 keychain/凭据窃取行为，但本地解包 ground_truth 中 urls、beh_hits、plists、scripts 均为空数组，家族归因与窃密行为链无任何本地字节支撑，仅源于 MalwareBazaar 外部标签。
- 原 MD 将 SG 列为可解层，但 3 个 Mach-O 未提取到任何明文行为字符串，SG 静态判定缺乏可读证据，应以 HSDR/3B-Agent 行为边界为准。
- 自动初筛 E2-UNEXTRACTED-DMG 与实测不符：DMG 实际解包成功（types 含 0x2/0x80000005/0xffffffff，decompressed_size=1,726,464，macho_count=3）。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框（Launcher 壳拉起内层 payload 后弹框）+ Gatekeeper·DMG 侧载安装绕过（带自定义背景图的挂载向导诱导拖拽至 Applications，再引导右键/仍要打开）。主赛道按方案 A 归密码框诱导
- **界面诱骗规格（UI 复现要素）**：[实测字节] DMG 解包成功（解压后 1,726,464 字节），has_bg_image=true —— 带自定义背景图的 DMG 挂载界面，即典型「把图标拖进 Applications 文件夹」的安装向导视觉；[同族参考] 挂载后显示一个伪应用图标，用户双击 Launcher 无任何自有窗口，随即由 osascript 弹出「要打开该 App，请输入你的密码」类高仿系统鉴权框，按钮「始终允许/允许/拒绝」，取消即循环重弹

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [静态实证] 324,761 字节 Launcher.dmg，内嵌 3 个 Launcher 可执行体（2×x86_64 + 1×arm64），签名统一为 Launcher-555549444611765ef0414573a3a394806f9cafce，全部 ad-hoc；[同族参考] 经论坛/网盘/伪造官网投递。
- Step 2 (身份伪装/绕过): [静态实证] has_bg_image=true 的定制 DMG 挂载界面 + 325KB 极简体积；未公证未签名，依赖用户右键「打开」或「仍要打开」绕过 Gatekeeper；[同族参考] 与 Odyssey 共享同一套 Launcher.dmg 通用壳构建器（同源 builder）。
- Step 3 (诱骗界面与交互): [同族参考] DMG 挂载→拖拽安装→双击 Launcher→弹假系统密码框索要登录口令。
- Step 4 (关键系统API/命令调用): [静态实证] 三个内层 Mach-O 均只导入 `_system`（纯 C/C++ launcher，全部动作走 shell），sym_count=353/354，frameworks=[]，objc_classes=[]；[同族参考] system() 执行 osascript 弹框与 curl 下载 Poseidon 主载荷。
- Step 5 (窃密/持久化/外传): [同族参考] 主载荷窃取钥匙串/浏览器 Cookie/钱包并 LaunchAgent 持久化后外传；[静态实证] 仅能确认 Launcher 壳结构与统一临时签名。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG 解包成功：decompressed_bytes=1,726,464，has_bg_image=true（定制背景图安装向导）
- 内层 3 个 Mach-O 均导入 `_system`，sym_count=353/354，frameworks=[]，objc_classes=[]（纯 C/C++ 命令执行壳）
- 三份内层二进制签名一致：signing_id=Launcher-555549444611765ef0414573a3a394806f9cafce，adhoc=true，entitlements=[]（通用 Launcher 壳模板实证）
- 外层 sha256=82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393，325KB 极简体积 + 双架构 Launcher

> **静态 vs 动态边界诚实声明**：DMG 结构、定制背景图、三个内层 Launcher 的 `_system` 导入与统一临时签名均由本地字节直接证实；但内层 high_value_strings=[] 且 urls=[]，弹窗文案与实际窃密组件未在静态中显形，故按 Poseidon/Odyssey 共享 Launcher 壳的已知动态行为标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
