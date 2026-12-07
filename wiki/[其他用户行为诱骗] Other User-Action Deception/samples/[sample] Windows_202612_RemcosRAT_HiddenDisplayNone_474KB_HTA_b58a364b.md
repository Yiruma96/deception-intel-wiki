---
title: "Windows 2026-12 RemcosRAT 全隐身 474 KB 混淆 HTA（display:none + 随机大小写标签 + String[fromCharCode] 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT-Stealth-HTA"
sha256: b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b58a364ba9749760\\b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["mshta_hta_execution", "rat_delivery"]
coercion_mechanisms: ["invisible_zero_ui_execution", "silent_auto_delivery"]
evasion_techniques: ["hidden_window_display_none", "fromcharcode_and_casing_obfuscation"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 RemcosRAT 全隐身 474 KB 混淆 HTA（display:none + 随机大小写标签 + String[fromCharCode] 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770` |
| **归档 SHA-256（MalwareBazaar）** | `b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770` |
| **原始文件名 / 类型** | `givingmebest.hta` / `hta`（`474,909` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `RemcosRAT-Stealth-HTA` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `hta, RAT, RemcosRAT` |
| **本地解包实样路径** | [b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b58a364ba9749760/b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b58a364ba9749760\b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.hta`) |
| **本地原始加密归档路径** | [b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 474 KB 隐身型 `RemcosRAT` `.hta` 实样 `givingmebest.hta`（同期见自动变异孪生 `Prodata.hta`）。样本通过 `<hta:APPliCAtiOn boRdEr="none" CapTION="nO" scroLL="no" shOwiNTaSkbAr="No"/>` 搭配 CSS `html,body{display:none}` 实现完全无窗口、无任务栏图标的静默运行，并对全部 HTML/Script 标签做随机大小写扰动，用 `String["fromC"+"harC"...]` 动态拼接解码 474 KB 载荷。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`hta` / `474,909` 字节
- **页面标题**：`LkmNdp`
- **静态检测标记**：`svg_script, hta_exec`
- 极致界面隐匿配置：`border=none` + `caption=no` + `showintaskbar=no` + `display:none`，用户双击后屏幕上毫无任何可见窗口。
- 自动生成器多态痕迹：随机 6 位标题（`LkmNdp`）+ 随机属性 ID（`xBccJa`、`pJjK`）+ 大小写随机化，专攻静态字符串签名。

## 4. 真实诱导与攻击链还原

经钓鱼附件或 ClickFix `mshta` 触发 `givingmebest.hta` -> 全隐身无任务栏窗口启动 -> 经 `String[fromCharCode]` 解码 474 KB 载荷并释放 `RemcosRAT` 远控。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `showintaskbar=no` + `display:none` + 畸形大小写 `<hta:application>` + 巨型 `fromCharCode` 脚本静态定黑；`HSDR` 阻断 `mshta.exe` 派生 PowerShell 或写落地文件。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG 信号：样本以 html,body{display:none} 全隐身，无可见 UI 文本或诱饵页面，SG 层无判定输入。
- **落盘二进制精确校验**：`SHA-256 = b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b58a364ba9749760/b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.hta)

**实证复核摘要**：474,909 字节 Windows HTA 实样，字节层核验 SHA-256 一致，头部呈现随机大小写标签、隐藏窗口属性与 fromCharCode 混淆，对应 RemcosRAT 静默投递链；因全程无任何权限诱导或用户可见界面，应改判为 RAT 投递器子轨道。静态边界：载荷经编码加密，仅元数据与头部行为串可验，未执行载荷。

**本地磁盘实测证据锚点**：
- 文件头实测为 `<HTML Id="xBccJa">`，`hta:APPLICATION` 设 `caption="no"`/`showintaskbar="No"`/`border="none"`/`scroll="no"`，并以 `html,body{display:none}` 隐藏全部界面，实现零 UI 执行
- 脚本以 `String["fromC"+"harCode"]` 拆分绕过关键字，后接长串十进制 `fromCharCode` 载荷；SHA-256 实测 `b58a364b…c3260770` 与 MD 一致，文件尾为不可读加密数据

**自查纠偏记录（较旧版报告修正项）**：
- MD 归入[高危权限诱导]，但实测头部无任何权限弹窗/诱导 UI，display:none 完全隐身，分类与实样不符
- MD 声明 solvable_layers 含 SG，但样本无可渲染 UI 文本，SG 层实测无输入信号；MD 父页为 MuddyWater 合法 RMM 诱装链，与本 HTA 的 RemcosRAT 投递主题不一致
<!-- CLAUDE_AUDIT_END -->
