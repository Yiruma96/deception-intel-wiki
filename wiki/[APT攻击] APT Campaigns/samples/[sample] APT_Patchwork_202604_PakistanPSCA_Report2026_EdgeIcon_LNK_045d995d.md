---
title: "南亚 Patchwork APT 2026-04 仿巴基斯坦平安城市局 Report_2026.lnk（psca-gop-org 政务冒充 + Edge PDF 图标实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "Patchwork (Dropping Elephant)"
sha256: 045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd
first_seen: "2026-04-15"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\045d995dee9b3fba\\045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.zip"
attack_surface: ["windows_lnk_powershell_stager", "systemsettings_dll_sideloading", "gov_impersonation_lure"]
coercion_mechanisms: ["annual_report_2026_pdf_lure", "pakistani_gov_domain_impersonation"]
evasion_techniques: ["single_quote_token_splitting", "edge_icon_masquerade", "minute_scheduled_task_persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 南亚 Patchwork APT 2026-04 仿巴基斯坦平安城市局 Report_2026.lnk（psca-gop-org 政务冒充 + Edge PDF 图标实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd` |
| **原始交付文件名 / 归档** | `Report_2026.lnk` |
| **归属家族 / 赛道** | `Patchwork (Dropping Elephant)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-04-15`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `3,762` 字节 |
| **本地落盘路径（永久留存）** | [045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/045d995dee9b3fba/045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.lnk) |
| **本地归档路径** | [045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.zip) |
| **父级事件档案** | [[[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载]] |

## 2. 核心发现摘要

2026-04-15 捕获的南亚印度关联 APT 组织 **`Patchwork`（Dropping Elephant）** 针对巴基斯坦政务/警务目标的定向鱼叉实样 `Report_2026.lnk`（3 KB，关联仿冒域标签 **`psca-gop-org`**——高仿巴基斯坦旁遮普省平安城市局官网 `psca.gop.pk`，及 `arrayhouse-org`）。快捷方式以 `%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe` 伪造 PDF 报告图标，触发 `powershell.exe` 从仿冒政务域拉取二阶段间谍载荷。

## 3. 逆向与静态结构实证

- 政务顶级域精准仿冒：`psca-gop-org` 将巴基斯坦旁遮普省政府官方后缀 `.gop.pk` 替换为 `.org` 搭建高仿下载/C2 站点，精准匹配 `Patchwork` 长期聚焦巴基斯坦军政警务目标的战略画像。
- Edge PDF 图标伪装：通过 `msedge.exe` 图标资源将 `.lnk` 伪装为常规 2026 年度 PDF 报告，诱骗目标在资源管理器双击唤醒 PowerShell。

## 4. 完整诱导与攻击链还原

借仿冒旁遮普省平安城市局的 2026 年度报告邮件或高仿网站 `psca-gop[.]org` 投递 `Report_2026.lnk` -> 双击以 PDF 假图标唤醒 PowerShell -> 拉取部署 `Patchwork` 专属远控木马持续窃取政务文档。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-PowerShell-Exec`, `Windows-Edge-PDF-Icon-Spoof`, `APT-SouthAsia-Gov-SpearPhishing`
- **诱导心理机制**：`pakistan-psca-police-gov-impersonation`, `annual-report-2026-lure`
- **对抗逃逸特征**：`msedge-pdf-icon-masquerade`, `gov-domain-typosquat-psca-gop-org`, `powershell-lnk-stager`
- **分层落地判定**：`SG` 针对 `.lnk` 使用 `msedge.exe` 图标却指向 `powershell.exe` 形成强矛盾拦截；`HSDR` 在 `explorer.exe` 借快捷方式静默启动 PowerShell 外联仿政务 `.org` 域名时立即熔断；`3B-Agent` 关联南亚政务冒充定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 LNK 内含完整 PowerShell 下载链、域名、释放文件名与计划任务名，SG 规则/签名层可直接命中，无需二阶段展开。
- **落盘二进制精确校验**：`SHA-256 = 045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/045d995dee9b3fba/045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.lnk)

**实证复核摘要**：该 3,762 字节 LNK 是明文可解的 Patchwork 式 PowerShell 加载器，以年度报告 `Report_2026[.]pdf` 为诱饵，从 `hxxps://psca-gop[.]org` 下载并立即展示诱饵，同时在 `C:\Users\Public` 释放 `SystemSettings.exe` 及配套 DLL 与 `readme.DAT`，并注册每分钟执行的 `GoogleReport` 计划任务。命令以 `iw''r`、`s''ap''s` 等单引号插入切分规避字符串匹配，并借 `msedge.exe` 作为图标来源伪装文档。LNK 明文字符串完整支撑上述链路，未发现与原 MD 的字节级冲突。

**本地磁盘实测证据锚点**：
- LNK（3,762 字节，SHA-256 `045d995d…`）的目标为 `powershell.exe`，参数以 `$ProgressPreference = 'SilentlyContinue'` 开始，并从 `hxxps://psca-gop[.]org/AM/B1` 等路径下载载荷。
- 命令将诱饵 `Report_2026[.]pdf` 保存后立即 `c''p''i` 打开，同时把 `SystemSettings[.]exe`、`SystemSettings[.]dll`、`vcruntime140[.]dll`、`msvcp140[.]dll` 与 `readme[.]DAT` 释放到 `C:\Users\Public`。
- 通过 `&(g''cm sch*) /c''r''e''a''te /''S''c minute /''tn GoogleReport /t''r $b\SystemSettings /f` 注册每分钟触发的计划任务，并以 `msedge[.]exe` 作为图标来源伪装。
<!-- CLAUDE_AUDIT_END -->
