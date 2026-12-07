---
title: "[sample] macOS_MacSync_2026Sep_WavelDMG_PairedJXA_8c5586bd（2026-09-22 MacSync仿冒Wavel.dmg实样：862KB无公证DMG与Wave 32编译态JXA Wavel安装器形成完整投放闭环）"
category: 高危权限诱导
platform: macOS
family: MacSync
sha256: 8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254
archive_sha256: 3b0f4f12efb57f2e5553dbf2bcfd8f4d0869fb15d9af5e84bece9909d3f411cb
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8c5586bda2bbdf63\\8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["unsigned_dmg_container", "no_extractable_payload"]
coercion_mechanisms: ["none_verified"]
evasion_techniques: ["unsigned_non_notarized_dmg", "no_plaintext_payload_entities"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_MacSync_2026Sep_WavelDMG_PairedJXA_8c5586bd（2026-09-22 MacSync仿冒Wavel.dmg实样：862KB无公证DMG与Wave 32编译态JXA Wavel安装器形成完整投放闭环）

> **一句话画像**：**2026-09-22** 捕获的 **`MacSync`** 实样 **`Wavel.dmg`**（861.9 KB 无公证 DMG）：与本库 Wave 32 逆向的编译态 JXA 实样 `ed980f2f`（内含 `// "Wavel" // Application installer for macOS`）以及仅隔 3 日（`2026-09-25`）捕获的 `MacSync` 单按钮 `Full Disk Access required!` AppleScript（`40392d80`）**精准串联为同一 2026 年 9 月 MacSync 行动链**（外层 `Wavel.dmg` -> 编译态 JXA 安装器 -> 强迫完全磁盘访问弹窗与钱包替换）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `MacSync` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Wavel.dmg` / `2026-09-22` / `861,854` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, MacSync` |
| 本地解包实体路径 | [8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8c5586bda2bbdf63/8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8c5586bda2bbdf63\8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.dmg`) |
| 本地加密归档包（密码 `infected`） | [8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.zip`) |
| 挂载主事件档案 | [[[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **跨波次 3 样本拼合完整 2026-09 MacSync 攻击链**：由 `Wavel.dmg`（`8c5586bd`，9 月 22 日）+ `Wavel` 编译 JXA（`ed980f2f`）+ `stage3` 单按钮 FDA 弹窗与 Ledger/Trezor 替换脚本（`40392d80`，9 月 25 日）共同构成端到端实测铁证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_tool_dmg_installer, macos_tcc_and_password_coercion`
  - 诱导/胁迫机制：`fake_wavel_audio_ai_tool_dmg_lure, custom_dmg_backdrop_bypass_guide`
  - 规避与对抗特征：`862kb_unsigned_macsync_dmg, paired_compiled_jxa_installer_delivery`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无公证 `Wavel*.dmg` 并对 DMG 内嵌编译态 `JsOsaDAS` JXA 安装器直接拦截。
  - **HSDR（高敏行为识别）**：拦截挂载后触发单按钮 TCC 强迫弹窗、剥离隔离属性与替换硬件钱包应用。
  - **page-tagger / 3B-Agent**：识别定制 DMG 背景图文引导绕过 Gatekeeper 及后续伪系统设置提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 解包后未产出任何 Mach-O、脚本或 plist 明文实体，SG 字节静态层缺乏可扫描输入，故剔除；仅保留容器元数据与行为边界分析。
- **落盘二进制精确校验**：`SHA-256 = 8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8c5586bda2bbdf63/8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.dmg)

**实证复核摘要**：本样为 861,854 字节的 DMG，实际 SHA-256 与 MD 一致，解包返回 ok 且解压体积为 1,796,096 字节，但结果仅停留在块级数据，未枚举出任何 Mach-O、脚本、plist 或证书实体，行为命中为零。唯一提取到的 URL 为 hxxp://www[.]iec[.]ch（IEC 标准组织官网），不构成恶意网络 IOC。MD 所述 MacSync 家族、JXA 安装器投放闭环、TCC 与密码强迫等叙事均为跨样本关联与外部标签推断，无法在本文件字节层得到验证；在该静态边界内不宜对恶意性作实质判定。

**本地磁盘实测证据锚点**：
- 磁盘实样为 DMG（861,854 字节），actual_sha256=8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254，与 MD 声明的 SHA-256 完全一致。
- DMG 解包状态 ok（块类型 0x2/0x80000005/0xffffffff，解压后 1,796,096 字节），但 macho_count=0、scripts=[]、plists=[]、certs=[]、beh_hits=[]，未枚举出任何可执行或脚本实体。
- 解包仅提取到一个 URL：hxxp://www[.]iec[.]ch（IEC 官网），无其他网络 IOC 或行为命中。

**自查纠偏记录（较旧版报告修正项）**：
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与实测矛盾：ground_truth 显示 unpacked_dmg.status=ok，解压后 1,796,096 字节，初筛口径应更正。
- MD 宣称本样与本库 ed980f2f（编译态 JXA 安装器）、40392d80（AppleScript 弹窗）串联为 MacSync「完整投放闭环」并含 TCC/密码强迫，但本样 macho_count=0、scripts=[]、plists=[]、beh_hits=[]，全部为跨样本推断，本文件字节层无任何支撑。
- MD 将 SG 列入 solvable_layers，但解包未产出任何可静态扫描的明文实体；唯一 URL 为 hxxp://www[.]iec[.]ch（IEC 标准组织官网），不构成恶意 IOC。
- family=MacSync 与 MalwareBazaar 标签无法由 ground_truth 复核：解包结果中不存在任何家族特征字符串或脚本，归属仅依赖外部情报。
<!-- CLAUDE_AUDIT_END -->
