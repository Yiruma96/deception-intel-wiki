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
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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
