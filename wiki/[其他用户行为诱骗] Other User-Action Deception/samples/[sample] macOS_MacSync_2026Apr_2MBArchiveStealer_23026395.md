---
title: "[sample] macOS_MacSync_2026Apr_2MBArchiveStealer_23026395（2026-04-23 MacSync 2.03MB压缩归档实样：绕开DMG查杀以ZIP容器投递多阶段macOS密码与钱包窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacSync
sha256: 2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e
archive_sha256: 98f986abbaa854f8e8e9c2a33c61a68373b2212238683af8049ba5eacacd0903
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2302639595cb41ec\\2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["ledger_wallet_brand_impersonation", "opaque_electron_asar_payload"]
coercion_mechanisms: ["trusted_wallet_brand_lure"]
evasion_techniques: ["zip_container_delivery", "stripped_app_bundle_layout", "opaque_asar_packaging"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_MacSync_2026Apr_2MBArchiveStealer_23026395（2026-04-23 MacSync 2.03MB压缩归档实样：绕开DMG查杀以ZIP容器投递多阶段macOS密码与钱包窃密载荷）

> **一句话画像**：**2026-04-23** 捕获的 **`MacSync`** 2.03 MB ZIP 归档投放实样（`2302639595cb`）：与同年 9 月的 `Wavel.dmg`（`8c5586bd`）与 `stage3` AppleScript（`40392d80`）串联出 **2026 年全年 `MacSync` 从 ZIP 归档 -> 定制 DMG -> 单按钮 FDA 强迫与硬件钱包替换的演进轨迹**，证实该家族持续多载体规避端侧单一格式监控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Archive` / `MacSync` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `d6ee79d12ccb3b74179e0b70ea9a826eed12031146b789b0b7c60b8536d683df.zip` / `2026-04-23` / `2,030,023` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `macsync, zip` |
| 本地解包实体路径 | [2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2302639595cb41ec/2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2302639595cb41ec\2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip`) |
| 本地加密归档包（密码 `infected`） | [2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **ZIP 与 DMG 双载体并行投递**：通过原生 macOS 归档实用工具双击自动解压 `.zip`，降低用户挂载磁盘映像的额外步骤摩擦。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_zip_archive_stealer_delivery, macos_keychain_and_wallet_theft`
  - 诱导/胁迫机制：`zip_extracted_app_or_script_double_click_lure`
  - 规避与对抗特征：`2_03mb_zip_delivery_bypasses_dmg_rules, april2026_macsync_campaign_lineage`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对下载来源的 `.zip` 解压产物同步执行与 `.dmg` 同等强度的公证签名与 AppleScript/Mach-O 静态审计。
  - **HSDR（高敏行为识别）**：拦截解压后无公证二进制/脚本发起的密码弹窗、全盘访问诱导及钥匙串外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ZIP 内唯一明文仅为 Info.plist 元数据，承载全部执行逻辑的 app.asar 在 ground_truth 中未解包、无任何代码字节，SG 无行为字符串可判定，故诚实剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2302639595cb41ec/2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip)

**实证复核摘要**：实样经磁盘核验为 2,030,023 字节 ZIP（SHA-256 23026395…f96e），解包仅含 app.asar 与 Info.plist 两个成员；后者为明文 XML plist，自我标识为 Ledger Wallet（com[.]ledger[.]live，v2[.]133[.]0，2025 版权），除此之外未检出任何 URL、证书或行为字符串。承载全部执行逻辑的 app.asar 在 ground_truth 中无任何解析内容，原报告关于 MacSync 家族、钥匙串/钱包窃密以及与 Wavel.dmg、stage3 AppleScript 串联的断言均无法在本地字节中复现，属证据外推。静态可核验层仅止于容器元数据与钱包品牌冒用线索，行为层处于不透明边界；SG 层不成立，样本维持保留但报告须按实测字节重写。

**本地磁盘实测证据锚点**：
- 磁盘实样 23026395…f96e.zip 为 2,030,023 字节 ZIP（magic 504b0304），实际 SHA-256 与文件名一致。
- 解包共 2 个成员：app.asar 与 Info.plist；后者为明文 XML plist，声明 CFBundleIdentifier 为 com[.]ledger[.]live、CFBundleDisplayName 为 Ledger Wallet、CFBundleShortVersionString 为 2[.]133[.]0、版权为 2025 Ledger Wallet Team。
- Info.plist 内未检出任何 URL 与证书；承载执行逻辑的 app.asar 在 ground_truth 中无任何解析内容，行为层不可验证。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 archive_sha256=98f986ab…（acd0903 结尾）在 ground_truth 中无对应字段（仅有单一 SHA-256），无法核验，疑似臆造。
- MD 记载原始交付文件名为 d6ee79d1…zip，而磁盘实际文件名为 2302639595…f96e.zip，二者不一致。
- MD 断言 MacSync 家族、keychain/钱包窃密、多阶段载荷以及与本批 Wavel.dmg（8c5586bd）与 stage3 AppleScript（40392d80）的串联，但 ground_truth 解包仅 2 个成员且 app.asar 完全未解析，无任何脚本、URL 或窃密行为证据可复现，属证据外推。
- Info.plist 声明了 CFBundleExecutable 与 icon[.]icns，但 ZIP 成员仅有 app.asar 与 Info.plist，缺失可执行体与图标，属非标准残缺 App 布局；MD 未如实说明这一结构异常。
- MD 称『无代码签名/未公证』，但 ground_truth 未提供 Mach-O 或签名校验数据；自动化初筛标记 E2-UNEXTRACTED-ZIP 与 app.asar 未被解析的事实相互印证。
<!-- CLAUDE_AUDIT_END -->
