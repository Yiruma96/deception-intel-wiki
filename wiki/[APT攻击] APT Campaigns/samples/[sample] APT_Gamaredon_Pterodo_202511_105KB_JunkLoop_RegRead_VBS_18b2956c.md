---
title: "俄 FSB 关联 Gamaredon / Pterodo APT 2025-11 105KB 垃圾循环与注册表读取 payload.vbs 实样"
type: sample_analysis
track: APT攻击
platform: Windows
family: "Gamaredon (Pterodo / Aqua Blizzard)"
sha256: 18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67
first_seen: "2025-11-25"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\18b2956ceea0e45e\\18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.zip"
attack_surface: ["windows-vbs-backdoor", "registry-recon"]
coercion_mechanisms: ["official-doc-decoy-post-stage"]
evasion_techniques: ["105kb-junk-loop-vbs", "dynamic-createobject-http"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 俄 FSB 关联 Gamaredon / Pterodo APT 2025-11 105KB 垃圾循环与注册表读取 payload.vbs 实样

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67` |
| **原始交付文件名 / 归档** | `payload.vbs` |
| **归属家族 / 赛道** | `Gamaredon (Pterodo / Aqua Blizzard)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2025-11-25`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `108,103` 字节 |
| **本地落盘路径（永久留存）** | [18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/18b2956ceea0e45e/18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.vbs) |
| **本地归档路径** | [18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.zip) |
| **父级事件档案** | [[[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军]] |

## 2. 核心发现摘要

2025-11-25 捕获的俄罗斯 FSB 关联组织 **`Gamaredon`（Aqua Blizzard / Armageddon）** 核心 **`Pterodo`** 植入脚本 `payload.vbs`（105 KB，同周连续多态变种 `28431f09` 达 176 KB）。脚本由自动化多态工厂生成——每行均以“英文单词 + 3 位随机后缀”命名变量（`justr9n`、`craner4R`、`admittedCEp`、`indignantn1t`），在大量无意义数值循环与字符串拼接间隐藏动态 `CreateObject(...).RegRead(...)` 注册表读取、`SetRequestHeader` 定制 HTTP 头与 `curl` 通信逻辑，持续侦察并回传乌克兰政军终端信息。

## 3. 逆向与静态结构实证

- 自动化多态工厂指纹：与一周后 `28431f09`（176 KB）对比可见，两份脚本全部遵循 `<英文词><3位大小写数字>` 变量命名范式与 `if <var> > 2xx then ... end if` 垃圾分支插入规则，确保每次投放哈希与大小完全唯一。
- 动态对象解析规避：`CreateObject(shortestWc9).RegRead(anyhowE4m)` 与 `SetRequestHeader`、`curl` 将核心 COM 组件名与注册表键藏入运行时拼接变量，绕过静态字符串匹配。

## 4. 完整诱导与攻击链还原

由乌克兰政军公文 LNK 或 HTML Smuggling 释放 105 KB `payload.vbs` -> 经 `wscript.exe` 绕过海量垃圾循环 -> 读取系统注册表指纹并以定制 HTTP 头/`curl` 回连 Gamaredon 快速轮换 C2 拉取后续间谍插件与文档窃密模块。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-VBS-APT-Backdoor`, `Windows-Registry-Recon`
- **诱导心理机制**：`ukrainian-official-doc-post-stage-vbs`
- **对抗逃逸特征**：`105kb-polymorphic-junk-vbs-loops`, `english-word-plus-3char-var-factory`, `dynamic-createobject-regread-curl`
- **分层落地判定**：`SG` 针对 `>80 KB` `.vbs` 呈 `<英文词><3字符>` 垃圾循环结构 + 动态 `CreateObject(变量).RegRead` 组合直接识别 Gamaredon 多态框架；`HSDR` 在 `wscript.exe` 频繁读取系统标识注册表并调用 `curl`/HTTP 外联动态 DNS 时阻断；`3B-Agent` 关联俄乌鱼叉链条高危告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本本体为纯脚本后阶段载荷，不含任何 UI/页面级诱导面，SG 层只能覆盖其 RegRead 与远程 HTTP 拉取的静默行为语义，属链路末段而非诱导起点。
- **落盘二进制精确校验**：`SHA-256 = 18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/18b2956ceea0e45e/18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.vbs)

**实证复核摘要**：Gamaredon/Pterodo 投递链后阶段 VBS 载荷，字节级 SHA-256 与 MD 完全一致，可读文本中同时可见垃圾循环、动态 CreateObject/RegRead 注册表读取与向 workers.dev 及裸 IP 的 HTTP 回传，恶意属性与家族归属核验无误。静态边界为本文件仅为链路末段脚本，Ukraine 公文诱饵的胁迫面存在于父事件，故本样本自身不具备可独立标注的 UI 诱导层。

**本地磁盘实测证据锚点**：
- 全文 printable_ratio=1.0 的可读 VBS，`for ... to 174` / `Randomize` / `losskDn(Int((UBound(losskDn)+1)*Rnd()))` 构成 108103 字节的垃圾空转填充，印证 MD 所述 105KB 多态垃圾循环。
- 尾部出现 `CreateObject(shortestWc9).RegRead(anyhowE4m)` 与 `examDf1.setRequestHeader`，硬编码 C2 为 hxxp://77[.]110[.]107[.]165 及 hxxps://broken-dust-20eb[.]bnxaz24270[.]workers[.]dev。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 coercion_mechanisms 仅一条且归属上游投递阶段，本 VBS 本体无表单/弹窗类胁迫元素，诱导面在父事件而非此文件
<!-- CLAUDE_AUDIT_END -->
