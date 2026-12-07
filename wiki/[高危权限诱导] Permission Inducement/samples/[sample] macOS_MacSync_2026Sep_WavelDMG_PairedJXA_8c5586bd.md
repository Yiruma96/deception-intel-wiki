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
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑5 侧载 + Gatekeeper 绕过：鸿蒙 PC 用 HAP 侧载包模拟「未签名安装包触发未知来源警告→用户右键/仍要打开强行安装」全流程；复刻 DMG 卷宗背景图图文引导（背景图作为 ArkUI 静态页还原：图标拖拽区 + 右键打开示意 + 设置路径文字），并在安装后由第二阶段拉起假 FDA 弹窗"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑5 侧载 + Gatekeeper 绕过：鸿蒙 PC 用 HAP 侧载包模拟「未签名安装包触发未知来源警告→用户右键/仍要打开强行安装」全流程；复刻 DMG 卷宗背景图图文引导（背景图作为 ArkUI 静态页还原：图标拖拽区 + 右键打开示意 + 设置路径文字），并在安装后由第二阶段拉起假 FDA 弹窗
- **界面诱骗规格（UI 复现要素）**：载体：862KB DMG 磁盘映像，卷宗内建自定义背景图（has_bg_image=true，实测字节）；背景图承担图文引导作用 [实测存在；图文内容同族参考]。伪装：仿冒桌面工具 Wavel（original_file_name=Wavel.dmg，实测）。逐字文案：[同族参考，pt_dossier attack_patterns=M1_DMG_GATEKEEPER_LURE] 背景图示意「将 Wavel 图标拖入 Applications 文件夹」；首次打开被 Gatekeeper 拦截时，引导「右键→打开」或「系统设置→隐私与安全性→仍要打开」。按钮/交互设计：应用内无自定义按钮，交互仅为拖拽安装 + 右键菜单；可在鸿蒙侧用「安装被拦截」对话框 +「仍要安装」按钮还原。边界：plists/scripts/inner_machos/dmg_strings 全部为空，静态无法提取任何逐字文案

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 从仿冒 Wavel 官网/钓鱼落地页下载 Wavel.dmg（original_file_name 实测为 Wavel.dmg），挂载后引导拖入 Applications
- Step 2 (身份伪装/绕过): 无公证无签名 DMG，利用 Gatekeeper 首次启动拦截界面，引导用户右键「打开」或「仍要打开」完成侧载；Dossier 的 M1_DMG_GATEKEEPER_LURE 明确标注此诱饵模式
- Step 3 (诱骗界面与交互): 背景图图文引导（拖拽 → 右键打开），降低用户对「无法验证开发者」提示的警觉
- Step 4 (关键系统API/命令调用): 容器内未提取到任何 Mach-O/脚本/plist，系统调用层静态不可见；[同族动态行为参考] MacSync 安装后由配套 JXA/AppleScript 阶段执行 osascript，引导 FDA 与密码弹窗
- Step 5 (窃密/持久化/外传): [同族动态行为参考] 父事件记载由后续 PairedJXA 阶段完成浏览器/钱包窃密并外传；本 DMG 内 dmg_strings 为空，静态不可证

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.status=ok，decompressed_bytes=1796096，has_bg_image=true（背景图图文诱导载体实证）
- dmg.plists=[] / scripts=[] / inner_machos=[] / dmg_strings=[]，容器内无任何明文载荷实体可提取
- pt_dossier match_type=exact_sha256（MB-c056，cluster_size=1），attack_patterns 含 M1_DMG_GATEKEEPER_LURE / M6_SYS_MASQUERADE_DELAY / M8_DOMINO_AND_HOST_INHERIT
- pt_dossier original_file_name=Wavel.dmg（仿冒桌面工具命名实证）

> **静态 vs 动态边界诚实声明**：DMG 容器可解、背景图存在、内层无明文载荷均是字节实证；但背景图文案的逐字内容与安装后「Paired JXA→FDA 诱导→窃密外传」整条链路不在该 862KB 容器内，全部依赖 exact_sha256 同族档案与父事件参考，已逐条标注 [同族参考]，未冒充静态直出。
<!-- HARMONYOS_REPRO_END -->
