---
title: "Windows 2026-12 RemcosRAT 全隐身 474 KB 混淆 HTA（display:none + 随机大小写标签 + String[fromCharCode] 实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "RemcosRAT-Stealth-HTA"
sha256: "b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b58a364ba9749760\b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.hta"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-MSHTA-HTML-Application", "Windows-RAT-Delivery"]
coercion_mechanisms: ["invisible-zero-ui-hta-execution"]
evasion_techniques: ["hta-showintaskbar-no-display-none-stealth", "randomized-html-tag-casing", "bracket-string-fromcharcode-concat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
